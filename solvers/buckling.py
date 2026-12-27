"""One-group bare homogeneous buckling, critical mass, and reflected slab criticality solvers.

Implements exact analytical criticality relations from Lamarsh & Baratta Ch. 6
and Duderstadt & Hamilton Ch. 5–6.
"""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np
from scipy.optimize import brentq
from scipy.special import jn_zeros

# First root of Bessel function J_0(x) = 0
J0_FIRST_ROOT: float = float(jn_zeros(0, 1)[0])  # 2.4048255576957727


@dataclass(frozen=True)
class MaterialProperties1G:
    """One-group homogeneous core neutronics parameters."""
    D: float           # Diffusion coefficient (cm)
    sigma_a: float     # Macroscopic absorption cross section (cm^-1)
    nu_sigma_f: float  # Macroscopic fission neutron production (cm^-1)

    @property
    def k_inf(self) -> float:
        return self.nu_sigma_f / self.sigma_a

    @property
    def L_sq(self) -> float:
        """Squared diffusion length L^2 = D / Sigma_a (cm^2)."""
        return self.D / self.sigma_a

    @property
    def L(self) -> float:
        """Diffusion length L = sqrt(D / Sigma_a) (cm)."""
        return float(np.sqrt(self.L_sq))

    @property
    def B_m_sq(self) -> float:
        """Material buckling B_m^2 = (nu*Sigma_f - Sigma_a) / D = (k_inf - 1) / L^2 (cm^-2)."""
        return (self.nu_sigma_f - self.sigma_a) / self.D

    @property
    def extrapolation_distance(self) -> float:
        """Transport extrapolation distance d = 2.13 * D (cm)."""
        return 2.13 * self.D


def geometric_buckling(geometry: str, dims: dict[str, float]) -> float:
    """Compute geometric buckling B_g^2 (cm^-2) for standard bare reactor geometries.

    Dimensions are extrapolated dimensions (tilde):
        - 'slab': {'a': full extrapolated thickness} -> (pi / a)^2
        - 'sphere': {'R': extrapolated radius} -> (pi / R)^2
        - 'cylinder': {'R': extrapolated radius, 'H': extrapolated height} -> (j01/R)^2 + (pi/H)^2
        - 'parallelepiped': {'a': ..., 'b': ..., 'c': ...} -> (pi/a)^2 + (pi/b)^2 + (pi/c)^2
    """
    g = geometry.lower().strip()
    if g == "slab":
        return float((np.pi / dims["a"]) ** 2)
    if g == "sphere":
        return float((np.pi / dims["R"]) ** 2)
    if g == "cylinder":
        return float((J0_FIRST_ROOT / dims["R"]) ** 2 + (np.pi / dims["H"]) ** 2)
    if g in ("parallelepiped", "box", "cube"):
        a = dims["a"]
        b = dims.get("b", a)
        c = dims.get("c", a)
        return float((np.pi / a) ** 2 + (np.pi / b) ** 2 + (np.pi / c) ** 2)
    raise ValueError(f"Unsupported geometry: {geometry}")


def k_effective_1g(mat: MaterialProperties1G, B_g_sq: float) -> float:
    """One-group effective multiplication factor k_eff = k_inf / (1 + L^2 * B_g^2)."""
    return float(mat.k_inf / (1.0 + mat.L_sq * B_g_sq))


def critical_bare_geometry(
    geometry: str,
    B_m_sq: float,
    height_to_radius: float | None = None,
) -> dict[str, float]:
    """Compute critical extrapolated dimensions and volume for B_g^2 = B_m^2 (> 0).

    For 'cylinder', if height_to_radius is None, returns the minimum-volume
    optimal cylinder with H/R = sqrt(2) * pi / j01 = 1.84737 (H/D = 0.92369).
    For 'parallelepiped', returns the minimum-volume cube a = b = c.
    """
    if B_m_sq <= 0.0:
        raise ValueError("Criticality requires positive material buckling B_m^2 > 0 (k_inf > 1).")

    B_m = float(np.sqrt(B_m_sq))
    g = geometry.lower().strip()

    if g == "slab":
        a_tilde = float(np.pi / B_m)
        return {"a_tilde": a_tilde, "half_thickness": 0.5 * a_tilde}

    if g == "sphere":
        R_tilde = float(np.pi / B_m)
        vol = float((4.0 / 3.0) * np.pi * R_tilde**3)
        return {"R_tilde": R_tilde, "volume_cm3": vol}

    if g == "cylinder":
        if height_to_radius is None:
            # Minimum volume occurs when (j01/R)^2 = (2/3) B_m^2 and (pi/H)^2 = (1/3) B_m^2
            R_tilde = float(J0_FIRST_ROOT * np.sqrt(1.5) / B_m)
            H_tilde = float(np.pi * np.sqrt(3.0) / B_m)
        else:
            alpha = float(height_to_radius)
            if alpha <= 0.0:
                raise ValueError("height_to_radius must be positive")
            R_tilde = float(np.sqrt(J0_FIRST_ROOT**2 + (np.pi / alpha) ** 2) / B_m)
            H_tilde = float(alpha * R_tilde)
        vol = float(np.pi * R_tilde**2 * H_tilde)
        return {
            "R_tilde": R_tilde,
            "H_tilde": H_tilde,
            "H_over_D": H_tilde / (2.0 * R_tilde),
            "volume_cm3": vol,
        }

    if g in ("parallelepiped", "cube"):
        a_tilde = float(np.sqrt(3.0) * np.pi / B_m)
        return {"a_tilde": a_tilde, "volume_cm3": float(a_tilde**3)}

    raise ValueError(f"Unsupported geometry: {geometry}")


def critical_mass_kg(volume_cm3: float, density_g_cm3: float, fuel_mass_fraction: float = 1.0) -> float:
    """Compute critical fissile or core mass in kilograms."""
    return float(volume_cm3 * density_g_cm3 * fuel_mass_fraction * 1e-3)


@dataclass
class ReflectedSlabResult:
    """Exact 1-group reflected slab criticality solution."""
    core_half_thickness: float      # Critical half-thickness a_c (cm)
    bare_half_thickness: float      # Bare critical half-thickness a_0 = pi / (2 B_c) (cm)
    reflector_savings: float        # delta = a_0 - a_c (cm)
    albedo: float                   # Reflector albedo beta = (1 - 2 D_r kappa_r coth(kappa_r b)) / (1 + ...)
    B_c: float                      # Core buckling sqrt(B_m^2) (cm^-1)
    kappa_r: float                  # Reflector inverse diffusion length 1/L_r (cm^-1)
    x: np.ndarray                   # Spatial mesh across [0, a_c + b_plot] (cm)
    flux: np.ndarray                # Normalized spatial flux phi(x) with phi(0) = 1.0


def solve_reflected_slab_1g(
    core: MaterialProperties1G,
    D_r: float,
    sigma_ar: float,
    reflector_thickness: float = np.inf,
    n_points: int = 300,
) -> ReflectedSlabResult:
    """Solve exact 1-group symmetric reflected slab criticality transcendental equation.

    Core region:      0 <= |x| <= a_c,  phi_c(x) = cos(B_c * x)
    Reflector region: a_c <= |x| <= a_c + b_tilde,
                      phi_r(x) = phi_c(a_c) * sinh(kappa_r*(a_c + b_tilde - x)) / sinh(kappa_r*b_tilde)
                      (or exp(-kappa_r*(x - a_c)) for infinite reflector)

    Continuity of flux and Fickian current at x = a_c gives:
        D_c * B_c * tan(B_c * a_c) = D_r * kappa_r * coth(kappa_r * b_tilde)
    """
    if core.B_m_sq <= 0.0:
        raise ValueError("Core must have k_inf > 1 (B_m^2 > 0) for criticality.")

    B_c = float(np.sqrt(core.B_m_sq))
    kappa_r = float(np.sqrt(sigma_ar / D_r))
    a_bare = float(np.pi / (2.0 * B_c))

    if np.isinf(reflector_thickness):
        coth_term = 1.0
        b_eff = 4.0 / kappa_r
    else:
        if reflector_thickness <= 0.0:
            raise ValueError("reflector_thickness must be positive or np.inf")
        b_eff = float(reflector_thickness)
        coth_term = float(1.0 / np.tanh(kappa_r * b_eff))

    rhs = D_r * kappa_r * coth_term

    def residual(a_c: float) -> float:
        return core.D * B_c * np.tan(B_c * a_c) - rhs

    # Exact root lies strictly inside (0, pi / (2 B_c))
    a_c = float(brentq(residual, 1e-12, a_bare * (1.0 - 1e-12)))
    delta = a_bare - a_c

    # Reflector albedo beta = J_- / J_+ at interface:
    # From diffusion theory: J / phi = D_r * kappa_r * coth(kappa_r * b_tilde) = rhs
    # J_+ = phi/4 + J/2, J_- = phi/4 - J/2 => beta = (1 - 2*rhs) / (1 + 2*rhs)
    albedo = float((1.0 - 2.0 * rhs) / (1.0 + 2.0 * rhs))

    # Build spatial flux profile on [0, a_c + b_eff]
    n_core = max(20, int(n_points * a_c / (a_c + b_eff)))
    n_refl = max(20, n_points - n_core)
    x_core = np.linspace(0.0, a_c, n_core)
    x_refl = np.linspace(a_c, a_c + b_eff, n_refl)[1:]

    phi_core = np.cos(B_c * x_core)
    phi_if = float(np.cos(B_c * a_c))
    if np.isinf(reflector_thickness):
        phi_refl = phi_if * np.exp(-kappa_r * (x_refl - a_c))
    else:
        phi_refl = phi_if * np.sinh(kappa_r * (a_c + b_eff - x_refl)) / np.sinh(kappa_r * b_eff)

    x_all = np.concatenate([x_core, x_refl])
    phi_all = np.concatenate([phi_core, phi_refl])

    return ReflectedSlabResult(
        core_half_thickness=a_c,
        bare_half_thickness=a_bare,
        reflector_savings=delta,
        albedo=albedo,
        B_c=B_c,
        kappa_r=kappa_r,
        x=x_all,
        flux=phi_all,
    )
