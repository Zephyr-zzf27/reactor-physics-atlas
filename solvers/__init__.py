"""Reactor Physics Atlas — Verified Numerical Solver Library.

Modules:
    - nuclear_data: Fundamental physical constants, Bethe-Weizsaecker SEMF, Keepin delayed neutron data.
    - bateman: Matrix exponential & analytical Bateman radioactive decay chain solvers.
    - buckling: Bare homogeneous buckling, critical mass, and 1-group reflected slab criticality.
    - diffusion_2g: 1D and 2D two-group neutron diffusion finite-difference eigenvalue solvers.
    - kinetics: Stiff 6-group Point Reactor Kinetics Radau ODE solver & exact Inhour root finder.
    - xenon: Coupled I-135 -> Xe-135 fission product poisoning & shutdown dead-time solver.
"""

from .nuclear_data import (
    AMU_MEV,
    AVOGADRO,
    BARN_CM2,
    EXPERIMENTAL_BA_MEV,
    FISSION_ENERGY_MEV,
    KEEPIN_PU239_THERMAL,
    KEEPIN_U235_THERMAL,
    K_BOLTZMANN_EV,
    SEMF_COEFFS,
    DelayedNeutronData,
    most_stable_z,
    semf_binding_energy,
    semf_binding_energy_per_nucleon,
)
from .bateman import (
    BatemanResult,
    build_decay_matrix,
    equilibrium_analysis,
    solve_bateman_analytical_2,
    solve_bateman_analytical_3,
    solve_bateman_matrix,
)
from .buckling import (
    J0_FIRST_ROOT,
    MaterialProperties1G,
    ReflectedSlabResult,
    critical_bare_geometry,
    critical_mass_kg,
    geometric_buckling,
    k_effective_1g,
    solve_reflected_slab_1g,
)
from .diffusion_2g import (
    Diffusion2G1DResult,
    Diffusion2G2DResult,
    TwoGroupMaterial,
    analytical_bare_2g_keff,
    pwr_fuel_2g,
    solve_2g_1d,
    solve_2g_2d,
    water_reflector_2g,
)
from .kinetics import (
    InhourSolution,
    PointKineticsResult,
    inhour_reactivity,
    solve_inhour_roots,
    solve_point_kinetics,
)
from .xenon import (
    DEFAULT_XENON_PARAMS,
    XenonParameters,
    XenonShutdownResult,
    equilibrium_iodine_xenon,
    solve_xenon_general,
    solve_xenon_shutdown,
)

__all__ = [
    "AMU_MEV",
    "AVOGADRO",
    "BARN_CM2",
    "EXPERIMENTAL_BA_MEV",
    "FISSION_ENERGY_MEV",
    "KEEPIN_PU239_THERMAL",
    "KEEPIN_U235_THERMAL",
    "K_BOLTZMANN_EV",
    "SEMF_COEFFS",
    "DelayedNeutronData",
    "most_stable_z",
    "semf_binding_energy",
    "semf_binding_energy_per_nucleon",
    "BatemanResult",
    "build_decay_matrix",
    "equilibrium_analysis",
    "solve_bateman_analytical_2",
    "solve_bateman_analytical_3",
    "solve_bateman_matrix",
    "J0_FIRST_ROOT",
    "MaterialProperties1G",
    "ReflectedSlabResult",
    "critical_bare_geometry",
    "critical_mass_kg",
    "geometric_buckling",
    "k_effective_1g",
    "solve_reflected_slab_1g",
    "Diffusion2G1DResult",
    "Diffusion2G2DResult",
    "TwoGroupMaterial",
    "analytical_bare_2g_keff",
    "pwr_fuel_2g",
    "solve_2g_1d",
    "solve_2g_2d",
    "water_reflector_2g",
    "InhourSolution",
    "PointKineticsResult",
    "inhour_reactivity",
    "solve_inhour_roots",
    "solve_point_kinetics",
    "DEFAULT_XENON_PARAMS",
    "XenonParameters",
    "XenonShutdownResult",
    "equilibrium_iodine_xenon",
    "solve_xenon_general",
    "solve_xenon_shutdown",
]
