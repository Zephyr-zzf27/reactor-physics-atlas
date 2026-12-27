"""Stiff 6-group delayed-neutron Point Reactor Kinetics ODE solver and Inhour equation solver.

Solves the coupled stiff point reactor kinetics equations:
    dn/dt   = [(rho(t) - beta) / Lambda] * n(t) + sum_{i=1}^6 lambda_i * C_i(t) + S(t)
    dC_i/dt = (beta_i / Lambda) * n(t) - lambda_i * C_i(t),   i = 1..6

Uses scipy.integrate.solve_ivp(..., method='Radau') with exact analytical Jacobian
for unconditionally stable, high-accuracy integration across subcritical, delayed-supercritical,
and prompt-supercritical transients.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

from .nuclear_data import DelayedNeutronData, KEEPIN_U235_THERMAL


def inhour_reactivity(
    omega: float | np.ndarray,
    data: DelayedNeutronData = KEEPIN_U235_THERMAL,
) -> float | np.ndarray:
    """Evaluate the 6-group Inhour (Nordheim) equation:
        rho(omega) = omega * Lambda + sum_{i=1}^6 [omega * beta_i / (omega + lambda_i)]
    """
    scalar = np.ndim(omega) == 0
    w = np.atleast_1d(np.asarray(omega, dtype=float))
    # shape (len(w), 6)
    delayed = np.sum(
        (w[:, np.newaxis] * data.beta_i[np.newaxis, :])
        / (w[:, np.newaxis] + data.lambda_i[np.newaxis, :]),
        axis=1,
    )
    rho = w * data.Lambda + delayed
    return float(rho[0]) if scalar else rho


@dataclass
class InhourSolution:
    """Complete root spectrum of the 6-group Inhour equation for a step reactivity rho."""
    rho: float
    rho_dollars: float
    roots: np.ndarray          # All 7 real roots sorted descending: omega_0 > omega_1 > ... > omega_6
    omega_0: float             # Dominant (asymptotic) inverse period (s^-1)
    asymptotic_period: float   # T = 1 / omega_0 (s), np.inf if rho == 0
    prompt_jump_ratio: float | None  # n(0+)/n(0-) = beta / (beta - rho) for rho < beta


def solve_inhour_roots(
    rho: float,
    data: DelayedNeutronData = KEEPIN_U235_THERMAL,
) -> InhourSolution:
    """Find all 7 real roots of the 6-group Inhour equation using bracketed Brent root finding.

    The poles of rho(omega) are at -lambda_1 > -lambda_2 > ... > -lambda_6.
    Between each consecutive pair of poles rho(omega) strictly increases from -inf to +inf,
    guaranteeing one unique root in each of the 7 intervals:
      (-inf, -lam_6), (-lam_6, -lam_5), ..., (-lam_2, -lam_1), (-lam_1, +inf).
    """
    # Ensure lambda_i are sorted ascending (slowest to fastest decay)
    order = np.argsort(data.lambda_i)
    lam = data.lambda_i[order]
    beta = data.beta_i[order]
    Lambda = data.Lambda
    beta_eff = float(np.sum(beta))

    def f(w: float) -> float:
        return w * Lambda + float(np.sum(w * beta / (w + lam))) - rho

    roots: list[float] = []

    # 1. Dominant root omega_0 in (-lam[0], +inf)
    if np.isclose(rho, 0.0, atol=1e-15):
        roots.append(0.0)
    elif rho > 0.0:
        hi = max(1.0, (rho - beta_eff) / Lambda + 10.0)
        while f(hi) < 0.0:
            hi *= 2.0
        roots.append(float(brentq(f, 0.0, hi, xtol=1e-13, rtol=1e-13)))
    else:
        # Negative reactivity: root lies strictly in (-lam[0], 0)
        eps = 1e-12 * lam[0]
        lo = -lam[0] + eps
        while f(lo) > 0.0:
            eps *= 0.1
            lo = -lam[0] + eps
        roots.append(float(brentq(f, lo, 0.0, xtol=1e-13, rtol=1e-13)))

    # 2. Five interior roots in (-lam[i+1], -lam[i])
    for i in range(len(lam) - 1):
        span = lam[i + 1] - lam[i]
        eps = 1e-12 * span
        lo = -lam[i + 1] + eps
        hi = -lam[i] - eps
        while f(lo) > 0.0:
            eps *= 0.1
            lo = -lam[i + 1] + eps
        eps_hi = 1e-12 * span
        while f(hi) < 0.0:
            eps_hi *= 0.1
            hi = -lam[i] - eps_hi
        roots.append(float(brentq(f, lo, hi, xtol=1e-13, rtol=1e-13)))

    # 3. Fastest prompt-decay root in (-inf, -lam[-1])
    eps = 1e-10 * lam[-1]
    hi = -lam[-1] - eps
    while f(hi) < 0.0:
        eps *= 0.1
        hi = -lam[-1] - eps
    lo = min(-2.0 * lam[-1], (rho - beta_eff) / Lambda - 50.0)
    while f(lo) > 0.0:
        lo *= 2.0
    roots.append(float(brentq(f, lo, hi, xtol=1e-13, rtol=1e-13)))

    roots_arr = np.array(sorted(roots, reverse=True), dtype=float)
    omega_0 = float(roots_arr[0])
    period = float(np.inf) if np.isclose(omega_0, 0.0, atol=1e-15) else float(1.0 / omega_0)
    prompt_jump = float(beta_eff / (beta_eff - rho)) if rho < beta_eff else None

    return InhourSolution(
        rho=float(rho),
        rho_dollars=float(rho / beta_eff),
        roots=roots_arr,
        omega_0=omega_0,
        asymptotic_period=period,
        prompt_jump_ratio=prompt_jump,
    )


@dataclass
class PointKineticsResult:
    """Time-domain output from the stiff 6-group Point Reactor Kinetics solver."""
    t: np.ndarray         # shape (M,)
    n: np.ndarray         # shape (M,) normalized neutron population / power
    C: np.ndarray         # shape (M, 6) precursor concentrations
    rho: np.ndarray       # shape (M,) reactivity trajectory (dk/k)
    rho_dollars: np.ndarray


def solve_point_kinetics(
    rho_func: float | Callable[[float], float],
    t_span: tuple[float, float],
    t_eval: np.ndarray | None = None,
    n0: float = 1.0,
    data: DelayedNeutronData = KEEPIN_U235_THERMAL,
    source_func: float | Callable[[float], float] = 0.0,
    rtol: float = 1e-9,
    atol: float = 1e-12,
) -> PointKineticsResult:
    """Integrate the stiff 6-group point reactor kinetics equations via Radau implicit Runge-Kutta.

    Initial state assumes steady-state critical equilibrium at t = t_span[0]:
        C_i(0) = (beta_i / (Lambda * lambda_i)) * n0
    """
    rho_cb = (lambda _t: float(rho_func)) if not callable(rho_func) else rho_func
    src_cb = (lambda _t: float(source_func)) if not callable(source_func) else source_func

    beta_i = data.beta_i
    lambda_i = data.lambda_i
    beta_eff = data.beta_eff
    Lambda = data.Lambda

    c0 = (beta_i / (Lambda * lambda_i)) * n0
    y0 = np.concatenate([[n0], c0])

    def rhs(t: float, y: np.ndarray) -> np.ndarray:
        n_val = y[0]
        c_val = y[1:]
        rho_t = float(rho_cb(t))
        dn = ((rho_t - beta_eff) / Lambda) * n_val + float(np.dot(lambda_i, c_val)) + float(src_cb(t))
        dc = (beta_i / Lambda) * n_val - lambda_i * c_val
        return np.concatenate([[dn], dc])

    def jac(t: float, _y: np.ndarray) -> np.ndarray:
        rho_t = float(rho_cb(t))
        J = np.zeros((7, 7), dtype=float)
        J[0, 0] = (rho_t - beta_eff) / Lambda
        J[0, 1:] = lambda_i
        J[1:, 0] = beta_i / Lambda
        J[1:, 1:] = -np.diag(lambda_i)
        return J

    if t_eval is None:
        t_eval = np.linspace(t_span[0], t_span[1], 500)

    sol = solve_ivp(
        rhs,
        t_span=t_span,
        y0=y0,
        method="Radau",
        t_eval=t_eval,
        jac=jac,
        rtol=rtol,
        atol=atol,
    )
    if not sol.success:
        raise RuntimeError(f"Point kinetics integration failed: {sol.message}")

    rho_arr = np.array([float(rho_cb(float(ti))) for ti in sol.t], dtype=float)
    return PointKineticsResult(
        t=sol.t,
        n=sol.y[0],
        C=sol.y[1:].T,
        rho=rho_arr,
        rho_dollars=rho_arr / beta_eff,
    )
