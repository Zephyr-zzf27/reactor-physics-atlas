# Reactor Physics Atlas

**Tier 02 of 05 · Nuclear Engineering Curriculum & Computational Spine**  
18-chapter lecture notes, verified Python/NumPy/SciPy neutronics & kinetics solvers, publication-grade vector figures, and an interactive browser workbench for Nuclear Reactor Physics.

[![Workbench](https://img.shields.io/badge/Interactive_Workbench-GitHub_Pages-123B5D?style=flat-square)](https://zephyr-zzf27.github.io/reactor-physics-atlas/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B_NumPy%2FSciPy-4B5563?style=flat-square)](solvers/)
[![Unit Tests](https://img.shields.io/badge/Verification-21%2F21_Tests_Passing-1F6E5C?style=flat-square)](tests/test_solvers.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-6B7280?style=flat-square)](LICENSE)

[Interactive Workbench](https://zephyr-zzf27.github.io/reactor-physics-atlas/) · [简体中文版 README](README.zh-CN.md) · [Formula Cheatsheet](notes/CHEATSHEET.md) · [Bilingual Glossary](notes/GLOSSARY.md)

---

## Scope & Curriculum Position (Tier 02 of 05)

**Reactor Physics Atlas** occupies **Tier 02** of a five-tier undergraduate/graduate computational curriculum in **Nuclear Engineering and Nuclear Technology** at **Harbin Engineering University (哈尔滨工程大学)**. It translates the applied mathematics foundations of **Tier 01 (`01 mathematical-physics-map`)** into deterministic neutron transport, multigroup diffusion criticality, stiff point kinetics, and fission-product poisoning models, providing analytical benchmarks and core power distributions consumed downstream by **Tier 03 (`03 neutron-montecarlo-lab`)** and **Tier 04 (`04 pwr-thermohydraulics-sim`)**.

### Primary Textbook Grounding

All derivations, cross-section conventions, delayed-neutron constants, and worked problems are traced directly to five canonical references:

1. **谢仲生**，《核反应堆物理分析》（第四版），西安交通大学出版社，2015（国内核工程本科核心教材）
2. **J. R. Lamarsh & A. J. Baratta**, *Introduction to Nuclear Engineering*, 4th Ed., Pearson, 2018
3. **J. J. Duderstadt & L. J. Hamilton**, *Nuclear Reactor Analysis*, Wiley, 1976
4. **W. M. Stacey**, *Nuclear Reactor Physics*, 3rd Ed., Wiley-VCH, 2018
5. **G. R. Keepin**, *Physics of Nuclear Kinetics*, Addison-Wesley, 1965

<p align="center">
  <img src="assets/figures/06-curriculum-dag.svg" alt="18-Chapter Reactor Physics Curriculum Dependency Map" width="100%" />
</p>

---

## Derivation & Textbook Traceability Table

Shared physical constants, AME2020 binding-energy data, Bethe–Weizsäcker SEMF routines, and Keepin (1965) 6-group delayed-neutron tables reside in [`solvers/nuclear_data.py`](solvers/nuclear_data.py). Each of the five numerical solver modules maps as follows:

| Solver Module | Governing Equations & Numerical Method | Primary Textbook Chapters | Upstream Prerequisites (`01 mathematical-physics-map`) | Downstream Consumers |
| :--- | :--- | :--- | :--- | :--- |
| [`bateman.py`](solvers/bateman.py) | $\frac{d\mathbf{N}}{dt} = \mathbf{A}\mathbf{N}$, $\mathbf{N}(t) = e^{\mathbf{A}t}\mathbf{N}_0$ (`scipy.linalg.expm` + analytical 2/3-nuclide & secular/transient equilibrium) | 谢仲生 第1、7章 · Lamarsh Ch. 2 · Duderstadt Ch. 2, 15 · Stacey Ch. 1, 6 | Linear ODE systems, matrix exponential, Jordan degenerate eigenvalues | Decay-heat source terms (`04 pwr-thermohydraulics-sim`), depletion cross-checks |
| [`buckling.py`](solvers/buckling.py) | $\nabla^2\phi + B_m^2\phi = 0$, $B_g^2 = B_m^2$; $D_c B_c \tan(B_c a) = D_r \kappa_r \coth(\kappa_r T)$ (Bessel $J_0$, `brentq` root-finding) | 谢仲生 第3、4、5章 · Lamarsh Ch. 5–6 · Duderstadt Ch. 5–6 · Stacey Ch. 3 | Helmholtz / Sturm–Liouville eigenfunctions, Bessel $J_0$, transcendental roots | Criticality & reflector-savings benchmarks (`03 neutron-montecarlo-lab`) |
| [`diffusion_2g.py`](solvers/diffusion_2g.py) | $-\nabla\cdot(D_1\nabla\phi_1) + \Sigma_{R1}\phi_1 = \frac{1}{k}(\nu\Sigma_{f1}\phi_1 + \nu\Sigma_{f2}\phi_2)$, $-\nabla\cdot(D_2\nabla\phi_2) + \Sigma_{a2}\phi_2 = \Sigma_{1\to 2}\phi_1$ (harmonic-mean interface $D$, banded / sparse LU power iteration) | 谢仲生 第5、8章 · Lamarsh Ch. 6 · Duderstadt Ch. 7, 10 · Stacey Ch. 3 | Elliptic BVP finite differences, sparse linear algebra, Perron–Frobenius power iteration | 1D/2D flux & $k_{\text{eff}}$ verification (`03 neutron-montecarlo-lab`); radial/axial peaking $F_q, F_{\Delta H}$ (`04 pwr-thermohydraulics-sim`) |
| [`kinetics.py`](solvers/kinetics.py) | $\frac{dn}{dt} = \frac{\rho - \beta}{\Lambda}n + \sum_{i=1}^6 \lambda_i C_i$, $\frac{dC_i}{dt} = \frac{\beta_i}{\Lambda}n - \lambda_i C_i$; $\rho(\omega) = \omega\Lambda + \sum_{i=1}^6 \frac{\omega\beta_i}{\omega+\lambda_i}$ (`Radau` implicit ODE + exact 7-root Inhour finder) | 谢仲生 第8、9章 · Lamarsh Ch. 7 · Duderstadt Ch. 6 · Stacey Ch. 5 · Keepin Ch. 4, 7 | Stiff ODE systems, implicit Runge–Kutta / Jacobian evaluation, rational pole bracketing | Coupled reactivity-feedback power transients $n(t)/n_0$ (`04 pwr-thermohydraulics-sim`) |
| [`xenon.py`](solvers/xenon.py) | $\frac{dI}{dt} = \gamma_I\Sigma_f\phi - \lambda_I I$, $\frac{dX}{dt} = \gamma_X\Sigma_f\phi + \lambda_I I - (\lambda_X + \sigma_{aX}\phi)X$, $\rho_{\text{Xe}} = -\frac{\sigma_{aX}X}{\Sigma_a}$ (analytical shutdown + `Radau` general $\phi(t)$ + dead-time `brentq`) | 谢仲生 第7章 · Lamarsh Ch. 7 · Duderstadt Ch. 15 · Stacey Ch. 6 | Coupled first-order linear ODEs, non-autonomous IVPs, interval root-finding | Shutdown reactivity margin & load-follow xenon axial-offset boundary conditions (`04 pwr-thermohydraulics-sim`) |

---

## Numerical Figures (Generated Directly from `solvers/`)

All six vector SVG figures in `assets/figures/` are computed programmatically from `solvers/` via [`scripts/generate_figures.py`](scripts/generate_figures.py) with no matplotlib dependency.

<p align="center">
  <img src="assets/figures/03-two-group-flux-profile.svg" alt="1D Two-Group Reflected PWR Neutron Flux Profile" width="100%" />
</p>

<p align="center">
  <img src="assets/figures/04-inhour-and-kinetics.svg" alt="Six-Group Point Reactor Kinetics and Inhour Dispersion" width="49%" />
  <img src="assets/figures/05-xenon-dead-time.svg" alt="Xenon-135 Shutdown Poisoning and Dead-Time Curves" width="49%" />
</p>

---

## Verified Numerical Benchmarks

All 21 unit tests in [`tests/test_solvers.py`](tests/test_solvers.py) verify analytical identities and textbook benchmarks:

| Solver Module | Benchmark Problem | Verified Solver Result | Physical Reference |
| :--- | :--- | :---: | :---: |
| `nuclear_data.py` | SEMF $B/A$ for $^{56}\text{Fe}$ & $^{235}\text{U}$ | $8.846,\; 7.645\text{ MeV}$ | AME2020: $8.790,\; 7.591\text{ MeV}$ ($<0.8\%$) |
| `bateman.py` | Matrix `expm` vs. 2- & 3-nuclide closed form | Rel. error $< 10^{-11}$ | Exact + degenerate $\lambda_1 = \lambda_2$ safe |
| `buckling.py` | Minimum-volume bare cylinder $\tilde{H}/\tilde{D}$ | $0.923743$ | Exact $\pi / (\sqrt{2}\,j_{0,1})$ |
| `diffusion_2g.py` | 1D Reflected PWR ($140\text{ cm}$ fuel + $25\text{ cm }\text{H}_2\text{O}$) | $k_{\text{eff}} = 1.18705$, $+536\text{ pcm}$, $F_q = 1.395$ | Reflector thermal peak $+51\%$ above interface |
| `kinetics.py` | Keepin $^{235}\text{U}$ $+\$0.50$ & SCRAM $-\$5.00$ | $T = +5.76\text{ s}$ / $T = -81.20\text{ s}$ | Matches $-1/\lambda_1 = -80.6\text{ s}$ SCRAM floor |
| `xenon.py` | Shutdown peak at $\phi_0 = 10^{14}\text{ n/cm}^2\text{s}$ | $13{,}456\text{ pcm}$ @ $10.27\text{ h}$ ($17.8\text{ h}$ dead-time @ $10\text{k pcm}$) | Matches Lamarsh Fig. 7.12 / Duderstadt Fig. 15-4 |

---

## Interactive Browser Workbench (`docs/`)

Static web application compiled via `node build.mjs` with local offline KaTeX and Marked in `docs/vendor/`, light-first archival typography (with matte dark mode toggle), and EN/中文 interface switching:

- **Tab 01 · 2D Core Criticality**: $25\times 25$ two-group finite-difference solver with red-black SOR power iteration, adjustable $^{235}\text{U}$ enrichment and soluble boron, critical boron bisection search ($k_{\text{eff}} = 1.0$), $\text{H}_2\text{O}$ reflector vs. bare vacuum BC, clickable control rod assemblies (Banks A–D and individual cells), 2D flux/power heatmap, and $y = 0$ midplane slice.
- **Tab 02 · Kinetics & Xenon Lab**: Real-time 6-group Crank–Nicolson Schur-eliminated point kinetics solver (Keepin $^{235}\text{U}$ / $^{239}\text{Pu}$, Doppler fuel temperature feedback $\alpha_F = -2.5\text{ pcm/K}$, step insertions & SCRAM) alongside an interactive $^{135}\text{I} \to {}^{135}\text{Xe}$ shutdown, load-follow, and fresh-startup dead-time simulator.
- **Tab 03 · 18-Chapter Atlas**: Searchable monograph reader rendering all 18 Markdown chapters and embedded SVG figures with offline KaTeX.
- **Tab 04 · Reference & Calculator**: Instant state converter ($k_{\text{eff}} \leftrightarrow \rho$, $T_{1/2} \leftrightarrow \lambda, \tau$, $T \leftrightarrow E_p, v_p$), five-textbook crosswalk, Master Formula Cheatsheet, EN/中文 Glossary, and 6-figure SVG gallery.

---

## 18-Chapter Curriculum Index

| Tier | Ch. | Title (EN / 中文) | Solver / Figure |
| :--- | :---: | :--- | :--- |
| **I · Microscopic & Moderation** | 01 | [Binding Energy, Bethe–Weizsäcker SEMF & Reaction Q-Values](notes/01-binding-energy-and-semf.md) · 核结合能与液滴公式 | `nuclear_data.py` · Fig. 01 |
| | 02 | [Radioactive Decay Laws, Bateman Equations & Equilibrium](notes/02-radioactive-decay-and-bateman.md) · 放射性衰变与贝特曼方程 | `bateman.py` · Fig. 02 |
| | 03 | [Neutron Cross Sections, Breit–Wigner & Doppler Broadening](notes/03-cross-sections-and-doppler.md) · 中子截面与多普勒展宽 | `nuclear_data.py` |
| | 04 | [Neutron Moderation, Lethargy & Resonance Escape](notes/04-moderation-and-slowing-down.md) · 中子慢化与逃脱共振俘获 | `diffusion_2g.py` |
| **II · Diffusion & Criticality** | 05 | [Maxwell–Boltzmann Thermal Spectra & Six-Factor Formula](notes/05-thermal-spectra-and-six-factor.md) · 热中子能谱与六因子公式 | `buckling.py` |
| | 06 | [Neutron Diffusion Theory, Fick's Law & Diffusion Length](notes/06-neutron-diffusion-theory.md) · 扩散理论与斐克定律 | `buckling.py` |
| | 07 | [Bare Homogeneous Reactors: $B_g^2 = B_m^2$](notes/07-bare-homogeneous-reactors.md) · 裸均匀堆几何与材料曲率 | `buckling.py` |
| | 08 | [Reflected Reactors, Reflector Savings $\delta$ & Albedo](notes/08-reflected-reactors-and-albedo.md) · 反射层节省与反照率 | `buckling.py` |
| | 09 | [Two-Group & Multi-Group Neutron Diffusion Theory](notes/09-two-group-diffusion.md) · 两群与多群中子扩散理论 | `diffusion_2g.py` · Fig. 03 |
| **III · Kinetics & Fuel Cycle** | 10 | [Point Reactor Kinetics, 6-Group Delayed Neutrons & Inhour](notes/10-point-kinetics-and-inhour.md) · 点堆动力学与倒时数方程 | `kinetics.py` · Fig. 04 |
| | 11 | [Reactivity Feedback: Doppler & Moderator Temperature/Void](notes/11-reactivity-feedback.md) · 多普勒与慢化剂反应性反馈 | `kinetics.py` |
| | 12 | [Fission Product Poisoning: $^{135}\text{Xe}$, $^{149}\text{Sm}$ & Dead-Time](notes/12-xenon-and-samarium-poisoning.md) · 氙/钐中毒与碘坑死时间 | `xenon.py` · Fig. 05 |
| | 13 | [Fuel Burnup, Depletion, Conversion Ratio & Pu Breeding](notes/13-burnup-depletion-and-breeding.md) · 燃料燃耗与钚增殖 | `bateman.py` |
| **IV · Core Design & Transport** | 14 | [Control Rod Worth, Perturbation Theory & $1/M$ Approach](notes/14-control-rods-and-perturbation.md) · 控制棒价值与 $1/M$ 外推 | `diffusion_2g.py` |
| | 15 | [Core Fuel Management, Low-Leakage Loading & $F_q, F_{\Delta H}$](notes/15-core-fuel-management.md) · 堆芯燃料管理与功率峰因子 | `diffusion_2g.py` |
| | 16 | [Boltzmann Neutron Transport Equation ($S_N$ & $P_N$)](notes/16-boltzmann-transport-equation.md) · 玻尔兹曼中子输运方程 | $S_N / P_N$ |
| **V · Systems & Frontier** | 17 | [PWRs (HPR1000 / 华龙一号), SMRs & Marine Nuclear Propulsion](notes/17-pwr-hpr1000-smr-and-marine.md) · 华龙一号、小型堆与舰船核动力 | PWR / Marine |
| | 18 | [Generation-IV Reactors (HTGR, SFR, MSR) & Fusion Hybrids](notes/18-gen-iv-and-fusion-hybrids.md) · 四代先进堆与聚变裂变混合堆 | Fig. 06 |

---

## Quickstart

### 1. Run Python Verification Suite & Regenerate Figures

```bash
# Run all 21 numerical verification tests (Python 3.10+, NumPy, SciPy)
python -m unittest discover -s tests -v

# Regenerate all 6 vector SVG figures from solvers/
python scripts/generate_figures.py
```

```python
from solvers import pwr_fuel_2g, water_reflector_2g, solve_2g_1d, solve_xenon_shutdown

# 1D Reflected PWR Two-Group Criticality
res = solve_2g_1d(
    dx=0.5,
    region_ids=[0] * 50 + [1] * 280 + [0] * 50,
    materials={0: water_reflector_2g(), 1: pwr_fuel_2g(enrichment_wt=3.2, boron_ppm=600.0)},
)
print(f"k_eff = {res.k_eff:.5f}, peaking F_q = {res.peaking_factor:.3f}")

# Post-Shutdown Xe-135 Dead-Time Analysis
xe = solve_xenon_shutdown(phi0=1.0e14, excess_reactivity_pcm=10000.0)
print(f"Peak Xe = {xe.peak_worth_pcm:.0f} pcm at {xe.peak_time_hours:.2f} h (dead-time: {xe.dead_time_duration_hours:.1f} h)")
```

### 2. Rebuild & Serve the Browser Workbench

```bash
# Compile 18 Markdown chapters + SVGs + offline KaTeX/Marked into docs/
node build.mjs

# Preview locally at http://localhost:8000
python -m http.server 8000 --directory docs
```

---

## Repository Layout

```text
reactor-physics-atlas/
├── notes/                  # 18 Markdown chapters + CHEATSHEET.md + GLOSSARY.md
├── solvers/                # NumPy/SciPy numerical solvers (Bateman, Buckling, 2G Diffusion, Kinetics, Xenon)
├── tests/                  # 21 analytical & benchmark verification tests
├── scripts/                # Pure-XML vector SVG generator (generate_figures.py)
├── assets/figures/         # 6 publication-grade white-paper vector SVG figures
├── docs/                   # Static GitHub Pages workbench (offline KaTeX & Marked)
├── build.mjs               # Static bundle builder for docs/data.js & vendor sync
├── CITATION.cff            # Academic citation metadata
└── LICENSE                 # MIT License (Copyright 2026 Zefeng Zhang)
```

---

## Author & Citation

**Zefeng Zhang (张泽峰 · [@Zephyr-zzf27](https://github.com/Zephyr-zzf27))**  
B.Eng. Student, Nuclear Engineering and Nuclear Technology (2025 Cohort)  
College of Nuclear Science and Technology, Harbin Engineering University (哈尔滨工程大学)  
Contact: `3526575431@qq.com` · Portal: [`zephyr-zzf27.github.io`](https://zephyr-zzf27.github.io/)

For academic citation metadata, see [`CITATION.cff`](CITATION.cff).
