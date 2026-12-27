"""Exact matrix-exponential and analytical Bateman decay-chain solvers.

Solves linear and arbitrarily branched radioactive decay systems:
    dN/dt = A N(t),   N(0) = N_0
where A_ii = -lambda_i and A_ji = b_{i->j} * lambda_i.

Using scipy.linalg.expm avoids catastrophic cancellation and handles
degenerate decay constants (lambda_i == lambda_j) seamlessly.
"""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np
from scipy.linalg import expm


@dataclass
class BatemanResult:
    """Result container for multi-nuclide decay chain simulation."""
    times: np.ndarray            # shape (M,)
    concentrations: np.ndarray   # shape (M, K), atoms or mol
    activities: np.ndarray       # shape (M, K), A_k(t) = lambda_k * N_k(t)
    lambdas: np.ndarray          # shape (K,)


def build_decay_matrix(
    lambdas: np.ndarray | list[float],
    branching: dict[tuple[int, int], float] | None = None,
) -> np.ndarray:
    """Construct the Bateman transition matrix A for K nuclides.

    Args:
        lambdas: Decay constants [lambda_0, lambda_1, ..., lambda_{K-1}].
            A stable end-nuclide has lambda_k = 0.0.
        branching: Optional dict mapping (parent_idx, daughter_idx) -> branching_ratio.
            If None, assumes a pure linear chain 0 -> 1 -> 2 -> ... -> K-1 with ratio 1.0.
    """
    lam = np.asarray(lambdas, dtype=float)
    n = lam.size
    if n == 0:
        raise ValueError("lambdas must be non-empty")
    if np.any(lam < 0.0):
        raise ValueError("Decay constants must be non-negative")

    A = np.diag(-lam)
    if branching is None:
        for i in range(n - 1):
            A[i + 1, i] = lam[i]
    else:
        for (src, dst), br in branching.items():
            if not (0 <= src < n and 0 <= dst < n):
                raise IndexError(f"Branch ({src} -> {dst}) out of range for {n} nuclides")
            if src == dst:
                raise ValueError("Self-branching is not permitted")
            A[dst, src] += br * lam[src]
    return A


def solve_bateman_matrix(
    lambdas: np.ndarray | list[float],
    n0: np.ndarray | list[float],
    times: np.ndarray | list[float],
    branching: dict[tuple[int, int], float] | None = None,
) -> BatemanResult:
    """Solve dN/dt = A N(t) exactly at arbitrary timestamps using expm(A * t)."""
    lam = np.asarray(lambdas, dtype=float)
    n0_arr = np.asarray(n0, dtype=float)
    t_arr = np.atleast_1d(np.asarray(times, dtype=float))

    if n0_arr.size != lam.size:
        raise ValueError("n0 and lambdas must have the same length")
    if np.any(t_arr < 0.0):
        raise ValueError("Times must be non-negative")

    A = build_decay_matrix(lam, branching=branching)
    N = np.zeros((t_arr.size, lam.size), dtype=float)
    for idx, t in enumerate(t_arr):
        N[idx] = expm(A * t) @ n0_arr

    activities = N * lam[np.newaxis, :]
    return BatemanResult(times=t_arr, concentrations=N, activities=activities, lambdas=lam)


def solve_bateman_analytical_2(
    lam1: float,
    lam2: float,
    n1_0: float,
    n2_0: float,
    times: np.ndarray | list[float],
) -> tuple[np.ndarray, np.ndarray]:
    """Exact closed-form solution for a 2-nuclide chain (1 -> 2), including degenerate lam1 == lam2."""
    t = np.atleast_1d(np.asarray(times, dtype=float))
    n1 = n1_0 * np.exp(-lam1 * t)
    if np.isclose(lam1, lam2, rtol=1e-12, atol=1e-18):
        n2 = (n2_0 + lam1 * n1_0 * t) * np.exp(-lam1 * t)
    else:
        n2 = n2_0 * np.exp(-lam2 * t) + (lam1 / (lam2 - lam1)) * n1_0 * (
            np.exp(-lam1 * t) - np.exp(-lam2 * t)
        )
    return n1, n2


def solve_bateman_analytical_3(
    lam1: float,
    lam2: float,
    lam3: float,
    n1_0: float,
    n2_0: float,
    n3_0: float,
    times: np.ndarray | list[float],
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Exact closed-form Bateman solution for a 3-nuclide linear chain (distinct lambdas)."""
    t = np.atleast_1d(np.asarray(times, dtype=float))
    if np.isclose(lam1, lam2) or np.isclose(lam1, lam3) or np.isclose(lam2, lam3):
        raise ValueError("Analytical 3-nuclide formula requires distinct decay constants; use solve_bateman_matrix.")

    n1, n2 = solve_bateman_analytical_2(lam1, lam2, n1_0, n2_0, t)

    # Contribution from N1(0)
    c1 = 1.0 / ((lam2 - lam1) * (lam3 - lam1))
    c2 = 1.0 / ((lam1 - lam2) * (lam3 - lam2))
    c3 = 1.0 / ((lam1 - lam3) * (lam2 - lam3))
    from_n1 = lam1 * lam2 * n1_0 * (
        c1 * np.exp(-lam1 * t) + c2 * np.exp(-lam2 * t) + c3 * np.exp(-lam3 * t)
    )
    # Contribution from N2(0)
    from_n2 = (lam2 / (lam3 - lam2)) * n2_0 * (np.exp(-lam2 * t) - np.exp(-lam3 * t))
    # Contribution from N3(0)
    from_n3 = n3_0 * np.exp(-lam3 * t)

    n3 = from_n1 + from_n2 + from_n3
    return n1, n2, n3


def equilibrium_analysis(lam1: float, lam2: float) -> dict[str, float | str | None]:
    """Classify parent-daughter radioactive equilibrium regime and compute characteristic metrics.

    Returns:
        regime: 'secular' (lam1 << lam2), 'transient' (lam1 < lam2), or 'no_equilibrium' (lam1 >= lam2).
        t_max: Time at which daughter activity reaches its maximum (starting from N2(0) = 0).
        asymptotic_activity_ratio: lim_{t->inf} A2(t)/A1(t) if lam1 < lam2 else None.
    """
    if lam1 <= 0.0 or lam2 <= 0.0:
        raise ValueError("Both parent and daughter decay constants must be positive.")

    ratio = lam2 / lam1
    if np.isclose(lam1, lam2, rtol=1e-12):
        t_max = 1.0 / lam1
    else:
        t_max = float(np.log(lam2 / lam1) / (lam2 - lam1))

    if ratio >= 100.0:
        regime = "secular"
        asym = float(lam2 / (lam2 - lam1))
    elif ratio > 1.0:
        regime = "transient"
        asym = float(lam2 / (lam2 - lam1))
    else:
        regime = "no_equilibrium"
        asym = None

    return {
        "regime": regime,
        "lambda_ratio": float(ratio),
        "t_max": t_max,
        "asymptotic_activity_ratio": asym,
    }
