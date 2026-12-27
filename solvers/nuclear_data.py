"""Fundamental nuclear physics constants, SEMF binding energy, and canonical reference data.

References:
    - J. R. Lamarsh & A. J. Baratta, *Introduction to Nuclear Engineering*, 3rd/4th Ed.
    - J. J. Duderstadt & L. J. Hamilton, *Nuclear Reactor Analysis* (1976).
    - W. M. Stacey, *Nuclear Reactor Physics*, 3rd Ed. (2018).
    - G. R. Keepin, *Physics of Nuclear Kinetics* (1965).
"""

from __future__ import annotations

from dataclasses import dataclass
import numpy as np

# Fundamental physical constants
AVOGADRO: float = 6.02214076e23        # mol^-1
AMU_MEV: float = 931.49410242          # MeV / c^2 per atomic mass unit
K_BOLTZMANN_EV: float = 8.617333262e-5 # eV / K
M_NEUTRON_U: float = 1.00866491595     # u
M_PROTON_U: float = 1.007276466621     # u
M_H1_U: float = 1.00782503223          # u (neutral 1H atom)
BARN_CM2: float = 1.0e-24              # cm^2 per barn
EV_PER_JOULE: float = 6.241509074e18   # eV / J
MEV_TO_JOULE: float = 1.602176634e-13  # J / MeV
THERMAL_E0_EV: float = 0.0253          # eV at T = 293.6 K
THERMAL_V0_CM_S: float = 2.20e5        # cm / s at 0.0253 eV
FISSION_ENERGY_MEV: float = 200.0      # Recoverable energy per U-235 fission (MeV)

# Bethe-Weizsaecker Semi-Empirical Mass Formula (SEMF) coefficients (MeV)
# Rohlf (1994) / Krane standard parameterization
SEMF_COEFFS = {
    "a_v": 15.75,   # Volume term (MeV)
    "a_s": 17.80,   # Surface term (MeV)
    "a_c": 0.711,   # Coulomb term (MeV)
    "a_a": 23.70,   # Asymmetry term (MeV)
    "a_p": 11.18,   # Pairing term (MeV)
}


def semf_binding_energy(
    A: int | np.ndarray,
    Z: int | np.ndarray,
    coeffs: dict[str, float] | None = None,
) -> float | np.ndarray:
    """Compute total nuclear binding energy B(A, Z) in MeV via Bethe-Weizsaecker SEMF.

    B(A, Z) = a_v*A - a_s*A^(2/3) - a_c*Z*(Z-1)/A^(1/3)
              - a_a*(A - 2Z)^2 / A + delta(A, Z)

    where delta(A, Z) = +a_p / sqrt(A) for even-even, 0 for odd-A, -a_p / sqrt(A) for odd-odd.
    """
    c = SEMF_COEFFS if coeffs is None else coeffs
    scalar = np.ndim(A) == 0 and np.ndim(Z) == 0
    A_arr = np.asarray(A, dtype=float)
    Z_arr = np.asarray(Z, dtype=float)
    N_arr = A_arr - Z_arr

    vol = c["a_v"] * A_arr
    surf = c["a_s"] * np.power(A_arr, 2.0 / 3.0)
    coul = c["a_c"] * Z_arr * (Z_arr - 1.0) / np.power(A_arr, 1.0 / 3.0)
    asym = c["a_a"] * np.square(A_arr - 2.0 * Z_arr) / A_arr

    z_even = (np.round(Z_arr).astype(int) % 2) == 0
    n_even = (np.round(N_arr).astype(int) % 2) == 0
    pair_sign = np.where(z_even & n_even, 1.0, np.where((~z_even) & (~n_even), -1.0, 0.0))
    pair = pair_sign * c["a_p"] / np.sqrt(A_arr)

    B = vol - surf - coul - asym + pair
    return float(B) if scalar else B


def semf_binding_energy_per_nucleon(A: int | np.ndarray, Z: int | np.ndarray) -> float | np.ndarray:
    """Return binding energy per nucleon B(A, Z) / A in MeV."""
    return semf_binding_energy(A, Z) / np.asarray(A, dtype=float)


def most_stable_z(A: int | np.ndarray, coeffs: dict[str, float] | None = None) -> int | np.ndarray:
    """Return the valley-of-beta-stability integer Z*(A) minimizing exact SEMF atomic mass.

    Minimizes M(A, Z) = Z*m_H + (A - Z)*m_n - B_SEMF(A, Z)/c^2 over integer Z,
    accounting for neutron-hydrogen mass difference and even-even pairing.
    """
    c = SEMF_COEFFS if coeffs is None else coeffs
    scalar = np.ndim(A) == 0
    A_arr = np.atleast_1d(np.asarray(A, dtype=int))
    dm_mev = (M_NEUTRON_U - M_H1_U) * AMU_MEV

    z_best = np.empty_like(A_arr)
    for idx, a_val in enumerate(A_arr):
        z_approx = int(
            np.rint(
                (a_val / 2.0)
                * (1.0 + (dm_mev + c["a_c"] * a_val ** (-1.0 / 3.0)) / (4.0 * c["a_a"]))
                / (1.0 + (c["a_c"] / (4.0 * c["a_a"])) * a_val ** (2.0 / 3.0))
            )
        )
        z_candidates = np.arange(max(1, z_approx - 3), min(a_val, z_approx + 4))
        # Relative atomic mass excess (MeV): -Z * dm_mev - B(A, Z)
        B_vals = semf_binding_energy(np.full_like(z_candidates, a_val), z_candidates, coeffs=c)
        mass_obj = -z_candidates * dm_mev - B_vals
        z_best[idx] = int(z_candidates[int(np.argmin(mass_obj))])

    return int(z_best[0]) if scalar else z_best


@dataclass(frozen=True)
class DelayedNeutronData:
    """Six-group delayed neutron kinetic parameters (Keepin 1965)."""
    name: str
    beta_i: np.ndarray    # Fractional delayed neutron yields per group
    lambda_i: np.ndarray  # Precursor decay constants (s^-1)
    Lambda: float         # Prompt neutron generation time (s)

    @property
    def beta_eff(self) -> float:
        return float(np.sum(self.beta_i))

    @property
    def mean_precursor_lifetime(self) -> float:
        """Mean delayed neutron precursor lifetime tau_d = (1/beta) * sum(beta_i / lambda_i)."""
        return float(np.sum(self.beta_i / self.lambda_i) / self.beta_eff)


# Keepin (1965) U-235 thermal fission 6-group parameters (beta_eff = 0.00650)
KEEPIN_U235_THERMAL = DelayedNeutronData(
    name="U-235 Thermal Fission (Keepin 1965)",
    beta_i=np.array([0.000215, 0.001424, 0.001274, 0.002568, 0.000748, 0.000271], dtype=float),
    lambda_i=np.array([0.0124, 0.0305, 0.111, 0.301, 1.14, 3.01], dtype=float),
    Lambda=5.0e-5,
)

# Keepin (1965) Pu-239 thermal fission 6-group parameters (beta_eff = 0.00210)
KEEPIN_PU239_THERMAL = DelayedNeutronData(
    name="Pu-239 Thermal Fission (Keepin 1965)",
    beta_i=np.array([0.000073, 0.000626, 0.000443, 0.000685, 0.000181, 0.000092], dtype=float),
    lambda_i=np.array([0.0128, 0.0301, 0.124, 0.325, 1.12, 2.69], dtype=float),
    Lambda=4.0e-5,
)

# Canonical experimental binding energies per nucleon (AME2020, MeV)
EXPERIMENTAL_BA_MEV: list[tuple[str, int, int, float]] = [
    ("2H", 2, 1, 1.11228),
    ("3H", 3, 1, 2.82727),
    ("4He", 4, 2, 7.07392),
    ("6Li", 6, 3, 5.33233),
    ("12C", 12, 6, 7.68014),
    ("16O", 16, 8, 7.97621),
    ("56Fe", 56, 26, 8.79035),
    ("62Ni", 62, 28, 8.79455),
    ("90Zr", 90, 40, 8.70997),
    ("135Xe", 135, 54, 8.39767),
    ("208Pb", 208, 82, 7.86745),
    ("235U", 235, 92, 7.59091),
    ("238U", 238, 92, 7.57012),
    ("239Pu", 239, 94, 7.56032),
]
