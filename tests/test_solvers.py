"""Comprehensive verification suite for the Reactor Physics Atlas solver library."""

from __future__ import annotations

import unittest
import numpy as np

from solvers import (
    DEFAULT_XENON_PARAMS,
    KEEPIN_U235_THERMAL,
    MaterialProperties1G,
    analytical_bare_2g_keff,
    critical_bare_geometry,
    critical_mass_kg,
    equilibrium_analysis,
    equilibrium_iodine_xenon,
    geometric_buckling,
    inhour_reactivity,
    k_effective_1g,
    most_stable_z,
    pwr_fuel_2g,
    semf_binding_energy_per_nucleon,
    solve_2g_1d,
    solve_2g_2d,
    solve_bateman_analytical_2,
    solve_bateman_analytical_3,
    solve_bateman_matrix,
    solve_inhour_roots,
    solve_point_kinetics,
    solve_reflected_slab_1g,
    solve_xenon_general,
    solve_xenon_shutdown,
    water_reflector_2g,
)


class TestNuclearDataSEMF(unittest.TestCase):
    def test_semf_fe56_and_u235_accuracy(self):
        ba_fe56 = semf_binding_energy_per_nucleon(56, 26)
        ba_u235 = semf_binding_energy_per_nucleon(235, 92)
        # Experimental AME2020: Fe-56 = 8.790 MeV, U-235 = 7.591 MeV
        self.assertAlmostEqual(ba_fe56, 8.79, delta=0.10)
        self.assertAlmostEqual(ba_u235, 7.59, delta=0.10)
        self.assertGreater(ba_fe56, ba_u235)

    def test_valley_of_beta_stability(self):
        self.assertEqual(most_stable_z(16), 8)    # O-16
        self.assertEqual(most_stable_z(56), 26)   # Fe-56
        self.assertEqual(most_stable_z(90), 40)   # Zr-90
        self.assertEqual(most_stable_z(235), 92)  # U-235
        self.assertEqual(most_stable_z(238), 94)  # Pu-238 (true A=238 isobaric mass minimum)


class TestBatemanSolvers(unittest.TestCase):
    def test_matrix_vs_analytical_2_nuclide(self):
        t = np.linspace(0.0, 20.0, 41)
        lam1, lam2 = 0.05, 0.35
        n1_0, n2_0 = 1.0e12, 2.0e11
        res = solve_bateman_matrix([lam1, lam2], [n1_0, n2_0], t)
        a1, a2 = solve_bateman_analytical_2(lam1, lam2, n1_0, n2_0, t)
        rel_err_1 = np.max(np.abs(res.concentrations[:, 0] - a1)) / n1_0
        rel_err_2 = np.max(np.abs(res.concentrations[:, 1] - a2)) / n1_0
        self.assertLess(rel_err_1, 1e-12)
        self.assertLess(rel_err_2, 1e-12)

    def test_matrix_vs_analytical_3_nuclide(self):
        t = np.linspace(0.0, 15.0, 31)
        lambdas = [0.10, 0.45, 0.03]
        n0 = [5.0e10, 1.0e10, 2.0e9]
        res = solve_bateman_matrix(lambdas, n0, t)
        a1, a2, a3 = solve_bateman_analytical_3(*lambdas, *n0, t)
        self.assertLess(np.max(np.abs(res.concentrations[:, 0] - a1)) / n0[0], 1e-11)
        self.assertLess(np.max(np.abs(res.concentrations[:, 1] - a2)) / n0[0], 1e-11)
        self.assertLess(np.max(np.abs(res.concentrations[:, 2] - a3)) / n0[0], 1e-11)

    def test_degenerate_eigenvalue_chain(self):
        t = np.linspace(0.0, 10.0, 25)
        lam = 0.25
        res = solve_bateman_matrix([lam, lam], [1.0e6, 0.0], t)
        a1, a2 = solve_bateman_analytical_2(lam, lam, 1.0e6, 0.0, t)
        self.assertLess(np.max(np.abs(res.concentrations[:, 1] - a2)) / 1.0e6, 1e-12)

    def test_atom_conservation_and_branching(self):
        # 0 -> 1 (65%) and 0 -> 2 (35%), both decaying to stable 3
        lambdas = [0.4, 0.2, 0.1, 0.0]
        branching = {(0, 1): 0.65, (0, 2): 0.35, (1, 3): 1.0, (2, 3): 1.0}
        t = np.array([0.0, 1.0, 5.0, 20.0, 200.0])
        res = solve_bateman_matrix(lambdas, [1000.0, 0.0, 0.0, 0.0], t, branching=branching)
        totals = np.sum(res.concentrations, axis=1)
        self.assertTrue(np.allclose(totals, 1000.0, rtol=1e-12))
        self.assertAlmostEqual(res.concentrations[-1, 3], 1000.0, places=5)

    def test_equilibrium_regimes_and_tmax(self):
        sec = equilibrium_analysis(1e-5, 1e-2)
        self.assertEqual(sec["regime"], "secular")
        self.assertAlmostEqual(sec["asymptotic_activity_ratio"], 1.001, delta=1e-3)

        tr = equilibrium_analysis(0.05, 0.25)
        self.assertEqual(tr["regime"], "transient")
        self.assertAlmostEqual(tr["asymptotic_activity_ratio"], 1.25, places=6)
        # Verify t_max maximizes N2(t)
        t_grid = np.linspace(tr["t_max"] - 0.01, tr["t_max"] + 0.01, 5)
        _, n2 = solve_bateman_analytical_2(0.05, 0.25, 1.0, 0.0, t_grid)
        self.assertEqual(int(np.argmax(n2)), 2)

        noneq = equilibrium_analysis(0.5, 0.1)
        self.assertEqual(noneq["regime"], "no_equilibrium")
        self.assertIsNone(noneq["asymptotic_activity_ratio"])


class TestBucklingAndReflectedSlab(unittest.TestCase):
    def setUp(self):
        self.core = MaterialProperties1G(D=0.85, sigma_a=0.065, nu_sigma_f=0.078)

    def test_bare_critical_geometries_yield_unity_keff(self):
        for geom in ("slab", "sphere", "cylinder", "parallelepiped"):
            crit = critical_bare_geometry(geom, self.core.B_m_sq)
            if geom == "slab":
                bg2 = geometric_buckling(geom, {"a": crit["a_tilde"]})
            elif geom == "sphere":
                bg2 = geometric_buckling(geom, {"R": crit["R_tilde"]})
            elif geom == "cylinder":
                bg2 = geometric_buckling(geom, {"R": crit["R_tilde"], "H": crit["H_tilde"]})
            else:
                bg2 = geometric_buckling(geom, {"a": crit["a_tilde"]})
            self.assertAlmostEqual(k_effective_1g(self.core, bg2), 1.0, places=12)

    def test_optimal_cylinder_and_volume_ordering(self):
        v_sph = critical_bare_geometry("sphere", self.core.B_m_sq)["volume_cm3"]
        cyl_opt = critical_bare_geometry("cylinder", self.core.B_m_sq)
        cyl_tall = critical_bare_geometry("cylinder", self.core.B_m_sq, height_to_radius=3.5)
        cyl_flat = critical_bare_geometry("cylinder", self.core.B_m_sq, height_to_radius=0.8)
        v_cube = critical_bare_geometry("cube", self.core.B_m_sq)["volume_cm3"]

        self.assertAlmostEqual(cyl_opt["H_over_D"], np.pi / (np.sqrt(2.0) * 2.4048255576957727), places=6)
        self.assertLess(cyl_opt["volume_cm3"], cyl_tall["volume_cm3"])
        self.assertLess(cyl_opt["volume_cm3"], cyl_flat["volume_cm3"])
        self.assertLess(v_sph, cyl_opt["volume_cm3"])
        self.assertLess(cyl_opt["volume_cm3"], v_cube)
        self.assertGreater(critical_mass_kg(v_sph, 10.5, 0.032), 0.0)

    def test_reflected_slab_savings_and_continuity(self):
        inf_res = solve_reflected_slab_1g(self.core, D_r=0.25, sigma_ar=0.015, reflector_thickness=np.inf)
        thin_res = solve_reflected_slab_1g(self.core, D_r=0.25, sigma_ar=0.015, reflector_thickness=5.0)
        self.assertGreater(inf_res.reflector_savings, 0.0)
        self.assertGreater(inf_res.reflector_savings, thin_res.reflector_savings)
        self.assertGreater(inf_res.albedo, 0.0)
        self.assertLess(inf_res.albedo, 1.0)
        # Verify transcendental residual at solution is zero
        lhs = self.core.D * inf_res.B_c * np.tan(inf_res.B_c * inf_res.core_half_thickness)
        rhs = 0.25 * inf_res.kappa_r
        self.assertAlmostEqual(lhs, rhs, places=10)


class TestTwoGroupDiffusion(unittest.TestCase):
    def test_1d_bare_homogeneous_matches_analytical(self):
        fuel = pwr_fuel_2g(enrichment_wt=3.2, boron_ppm=600.0)
        width = 160.0
        n_cells = 160
        dx = width / n_cells
        res = solve_2g_1d(dx, [1] * n_cells, {1: fuel}, left_bc="zero", right_bc="zero", tol=1e-10)
        B_sq = (np.pi / width) ** 2
        k_exact = analytical_bare_2g_keff(fuel, B_sq)
        self.assertAlmostEqual(res.k_eff, k_exact, delta=1e-4)
        # Bare slab peak-to-average power is pi / 2 = 1.5708
        self.assertAlmostEqual(res.peaking_factor, np.pi / 2.0, delta=0.01)

    def test_1d_reflected_thermal_flux_peak_and_reactivity_gain(self):
        fuel = pwr_fuel_2g(enrichment_wt=3.2, boron_ppm=600.0)
        refl = water_reflector_2g()
        dx = 1.0
        # 120 cm bare fuel vs 25 cm water + 120 cm fuel + 25 cm water
        bare = solve_2g_1d(dx, [1] * 120, {1: fuel})
        reg = [0] * 25 + [1] * 120 + [0] * 25
        reflected = solve_2g_1d(dx, reg, {0: refl, 1: fuel})

        # Reflector strictly increases k_eff
        self.assertGreater(reflected.k_eff, bare.k_eff)
        # Thermal flux peaks inside the water reflector (above interface value!)
        phi2_interface = reflected.phi2[25]
        phi2_refl_max = float(np.max(reflected.phi2[:25]))
        self.assertGreater(phi2_refl_max, phi2_interface)
        # Symmetry check
        self.assertTrue(np.allclose(reflected.phi1, reflected.phi1[::-1], atol=1e-7))
        self.assertTrue(np.allclose(reflected.phi2, reflected.phi2[::-1], atol=1e-7))

    def test_boron_and_control_rod_negative_worth(self):
        f_clean = pwr_fuel_2g(enrichment_wt=3.2, boron_ppm=200.0)
        f_boron = pwr_fuel_2g(enrichment_wt=3.2, boron_ppm=1000.0)
        f_rodded = pwr_fuel_2g(enrichment_wt=3.2, boron_ppm=200.0, rod_inserted=True)
        k_clean = solve_2g_1d(2.0, [1] * 80, {1: f_clean}).k_eff
        k_boron = solve_2g_1d(2.0, [1] * 80, {1: f_boron}).k_eff
        k_rodded = solve_2g_1d(2.0, [1] * 80, {1: f_rodded}).k_eff
        self.assertGreater(k_clean, k_boron)
        self.assertGreater(k_clean, k_rodded)
        # Check boron worth is realistic (~6 to 14 pcm / ppm)
        worth_per_ppm = ((1.0 / k_clean - 1.0 / k_boron) * -1e5) / 800.0
        self.assertGreater(worth_per_ppm, 5.0)
        self.assertLess(worth_per_ppm, 15.0)

    def test_2d_bare_square_matches_analytical(self):
        fuel = pwr_fuel_2g(enrichment_wt=3.2, boron_ppm=500.0)
        n = 25
        L = 200.0
        dx = L / n
        res = solve_2g_2d(dx, dx, np.ones((n, n), dtype=int), {1: fuel}, tol=1e-8)
        B_sq = 2.0 * (np.pi / L) ** 2
        k_exact = analytical_bare_2g_keff(fuel, B_sq)
        self.assertAlmostEqual(res.k_eff, k_exact, delta=5e-4)

    def test_2d_reflected_pwr_symmetry_positivity_and_rods(self):
        fuel = pwr_fuel_2g(enrichment_wt=3.4, boron_ppm=500.0, rod_inserted=False)
        rod = pwr_fuel_2g(enrichment_wt=3.4, boron_ppm=500.0, rod_inserted=True)
        refl = water_reflector_2g()

        n = 21
        core_map = np.zeros((n, n), dtype=int)
        core_map[3:n - 3, 3:n - 3] = 1
        res_aro = solve_2g_2d(10.0, 10.0, core_map, {0: refl, 1: fuel}, tol=1e-8)

        # Strict positivity and 8-fold symmetry
        self.assertTrue(np.all(res_aro.phi1 > 0.0))
        self.assertTrue(np.all(res_aro.phi2 > 0.0))
        self.assertTrue(np.allclose(res_aro.phi2, res_aro.phi2[::-1, :], atol=1e-6))
        self.assertTrue(np.allclose(res_aro.phi2, res_aro.phi2[:, ::-1], atol=1e-6))
        self.assertTrue(np.allclose(res_aro.phi2, res_aro.phi2.T, atol=1e-6))
        self.assertGreater(res_aro.peaking_factor, 1.0)

        # Insert central control rod
        rodded_map = core_map.copy()
        rodded_map[n // 2, n // 2] = 2
        res_rod = solve_2g_2d(10.0, 10.0, rodded_map, {0: refl, 1: fuel, 2: rod}, tol=1e-8)
        self.assertLess(res_rod.k_eff, res_aro.k_eff)
        # Local thermal flux depression at center relative to normalized peak
        c = n // 2
        self.assertLess(res_rod.phi2[c, c] / np.max(res_rod.phi2), res_aro.phi2[c, c] / np.max(res_aro.phi2))


class TestPointKineticsAndInhour(unittest.TestCase):
    def test_inhour_all_seven_roots_and_scram_limit(self):
        beta = KEEPIN_U235_THERMAL.beta_eff
        for dollars in (-5.0, -0.5, 0.0, 0.25, 0.50, 1.20):
            rho = dollars * beta
            sol = solve_inhour_roots(rho)
            self.assertEqual(sol.roots.size, 7)
            for w in sol.roots:
                self.assertAlmostEqual(inhour_reactivity(w), rho, places=10)
            if dollars > 0:
                self.assertGreater(sol.omega_0, 0.0)
            elif dollars < 0:
                self.assertLess(sol.omega_0, 0.0)
                # Cannot decay faster than slowest precursor lambda_1 = 0.0124 s^-1 (~80.6 s period)
                self.assertGreater(sol.omega_0, -KEEPIN_U235_THERMAL.lambda_i[0])

        scram = solve_inhour_roots(-10.0 * beta)
        self.assertAlmostEqual(scram.asymptotic_period, -1.0 / 0.0124, delta=1.5)

    def test_point_kinetics_steady_state(self):
        res = solve_point_kinetics(0.0, (0.0, 20.0), t_eval=np.linspace(0.0, 20.0, 41))
        self.assertTrue(np.allclose(res.n, 1.0, rtol=1e-9, atol=1e-9))

    def test_point_kinetics_prompt_jump_and_asymptotic_period(self):
        beta = KEEPIN_U235_THERMAL.beta_eff
        rho = 0.25 * beta
        inhour = solve_inhour_roots(rho)
        t_eval = np.array([0.0, 0.05, 0.10, 40.0, 60.0])
        res = solve_point_kinetics(rho, (0.0, 60.0), t_eval=t_eval)

        # Prompt jump at t = 0.05 s ~ beta / (beta - rho) = 4/3 = 1.3333
        self.assertAlmostEqual(res.n[1], inhour.prompt_jump_ratio, delta=0.03)
        # Asymptotic inverse period between t = 40 s and t = 60 s matches omega_0
        omega_num = np.log(res.n[4] / res.n[3]) / (t_eval[4] - t_eval[3])
        self.assertAlmostEqual(omega_num, inhour.omega_0, delta=5e-4)

    def test_point_kinetics_prompt_supercritical(self):
        beta = KEEPIN_U235_THERMAL.beta_eff
        rho = 1.20 * beta
        res = solve_point_kinetics(rho, (0.0, 0.25), t_eval=np.linspace(0.0, 0.25, 26))
        self.assertGreater(res.n[-1], 100.0)


class TestXenonPoisoning(unittest.TestCase):
    def test_equilibrium_monotonicity_and_asymptotic_ceiling(self):
        fluxes = [1e12, 1e13, 5e13, 1e14, 1e16]
        worths = [-equilibrium_iodine_xenon(phi)[2] for phi in fluxes]
        for a, b in zip(worths, worths[1:]):
            self.assertLess(a, b)
        p = DEFAULT_XENON_PARAMS
        ceiling_pcm = 1e5 * (p.gamma_I + p.gamma_X) * (p.sigma_f / p.sigma_a)
        self.assertAlmostEqual(worths[-1], ceiling_pcm, delta=5.0)

    def test_shutdown_analytical_matches_ode_and_dead_time(self):
        phi0 = 1.0e14
        t_h = np.linspace(0.0, 48.0, 97)
        ana = solve_xenon_shutdown(phi0, t_hours=t_h, excess_reactivity_pcm=6000.0)
        num = solve_xenon_general(lambda _t: 0.0, (0.0, 48.0), t_hours_eval=t_h, initial_phi=phi0)

        rel_err = np.max(np.abs(ana.worth_pcm - num["worth_pcm"])) / ana.peak_worth_pcm
        self.assertLess(rel_err, 1e-5)
        # Peak occurs around 10–12 hours post-shutdown at phi0 = 1e14
        self.assertGreater(ana.peak_time_hours, 9.5)
        self.assertLess(ana.peak_time_hours, 12.0)
        self.assertGreater(ana.peak_worth_pcm, 3.0 * ana.eq_worth_pcm)
        self.assertGreater(ana.dead_time_duration_hours, 15.0)

        # Higher excess reactivity strictly reduces dead time
        ana_high_ex = solve_xenon_shutdown(phi0, t_hours=t_h, excess_reactivity_pcm=10000.0)
        self.assertLess(ana_high_ex.dead_time_duration_hours, ana.dead_time_duration_hours)


if __name__ == "__main__":
    unittest.main()
