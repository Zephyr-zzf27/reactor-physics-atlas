# Chapter 03 · Neutron Cross Sections, Mean Free Path, Breit–Wigner Resonances & Doppler Broadening
# 第三章 · 中子截面、平均自由程、布赖特–维格纳共振与多普勒展宽

> **Tier:** I · Microscopic Foundations | **Prerequisites:** Chapters 01–02  
> **Canonical Sources:** Lamarsh & Baratta Ch. 3; Duderstadt & Hamilton Ch. 2; Stacey Ch. 1  
> **Solver Reference:** [`solvers/nuclear_data.py`](../solvers/nuclear_data.py)

---

## 1. Physical Intuition

Because neutrons carry zero electric charge, they ignore the Coulomb barrier and traverse atomic electron clouds effortlessly until encountering a nucleus of radius $\sim 10^{-12}\text{ cm}$. Yet the effective "target area" a nucleus presents to an incoming neutron—the **microscopic cross section** $\sigma(E)$, measured in **barns** ($1\text{ b} = 10^{-24}\text{ cm}^2$)—is *not* its geometric cross section $\pi R^2 \approx 2\text{ b}$! Thanks to quantum wave mechanics ($\lambda_{\text{dB}} = h/p$) and compound-nucleus resonance levels, $\sigma(E)$ spans over **eight orders of magnitude**: from $0.0002\text{ b}$ in $^{16}\text{O}$ absorption up to $2.65 \times 10^6\text{ b}$ for thermal absorption in $^{135}\text{Xe}$!

---

## 2. Microscopic vs. Macroscopic Cross Sections & Reaction Rates

For a monoenergetic collimated beam of intensity $I(x)$ traversing a target with atomic number density $N$ ($\text{atoms/cm}^3$):

$$\frac{dI}{dx} = -N\sigma_t\, I(x) \equiv -\Sigma_t\, I(x) \implies I(x) = I_0 e^{-\Sigma_t x}$$

- **Macroscopic cross section** $\Sigma_x = N \sigma_x$ ($\text{cm}^{-1}$): probability of reaction type $x \in \{s, \gamma, f, a, t\}$ per centimeter of neutron travel.
- **Number density** of an isotope with density $\rho$ ($\text{g/cm}^3$) and molar mass $M$: $N = \dfrac{\rho N_A}{M}$.
- **Mean free path** (average distance between collisions):
  $$\lambda_t = \frac{1}{\Sigma_t} = \int_0^\infty x\,\Sigma_t e^{-\Sigma_t x}\,dx$$
- **Volumetric reaction rate** in a scalar neutron flux $\phi(\mathbf{r}, E) = n(\mathbf{r}, E)\,v(E)$ ($\text{n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}$):
  $$R_x(\mathbf{r}) = \int_0^\infty \Sigma_x(\mathbf{r}, E)\,\phi(\mathbf{r}, E)\,dE$$

For a homogeneous mixture (e.g., $\text{UO}_2$ fuel or $\text{H}_2\text{O}$ with dissolved $\text{H}_3\text{BO}_3$), macroscopic cross sections add linearly: $\Sigma_x = \sum_i N_i \sigma_{x,i}$.

---

## 3. Energy Dependence: $1/v$ Law & Single-Level Breit–Wigner Resonance

Across reactor energies ($10^{-3}\text{ eV}$ to $10\text{ MeV}$), $\sigma_a(E)$ displays three distinct physical regimes:

1. **Thermal $1/v$ Region ($E \lesssim 1\text{ eV}$):** At low speeds, the neutron spends time $\Delta t \propto 1/v$ near the nucleus, so absorption scales inversely with velocity:
   $$\sigma_a(E) = \sigma_a(E_0)\sqrt{\frac{E_0}{E}}, \qquad E_0 = 0.0253\text{ eV} \;(v_0 = 2200\text{ m/s})$$
   *Remarkable consequence:* In a pure $1/v$ absorber, the reaction rate $R_a = N\sigma_a(v)\,n v = N\sigma_a(v_0)v_0\, n$ depends **only on neutron density $n$**, completely independent of the neutron energy spectrum!

2. **Resolved Resonance Region ($1\text{ eV} \lesssim E \lesssim 10\text{ keV}$):** When $E + S_n$ matches an excited energy level $E_0$ of the compound nucleus, sharp resonances appear, described by the **single-level Breit–Wigner formula**:
   $$\sigma_\gamma(E) = \sigma_0 \frac{\Gamma_\gamma}{\Gamma} \sqrt{\frac{E_0}{E}} \frac{1}{1 + y^2}, \qquad y = \frac{2(E - E_0)}{\Gamma}$$
   where $\Gamma = \Gamma_n + \Gamma_\gamma + \Gamma_f$ is the total resonance width (FWHM, linked to compound lifetime $\tau = \hbar/\Gamma$), and $\sigma_0 = 4\pi \bar{\lambda}_0^2 g_J \frac{\Gamma_n}{\Gamma}$ is the zero-temperature peak cross section ($\bar{\lambda} = \lambda_{\text{dB}} / 2\pi$).

3. **Fast Continuum Region ($E \gtrsim 100\text{ keV}$):** Resonances overlap smoothly and $\sigma_t \to 2\pi(R + \bar{\lambda})^2$ (shadow scattering limit).

---

## 4. Thermal Motion & Doppler Broadening (Origin of Prompt Negative Feedback!)

In operating $\text{UO}_2$ fuel ($T_f \approx 900\text{–}1500\text{ K}$), target $^{238}\text{U}$ nuclei are *not* stationary—they vibrate with a Maxwell–Boltzmann thermal velocity distribution. Convolving the Breit–Wigner shape over relative neutron–nucleus speed replaces the Lorentzian $(1+y^2)^{-1}$ by the **Voigt / Doppler-broadened line-shape function** $\psi(\xi, x)$:

$$\sigma_\gamma(E, T) = \sigma_0 \frac{\Gamma_\gamma}{\Gamma} \sqrt{\frac{E_0}{E}}\,\psi(\xi, x)$$

$$\psi(\xi, x) = \frac{\xi}{2\sqrt{\pi}} \int_{-\infty}^{\infty} \frac{\exp\!\left[-\frac{1}{4}\xi^2(x - y)^2\right]}{1 + y^2}\,dy, \qquad \xi = \frac{\Gamma}{\Delta_D}, \quad \Delta_D = \sqrt{\frac{4 E_0 k_B T}{A}}$$

where $\Delta_D$ is the **Doppler width**. Crucially:
- The **area** under the isolated cross-section curve $\int \sigma_\gamma(E, T)\,dE$ is strictly **invariant** with temperature $T$!
- Yet as $T$ rises, the resonance peak drops and the wings widen. Because self-shielding inside a fuel pin already depleted neutrons at the peak ($\phi(E) \propto [\Sigma_t(E)]^{-1}$), lowering the peak and widening the wings reduces self-shielding and **strictly increases effective resonance absorption** in $^{238}\text{U}$!
- This gives every LWR with $^{238}\text{U}$ an instantaneous, intrinsic **negative Doppler fuel temperature coefficient** ($\alpha_D < 0$), explored quantitatively in Chapter 11.

---

## 5. Canonical Thermal ($0.0253\text{ eV}$) Microscopic Cross Sections

| Nuclide | $\sigma_s$ (b) | $\sigma_\gamma$ (b) | $\sigma_f$ (b) | $\nu$ | $\eta = \nu \sigma_f / \sigma_a$ | Role |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| $^{1}\text{H}$ | $20.49$ | $0.3326$ | $0$ | — | — | Light-water moderator |
| $^{2}\text{H}$ | $3.39$ | $0.000519$ | $0$ | — | — | Heavy-water moderator (CANDU) |
| $^{10}\text{B}$ | $2.1$ | $3837\; (n,\alpha)$ | $0$ | — | — | Soluble boron & $\text{B}_4\text{C}$ control rods |
| $^{12}\text{C}$ | $4.74$ | $0.00353$ | $0$ | — | — | Graphite moderator (HTGR) |
| $^{135}\text{Xe}$ | $4.3\times 10^5$ | $2.65 \times 10^6$ | $0$ | — | — | Dominant fission product poison |
| $^{235}\text{U}$ | $15.0$ | $98.7$ | $585.1$ | $2.435$ | $2.083$ | Primary fissile isotope |
| $^{238}\text{U}$ | $9.36$ | $2.68$ | $0$ (thr.) | $2.82$ (fast) | — | Fertile isotope; resonance absorber |
| $^{239}\text{Pu}$ | $7.8$ | $270.3$ | $747.4$ | $2.883$ | $2.117$ | Bred fissile isotope |

---

## 6. Worked Problems

### Problem 3.1 · Macroscopic Cross Section & Mean Free Path of Pressurized $\text{H}_2\text{O}$
**Statement:** Calculate the thermal macroscopic absorption cross section $\Sigma_a$ and scattering mean free path $\lambda_s$ of pressurized water at $580\text{ K}$ and $15.5\text{ MPa}$ ($\rho = 0.712\text{ g/cm}^3$, $M_{\text{H}_2\text{O}} = 18.015\text{ g/mol}$), using $\sigma_{a,\text{H}} = 0.3326\text{ b}$, $\sigma_{s,\text{H}} = 20.49\text{ b}$ (free H; bound molecular H in $\text{H}_2\text{O}$ is $\approx 49\text{ b}$), $\sigma_{a,\text{O}} \approx 0.0002\text{ b}$, $\sigma_{s,\text{O}} = 3.76\text{ b}$.

**Solution:**
1. Molecular density of $\text{H}_2\text{O}$:
   $$N_{\text{H}_2\text{O}} = \frac{0.712 \times 6.0221 \times 10^{23}}{18.015} = 2.380 \times 10^{22}\text{ molecules/cm}^3$$
   Hence $N_{\text{H}} = 4.760 \times 10^{22}\text{ cm}^{-3}$ and $N_{\text{O}} = 2.380 \times 10^{22}\text{ cm}^{-3}$.
2. Thermal absorption cross section (at $293\text{ K}$ equivalent; scale by $\sqrt{293.6/580} \times \frac{\sqrt{\pi}}{2} = 0.630$ for Maxwellian average at $580\text{ K}$):
   $$\Sigma_a(E_0) = 4.760\times 10^{22}(0.3326\times 10^{-24}) + 2.380\times 10^{22}(2\times 10^{-28}) = \mathbf{0.01583\text{ cm}^{-1}}$$
   Notice how closely this matches our `water_reflector_2g()` solver constant ($\Sigma_{a2} \approx 0.0185\text{ cm}^{-1}$ including mild trace boron/structural absorption)!
3. Scattering mean free path (using free-H approximation):
   $$\Sigma_s = 4.760\times 10^{22}(20.49\times 10^{-24}) + 2.380\times 10^{22}(3.76\times 10^{-24}) = 0.975 + 0.0895 = 1.065\text{ cm}^{-1}$$
   $$\lambda_s = \frac{1}{\Sigma_s} = \mathbf{0.939\text{ cm}}$$

### Problem 3.2 · Doppler Width of the Iconic $6.67\text{ eV}$ $^{238}\text{U}$ Resonance
**Statement:** Calculate the Doppler width $\Delta_D$ of the first major $^{238}\text{U}$ capture resonance ($E_0 = 6.674\text{ eV}$, $\Gamma = 0.0245\text{ eV}$) at cold standby ($300\text{ K}$) versus full-power fuel centerline ($1500\text{ K}$).

**Solution:**
Using $k_B = 8.6173 \times 10^{-5}\text{ eV/K}$ and $A = 238$:
- At $T = 300\text{ K}$:
  $$\Delta_D(300\text{ K}) = \sqrt{\frac{4 \times 6.674 \times 8.6173\times 10^{-5} \times 300}{238}} = \sqrt{2.899 \times 10^{-3}} = \mathbf{0.0538\text{ eV}}$$
- At $T = 1500\text{ K}$:
  $$\Delta_D(1500\text{ K}) = 0.0538 \times \sqrt{5} = \mathbf{0.1204\text{ eV}}$$
Because $\Delta_D$ is already $2\text{–}5\times$ wider than the natural quantum width $\Gamma = 0.0245\text{ eV}$, thermal Doppler motion completely governs the shape of $^{238}\text{U}$ resonance capture in power reactors!
