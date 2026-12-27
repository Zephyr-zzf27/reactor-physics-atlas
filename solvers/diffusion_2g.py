"""1D and 2D Two-Group Neutron Diffusion Finite-Difference Power-Iteration Eigenvalue Solvers.

Solves the steady-state coupled two-group diffusion eigenvalue problem:
    -div(D_1 grad phi_1) + Sigma_R1 * phi_1 = (1 / k_eff) * (nu*Sigma_f1 * phi_1 + nu*Sigma_f2 * phi_2)
    -div(D_2 grad phi_2) + Sigma_a2 * phi_2 = Sigma_{1->2} * phi_1

where Sigma_R1 = Sigma_a1 + Sigma_{1->2} is the fast removal cross section, and
harmonic-mean interface diffusion coefficients D_{i+1/2} = 2 D_i D_{i+1} / (D_i + D_{i+1})
guarantee exact current and flux continuity across fuel/reflector and control-rod interfaces.
"""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np
from scipy.linalg import solve_banded
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import splu


@dataclass(frozen=True)
class TwoGroupMaterial:
    """Two-group macroscopic cross sections for a homogenized material region."""
    name: str
    D1: float          # Fast diffusion coefficient (cm)
    D2: float          # Thermal diffusion coefficient (cm)
    sigma_a1: float    # Fast absorption cross section (cm^-1)
    sigma_12: float    # Fast-to-thermal downscatter cross section (cm^-1)
    sigma_a2: float    # Thermal absorption cross section (cm^-1)
    nu_sigma_f1: float # Fast fission production (cm^-1)
    nu_sigma_f2: float # Thermal fission production (cm^-1)

    @property
    def sigma_r1(self) -> float:
        """Fast removal cross section Sigma_R1 = Sigma_a1 + Sigma_{1->2}."""
        return self.sigma_a1 + self.sigma_12

    @property
    def k_inf(self) -> float:
        """Infinite-medium two-group multiplication factor."""
        if self.nu_sigma_f1 == 0.0 and self.nu_sigma_f2 == 0.0:
            return 0.0
        return float(
            self.nu_sigma_f1 / self.sigma_r1
            + (self.sigma_12 / self.sigma_r1) * (self.nu_sigma_f2 / self.sigma_a2)
        )


def pwr_fuel_2g(
    enrichment_wt: float = 3.2,
    boron_ppm: float = 600.0,
    rod_inserted: bool = False,
) -> TwoGroupMaterial:
    """Generate realistic homogenized PWR UO2 fuel lattice two-group constants (HPR1000 / Westinghouse class).

    Calibrated around 3.2 wt% U-235, 600 ppm soluble boron, HZP/HFP operating conditions (T_m ~ 580 K).
    """
    e_delta = (enrichment_wt - 3.2) / 3.2
    # Soluble boron worth ~ 10 pcm / ppm -> dSigma_a2 ~ 1.05e-5 cm^-1 per ppm
    d_sigma_a2_boron = 1.05e-5 * boron_ppm
    d_sigma_a2_rod = 0.0260 if rod_inserted else 0.0
    d_sigma_a1_rod = 0.0028 if rod_inserted else 0.0

    # Enrichment affects thermal fission and thermal absorption
    nu_sf2 = 0.1280 * (1.0 + 0.55 * e_delta)
    sa2_base = 0.0800 * (1.0 + 0.34 * e_delta)

    return TwoGroupMaterial(
        name=f"PWR Fuel ({enrichment_wt:.1f}% U-235, {boron_ppm:.0f} ppm B" + (", Rodded)" if rod_inserted else ")"),
        D1=1.430,
        D2=0.390,
        sigma_a1=0.0095 + d_sigma_a1_rod,
        sigma_12=0.0175,
        sigma_a2=sa2_base + d_sigma_a2_boron + d_sigma_a2_rod,
        nu_sigma_f1=0.0068 * (1.0 + 0.18 * e_delta),
        nu_sigma_f2=nu_sf2,
    )


def water_reflector_2g() -> TwoGroupMaterial:
    """Pressurized H2O light-water reflector two-group constants (T ~ 580 K, 15.5 MPa)."""
    return TwoGroupMaterial(
        name="H2O Reflector (580 K, 15.5 MPa)",
        D1=1.550,
        D2=0.260,
        sigma_a1=0.0005,
        sigma_12=0.0320,
        sigma_a2=0.0185,
        nu_sigma_f1=0.0,
        nu_sigma_f2=0.0,
    )


def analytical_bare_2g_keff(mat: TwoGroupMaterial, B_sq: float) -> float:
    """Exact two-group k_eff for a bare homogeneous reactor with geometric buckling B^2."""
    denom1 = mat.D1 * B_sq + mat.sigma_r1
    denom2 = mat.D2 * B_sq + mat.sigma_a2
    return float(mat.nu_sigma_f1 / denom1 + (mat.sigma_12 / denom1) * (mat.nu_sigma_f2 / denom2))


@dataclass
class Diffusion2G1DResult:
    """Output of the 1D two-group finite-difference eigenvalue solver."""
    k_eff: float
    x: np.ndarray
    phi1: np.ndarray
    phi2: np.ndarray
    power: np.ndarray
    peaking_factor: float
    iterations: int
    residual: float


def _build_1d_tridiagonal(
    D: np.ndarray,
    sigma_rem: np.ndarray,
    dx: float,
    left_bc: str = "zero",
    right_bc: str = "zero",
) -> np.ndarray:
    """Build banded matrix ab (shape 3 x N) for scipy.linalg.solve_banded((1, 1), ab, rhs).

    Cell-centered finite volume discretization:
      -D_{i+1/2} (phi_{i+1} - phi_i)/dx^2 + D_{i-1/2} (phi_i - phi_{i-1})/dx^2 + Sigma_i phi_i = S_i
    Zero-flux boundary at outer face uses ghost cell phi_ghost = -phi_edge (i.e. phi = 0 at face),
    which yields boundary leakage coefficient 2 * D_edge / dx^2.
    Reflective boundary at face uses zero current (leakage coefficient 0).
    """
    n = D.size
    ab = np.zeros((3, n), dtype=float)
    inv_dx2 = 1.0 / (dx * dx)

    diag = sigma_rem.copy()
    upper = np.zeros(n, dtype=float)  # ab[0, j] = A_{j-1, j}
    lower = np.zeros(n, dtype=float)  # ab[2, j] = A_{j+1, j}

    for i in range(n - 1):
        d_if = 2.0 * D[i] * D[i + 1] / (D[i] + D[i + 1])
        c = d_if * inv_dx2
        diag[i] += c
        diag[i + 1] += c
        upper[i + 1] = -c
        lower[i] = -c

    if left_bc == "zero":
        diag[0] += 2.0 * D[0] * inv_dx2
    elif left_bc != "reflective":
        raise ValueError(f"Unknown left_bc: {left_bc}")

    if right_bc == "zero":
        diag[-1] += 2.0 * D[-1] * inv_dx2
    elif right_bc != "reflective":
        raise ValueError(f"Unknown right_bc: {right_bc}")

    ab[0, :] = upper
    ab[1, :] = diag
    ab[2, :] = lower
    return ab


def solve_2g_1d(
    dx: float,
    region_ids: np.ndarray | list[int],
    materials: dict[int, TwoGroupMaterial],
    left_bc: str = "zero",
    right_bc: str = "zero",
    tol: float = 1e-9,
    max_iter: int = 5000,
) -> Diffusion2G1DResult:
    """Solve the 1D two-group neutron diffusion eigenvalue problem via power iteration."""
    reg = np.asarray(region_ids, dtype=int)
    n = reg.size
    if n < 3:
        raise ValueError("1D mesh must contain at least 3 cells.")

    D1 = np.array([materials[r].D1 for r in reg], dtype=float)
    D2 = np.array([materials[r].D2 for r in reg], dtype=float)
    sr1 = np.array([materials[r].sigma_r1 for r in reg], dtype=float)
    s12 = np.array([materials[r].sigma_12 for r in reg], dtype=float)
    sa2 = np.array([materials[r].sigma_a2 for r in reg], dtype=float)
    nusf1 = np.array([materials[r].nu_sigma_f1 for r in reg], dtype=float)
    nusf2 = np.array([materials[r].nu_sigma_f2 for r in reg], dtype=float)

    M1 = _build_1d_tridiagonal(D1, sr1, dx, left_bc=left_bc, right_bc=right_bc)
    M2 = _build_1d_tridiagonal(D2, sa2, dx, left_bc=left_bc, right_bc=right_bc)

    phi1 = np.ones(n, dtype=float)
    phi2 = np.ones(n, dtype=float)
    k_eff = 1.0
    fission_src = nusf1 * phi1 + nusf2 * phi2
    if np.sum(fission_src) <= 0.0:
        raise ValueError("No fissile material present in the 1D domain.")
    fission_src /= np.linalg.norm(fission_src)

    residual = np.inf
    iterations = 0
    for it in range(1, max_iter + 1):
        iterations = it
        phi1_new = solve_banded((1, 1), M1, fission_src / k_eff)
        phi2_new = solve_banded((1, 1), M2, s12 * phi1_new)
        fission_new = nusf1 * phi1_new + nusf2 * phi2_new

        k_new = float(k_eff * np.sum(fission_new) / np.sum(fission_src))
        # Normalize so max(phi1) == 1.0 for clean physical comparison
        norm = float(np.max(phi1_new))
        phi1_new /= norm
        phi2_new /= norm
        fission_new /= norm

        dk = abs(k_new - k_eff) / max(abs(k_new), 1e-15)
        dphi = float(np.max(np.abs(phi2_new - phi2)) / max(float(np.max(np.abs(phi2_new))), 1e-15))
        residual = max(dk, dphi)

        k_eff = k_new
        phi1 = phi1_new
        phi2 = phi2_new
        fission_src = fission_new
        if residual < tol:
            break

    power = nusf1 * phi1 + nusf2 * phi2
    fuel_mask = (nusf1 + nusf2) > 0.0
    mean_power = float(np.mean(power[fuel_mask]))
    peaking = float(np.max(power[fuel_mask]) / mean_power) if mean_power > 0.0 else 0.0
    power_norm = power / mean_power if mean_power > 0.0 else power

    x = (np.arange(n, dtype=float) + 0.5) * dx
    return Diffusion2G1DResult(
        k_eff=k_eff,
        x=x,
        phi1=phi1,
        phi2=phi2,
        power=power_norm,
        peaking_factor=peaking,
        iterations=iterations,
        residual=residual,
    )


@dataclass
class Diffusion2G2DResult:
    """Output of the 2D two-group finite-difference eigenvalue solver."""
    k_eff: float
    x: np.ndarray           # shape (Nx,)
    y: np.ndarray           # shape (Ny,)
    phi1: np.ndarray        # shape (Ny, Nx)
    phi2: np.ndarray        # shape (Ny, Nx)
    power: np.ndarray       # shape (Ny, Nx), normalized to mean fuel power = 1.0
    peaking_factor: float   # Radial peaking factor F_xy = max(P_fuel) / mean(P_fuel)
    iterations: int
    residual: float


def _build_2d_sparse_matrix(D: np.ndarray, sigma_rem: np.ndarray, dx: float, dy: float):
    """Build sparse 2D cell-centered diffusion operator with zero-flux outer boundaries."""
    ny, nx = D.shape
    n = ny * nx
    A = lil_matrix((n, n), dtype=float)
    inv_dx2 = 1.0 / (dx * dx)
    inv_dy2 = 1.0 / (dy * dy)

    for j in range(ny):
        for i in range(nx):
            idx = j * nx + i
            diag = sigma_rem[j, i]

            # West
            if i > 0:
                c = (2.0 * D[j, i] * D[j, i - 1] / (D[j, i] + D[j, i - 1])) * inv_dx2
                diag += c
                A[idx, idx - 1] = -c
            else:
                diag += 2.0 * D[j, i] * inv_dx2

            # East
            if i < nx - 1:
                c = (2.0 * D[j, i] * D[j, i + 1] / (D[j, i] + D[j, i + 1])) * inv_dx2
                diag += c
                A[idx, idx + 1] = -c
            else:
                diag += 2.0 * D[j, i] * inv_dx2

            # South
            if j > 0:
                c = (2.0 * D[j, i] * D[j - 1, i] / (D[j, i] + D[j - 1, i])) * inv_dy2
                diag += c
                A[idx, idx - nx] = -c
            else:
                diag += 2.0 * D[j, i] * inv_dy2

            # North
            if j < ny - 1:
                c = (2.0 * D[j, i] * D[j + 1, i] / (D[j, i] + D[j + 1, i])) * inv_dy2
                diag += c
                A[idx, idx + nx] = -c
            else:
                diag += 2.0 * D[j, i] * inv_dy2

            A[idx, idx] = diag

    return A.tocsc()


def solve_2g_2d(
    dx: float,
    dy: float,
    material_map: np.ndarray,
    materials: dict[int, TwoGroupMaterial],
    tol: float = 1e-7,
    max_iter: int = 3000,
) -> Diffusion2G2DResult:
    """Solve the 2D two-group neutron diffusion eigenvalue problem using sparse LU + power iteration."""
    reg = np.asarray(material_map, dtype=int)
    if reg.ndim != 2:
        raise ValueError("material_map must be a 2D array of shape (Ny, Nx).")
    ny, nx = reg.shape

    D1 = np.empty((ny, nx), dtype=float)
    D2 = np.empty((ny, nx), dtype=float)
    sr1 = np.empty((ny, nx), dtype=float)
    s12 = np.empty((ny, nx), dtype=float)
    sa2 = np.empty((ny, nx), dtype=float)
    nusf1 = np.empty((ny, nx), dtype=float)
    nusf2 = np.empty((ny, nx), dtype=float)

    for rid, mat in materials.items():
        mask = reg == rid
        D1[mask] = mat.D1
        D2[mask] = mat.D2
        sr1[mask] = mat.sigma_r1
        s12[mask] = mat.sigma_12
        sa2[mask] = mat.sigma_a2
        nusf1[mask] = mat.nu_sigma_f1
        nusf2[mask] = mat.nu_sigma_f2

    lu1 = splu(_build_2d_sparse_matrix(D1, sr1, dx, dy))
    lu2 = splu(_build_2d_sparse_matrix(D2, sa2, dx, dy))

    s12_f = s12.ravel()
    nusf1_f = nusf1.ravel()
    nusf2_f = nusf2.ravel()

    n = ny * nx
    phi1 = np.ones(n, dtype=float)
    phi2 = np.ones(n, dtype=float)
    fission = nusf1_f * phi1 + nusf2_f * phi2
    if np.sum(fission) <= 0.0:
        raise ValueError("No fissile material present in the 2D core map.")
    fission /= np.linalg.norm(fission)

    k_eff = 1.0
    residual = np.inf
    iterations = 0
    for it in range(1, max_iter + 1):
        iterations = it
        phi1_new = lu1.solve(fission / k_eff)
        phi2_new = lu2.solve(s12_f * phi1_new)
        fission_new = nusf1_f * phi1_new + nusf2_f * phi2_new

        k_new = float(k_eff * np.sum(fission_new) / np.sum(fission))
        norm = float(np.max(phi1_new))
        phi1_new /= norm
        phi2_new /= norm
        fission_new /= norm

        dk = abs(k_new - k_eff) / max(abs(k_new), 1e-15)
        dphi = float(np.max(np.abs(phi2_new - phi2)) / max(float(np.max(np.abs(phi2_new))), 1e-15))
        residual = max(dk, dphi)

        k_eff = k_new
        phi1 = phi1_new
        phi2 = phi2_new
        fission = fission_new
        if residual < tol:
            break

    phi1_2d = phi1.reshape((ny, nx))
    phi2_2d = phi2.reshape((ny, nx))
    power_2d = (nusf1_f * phi1 + nusf2_f * phi2).reshape((ny, nx))

    fuel_mask = (nusf1 + nusf2) > 0.0
    mean_power = float(np.mean(power_2d[fuel_mask]))
    peaking = float(np.max(power_2d[fuel_mask]) / mean_power) if mean_power > 0.0 else 0.0
    power_norm = power_2d / mean_power if mean_power > 0.0 else power_2d

    return Diffusion2G2DResult(
        k_eff=k_eff,
        x=(np.arange(nx, dtype=float) + 0.5) * dx,
        y=(np.arange(ny, dtype=float) + 0.5) * dy,
        phi1=phi1_2d,
        phi2=phi2_2d,
        power=power_norm,
        peaking_factor=peaking,
        iterations=iterations,
        residual=residual,
    )
