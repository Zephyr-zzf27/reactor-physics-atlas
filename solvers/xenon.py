"""Coupled I-135 -> Xe-135 fission product poisoning & shutdown dead-time solver.

Solves the coupled iodine-xenon concentration equations:
    dI/dt = gamma_I * Sigma_f * phi(t) - lambda_I * I(t)
    dX/dt = gamma_X * Sigma_f * phi(t) + lambda_I * I(t) - (lambda_X + sigma_aX * phi(t)) * X(t)

and evaluates negative reactivity worth in pcm:
    rho_Xe(t) = -(sigma_aX * X(t)) / Sigma_a_core
              = -f_over_eta_nu * (sigma_aX * X(t) / Sigma_f)

Default nuclear data are canonical U-235 thermal fission parameters from
Lamarsh & Baratta Ch. 7 and Duderstadt & Hamilton Ch. 15.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


@dataclass(frozen=True)
class XenonParameters:
    """Canonical U-235 thermal fission I-135 / Xe-135 parameters."""
    gamma_I: float = 0.0639            # Cumulative fission yield of I-135 (via Te-135, 19 s)
    gamma_X: float = 0.00228           # Direct fission yield of Xe-135
    lambda_I: float = 2.87e-5          # I-135 decay constant (s^-1), T_1/2 = 6.7 h
    lambda_X: float = 2.09e-5          # Xe-135 decay constant (s^-1), T_1/2 = 9.2 h
    sigma_aX: float = 2.65e-18         # Xe-135 thermal absorption cross section (cm^2, 2.65e6 b)
    sigma_f: float = 0.0520            # Homogenized core macroscopic fission XS (cm^-1)
    sigma_a: float = 0.1080            # Homogenized core macroscopic thermal absorption XS (cm^-1)

    @property
    def phi_X(self) -> float:
        """Characteristic xenon flux phi_X = lambda_X / sigma_aX (~7.89e12 n/cm^2/s)."""
        return self.lambda_X / self.sigma_aX


DEFAULT_XENON_PARAMS = XenonParameters()


def equilibrium_iodine_xenon(
    phi0: float,
    params: XenonParameters = DEFAULT_XENON_PARAMS,
) -> tuple[float, float, float]:
    """Return equilibrium (I_eq, X_eq, rho_eq_pcm) at steady thermal flux phi0 (n/cm^2/s).

    Note: rho_eq_pcm is returned as a positive poisoning magnitude |rho_Xe| in pcm
    (or negative reactivity = -rho_eq_pcm). We return signed negative reactivity in pcm.
    """
    I_eq = params.gamma_I * params.sigma_f * phi0 / params.lambda_I
    X_eq = (params.gamma_I + params.gamma_X) * params.sigma_f * phi0 / (
        params.lambda_X + params.sigma_aX * phi0
    )
    rho_eq_pcm = -1.0e5 * (params.sigma_aX * X_eq) / params.sigma_a
    return float(I_eq), float(X_eq), float(rho_eq_pcm)


@dataclass
class XenonShutdownResult:
    """Analytical post-shutdown I-135 / Xe-135 poisoning transient & dead-time metrics."""
    phi0: float
    t_hours: np.ndarray
    I: np.ndarray
    X: np.ndarray
    worth_pcm: np.ndarray          # Positive poisoning magnitude |rho_Xe(t)| in pcm
    eq_worth_pcm: float            # Pre-shutdown equilibrium |rho_Xe(0)| in pcm
    peak_worth_pcm: float          # Maximum post-shutdown |rho_Xe| in pcm
    peak_time_hours: float         # Time after shutdown to peak xenon (h)
    dead_time_start_hours: float | None
    dead_time_end_hours: float | None
    dead_time_duration_hours: float


def solve_xenon_shutdown(
    phi0: float,
    t_hours: np.ndarray | None = None,
    excess_reactivity_pcm: float = 5000.0,
    params: XenonParameters = DEFAULT_XENON_PARAMS,
) -> XenonShutdownResult:
    """Compute exact analytical I-135 / Xe-135 shutdown transient from steady flux phi0.

    After instantaneous shutdown (phi = 0 for t > 0):
        I(t) = I_0 * exp(-lambda_I * t)
        X(t) = X_0 * exp(-lambda_X * t)
               + [lambda_I / (lambda_I - lambda_X)] * I_0 * (exp(-lambda_X * t) - exp(-lambda_I * t))
    """
    if t_hours is None:
        t_hours = np.linspace(0.0, 60.0, 601)
    t_h = np.asarray(t_hours, dtype=float)
    t_s = t_h * 3600.0

    I0, X0, rho_eq_signed = equilibrium_iodine_xenon(phi0, params=params)
    eq_worth = -rho_eq_signed

    lI, lX = params.lambda_I, params.lambda_X
    I_t = I0 * np.exp(-lI * t_s)
    X_t = X0 * np.exp(-lX * t_s) + (lI / (lI - lX)) * I0 * (
        np.exp(-lX * t_s) - np.exp(-lI * t_s)
    )
    worth_pcm = 1.0e5 * (params.sigma_aX * X_t) / params.sigma_a

    # Exact analytical peak time (where dX/dt = 0)
    # Peak exists iff dX/dt(0+) > 0 <=> lambda_I * I0 > lambda_X * X0
    if lI * I0 > lX * X0:
        ratio_arg = (lI / lX) * (1.0 - ((lI - lX) / lI) * (X0 / I0))
        t_peak_s = float(np.log(ratio_arg) / (lI - lX))
        t_peak_h = t_peak_s / 3600.0
        X_peak = X0 * np.exp(-lX * t_peak_s) + (lI / (lI - lX)) * I0 * (
            np.exp(-lX * t_peak_s) - np.exp(-lI * t_peak_s)
        )
        peak_worth = float(1.0e5 * (params.sigma_aX * X_peak) / params.sigma_a)
    else:
        t_peak_h = 0.0
        peak_worth = eq_worth

    # Compute dead-time interval where |rho_Xe(t)| > excess_reactivity_pcm
    def worth_at_hour(th: float) -> float:
        ts = th * 3600.0
        xv = X0 * np.exp(-lX * ts) + (lI / (lI - lX)) * I0 * (np.exp(-lX * ts) - np.exp(-lI * ts))
        return float(1.0e5 * (params.sigma_aX * xv) / params.sigma_a)

    dead_start: float | None = None
    dead_end: float | None = None
    dead_dur = 0.0

    if peak_worth > excess_reactivity_pcm:
        if eq_worth >= excess_reactivity_pcm:
            dead_start = 0.0
        else:
            dead_start = float(brentq(lambda h: worth_at_hour(h) - excess_reactivity_pcm, 0.0, t_peak_h))
        # Find exit time after t_peak_h
        hi = max(t_peak_h + 10.0, 80.0)
        while worth_at_hour(hi) > excess_reactivity_pcm and hi < 1000.0:
            hi *= 1.5
        if worth_at_hour(hi) <= excess_reactivity_pcm:
            dead_end = float(brentq(lambda h: worth_at_hour(h) - excess_reactivity_pcm, t_peak_h, hi))
            dead_dur = dead_end - dead_start

    return XenonShutdownResult(
        phi0=float(phi0),
        t_hours=t_h,
        I=I_t,
        X=X_t,
        worth_pcm=worth_pcm,
        eq_worth_pcm=eq_worth,
        peak_worth_pcm=peak_worth,
        peak_time_hours=t_peak_h,
        dead_time_start_hours=dead_start,
        dead_time_end_hours=dead_end,
        dead_time_duration_hours=dead_dur,
    )


def solve_xenon_general(
    phi_func: Callable[[float], float],
    t_hours_span: tuple[float, float],
    t_hours_eval: np.ndarray | None = None,
    initial_phi: float = 0.0,
    params: XenonParameters = DEFAULT_XENON_PARAMS,
) -> dict[str, np.ndarray]:
    """Numerical ODE solver for arbitrary power maneuvers phi(t_hours) (startup, load-follow, shutdown)."""
    if initial_phi > 0.0:
        I0, X0, _ = equilibrium_iodine_xenon(initial_phi, params=params)
    else:
        I0, X0 = 0.0, 0.0

    t0_s = t_hours_span[0] * 3600.0
    t1_s = t_hours_span[1] * 3600.0
    if t_hours_eval is None:
        t_hours_eval = np.linspace(t_hours_span[0], t_hours_span[1], 400)
    t_eval_s = np.asarray(t_hours_eval, dtype=float) * 3600.0

    def rhs(t_s: float, y: np.ndarray) -> np.ndarray:
        I_val, X_val = y
        phi = float(phi_func(t_s / 3600.0))
        dI = params.gamma_I * params.sigma_f * phi - params.lambda_I * I_val
        dX = (
            params.gamma_X * params.sigma_f * phi
            + params.lambda_I * I_val
            - (params.lambda_X + params.sigma_aX * phi) * X_val
        )
        return np.array([dI, dX], dtype=float)

    sol = solve_ivp(rhs, (t0_s, t1_s), [I0, X0], method="Radau", t_eval=t_eval_s, rtol=1e-9, atol=1e-6)
    if not sol.success:
        raise RuntimeError(f"Xenon ODE integration failed: {sol.message}")

    worth_pcm = 1.0e5 * (params.sigma_aX * sol.y[1]) / params.sigma_a
    return {
        "t_hours": sol.t / 3600.0,
        "I": sol.y[0],
        "X": sol.y[1],
        "worth_pcm": worth_pcm,
    }
