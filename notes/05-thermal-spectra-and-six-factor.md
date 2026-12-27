# Chapter 05 · Maxwell–Boltzmann Thermal Spectra & Four-/Six-Factor Formula ($k_\infty$, $k_{\text{eff}}$)
# 第五章 · 麦克斯韦–玻尔兹曼热中子能谱与四因子/六因子公式

> **Tier:** II · Diffusion & Criticality | **Prerequisites:** Chapters 03–04  
> **Canonical Sources:** Lamarsh & Baratta Ch. 3 & 6; Duderstadt & Hamilton Ch. 3 & 9; Stacey Ch. 2–3  
> **Solver Reference:** [`solvers/buckling.py`](../solvers/buckling.py), [`solvers/diffusion_2g.py`](../solvers/diffusion_2g.py)

---

## 1. Physical Intuition

Once neutrons slow down below $\sim 1\text{ eV}$, their kinetic energy becomes comparable to the thermal vibration energy $k_B T$ of moderator molecules. Neutrons can now both *lose* and *gain* energy (upscattering), relaxing into a **Maxwell–Boltzmann thermal equilibrium distribution** shifted slightly upward ("spectrum hardening") by preferential $1/v$ absorption of the slowest neutrons. Tracking the entire life cycle of a neutron generation—from fission birth, through fast fission, resonance slowing down, thermal absorption, and finite-core leakage—yields nuclear engineering's single most iconic bookkeeping identity: the **Four-Factor and Six-Factor Formulas**.

---

## 2. Maxwell–Boltzmann Thermal Spectrum & Thermal Cross-Section Averaging

In an infinite non-absorbing moderator at absolute temperature $T$, the thermal neutron density $n(E)$ and scalar flux $\phi(E) = v(E)n(E)$ obey:

$$n(E) = n_{\text{th}} \frac{2\pi}{(\pi k_B T)^{3/2}} \sqrt{E}\, e^{-E / (k_B T)}, \qquad \phi_M(E) = \phi_{\text{th}}\,\frac{E}{(k_B T)^2}\, e^{-E / (k_B T)}$$

Characteristic energies & speeds at room temperature ($T_0 = 293.6\text{ K}$):
- **Most probable speed** $v_p = \sqrt{2 k_B T / m_n} = 2200\text{ m/s}$ ($E_p = k_B T_0 = 0.0253\text{ eV}$)
- **Mean thermal speed** $\bar{v} = \dfrac{2}{\sqrt{\pi}} v_p \approx 1.1284\, v_p = 2482\text{ m/s}$
- **Mean kinetic energy** $\bar{E} = \frac{3}{2} k_B T_0 = 0.0380\text{ eV}$

### Westcott $g$-Factor & $1/v$ Thermal Averaging
Because $\sigma_a(E) \propto E^{-1/2}$ for a $1/v$ absorber, the flux-weighted thermal-averaged cross section at moderator temperature $T$ is:

$$\bar{\sigma}_a(T) = \frac{\int_0^\infty \sigma_a(E)\,\phi_M(E)\,dE}{\int_0^\infty \phi_M(E)\,dE} = \frac{\sqrt{\pi}}{2}\, g_a(T)\, \sigma_a(E_0)\sqrt{\frac{T_0}{T}} = 0.88623\, g_a(T)\, \sigma_a(E_0)\sqrt{\frac{T_0}{T}}$$

where $g_a(T)$ is the **Westcott non-$1/v$ factor** ($g_a = 1.000$ for exact $1/v$ absorbers like $^{10}\text{B}$; at $293.6\text{ K}$, $g_f({}^{235}\text{U}) = 0.976$, while $^{239}\text{Pu}$ has a strong $0.296\text{ eV}$ resonance giving $g_f({}^{239}\text{Pu}) = 1.056$ at $293\text{ K}$ and $> 1.5$ at PWR temperature!).

---

## 3. The Four-Factor & Six-Factor Formulas

Tracking $N_0$ thermal neutrons absorbed in the core through one complete generation defines the **infinite multiplication factor** $k_\infty$:

$$k_\infty = \eta\, f\, p\, \epsilon$$

1. **Reproduction Factor $\eta$:** Average number of fission neutrons produced per thermal neutron absorbed *in fuel*:
   $$\eta = \frac{\nu\,\Sigma_{f,\text{F}}}{\Sigma_{a,\text{F}}} = \frac{\nu_{235} N_{235} \bar{\sigma}_{f,235}}{N_{235}\bar{\sigma}_{a,235} + N_{238}\bar{\sigma}_{a,238}}$$
   For pure $^{235}\text{U}$, $\eta \approx 2.08$; for natural uranium ($0.711\%$), $\eta \approx 1.33$; for $3.5\%$ enriched PWR fuel, $\eta \approx 1.86$.

2. **Thermal Utilization Factor $f$:** Fraction of all thermal neutrons absorbed in the core that are absorbed *in fuel* (rather than moderator, cladding, structural steel, or soluble boron):
   $$f = \frac{\int_{V_F} \Sigma_{aF}\phi\,dV}{\int_{V_F} \Sigma_{aF}\phi\,dV + \int_{V_M} \Sigma_{aM}\phi\,dV} = \frac{\Sigma_{aF} V_F \bar{\phi}_F}{\Sigma_{aF} V_F \bar{\phi}_F + \Sigma_{aM} V_M \bar{\phi}_M} = \left(1 + \frac{V_M \Sigma_{aM}}{V_F \Sigma_{aF}}\,\zeta\right)^{-1}$$
   where $\zeta = \bar{\phi}_M / \bar{\phi}_F \ge 1$ is the **thermal disadvantage factor** (flux dips inside strongly absorbing fuel pellets!).

3. **Resonance Escape Probability $p$:** Fraction of fast neutrons that survive slowing down through the $^{238}\text{U}$ resonance region without capture (typically $p \approx 0.85\text{–}0.89$ in a PWR).

4. **Fast Fission Factor $\epsilon$:** Ratio of total fission neutrons (thermal + fast fission in $^{238}\text{U}$ above $1.4\text{ MeV}$) to thermal fission neutrons alone (typically $\epsilon \approx 1.03\text{–}1.07$ in a PWR).

### Finite Core Leakage: Six-Factor Formula
In a finite reactor, neutrons can leak out while fast (non-leakage probability $P_{\text{FNL}}$) or while thermal (non-leakage probability $P_{\text{TNL}}$):

$$k_{\text{eff}} = k_\infty\, P_{\text{FNL}}\, P_{\text{TNL}} = \eta\, f\, p\, \epsilon\, P_{\text{FNL}}\, P_{\text{TNL}}$$

In Fermi-age / two-group diffusion theory:
$$P_{\text{FNL}} \approx \frac{1}{1 + \tau_T B_g^2} \quad (\text{or } e^{-\tau_T B_g^2}), \qquad P_{\text{TNL}} = \frac{1}{1 + L_T^2 B_g^2}$$
where $\tau_T = L_1^2 = D_1 / \Sigma_{R1}$ is the Fermi age ($\approx 27\text{ cm}^2$ in $\text{H}_2\text{O}$, $\approx 50\text{ cm}^2$ in hot PWR water) and $L_T^2 = D_2 / \Sigma_{a2}$ is the squared thermal diffusion length ($\approx 4\text{–}5\text{ cm}^2$ in a PWR core).

---

## 4. Optimal Moderation & Under-Moderated PWR Safety Design

As the moderator-to-fuel volume ratio $V_M / V_F$ increases:
- **$p$ increases** (more moderator slows neutrons faster past $^{238}\text{U}$ resonances).
- **$f$ decreases** (more water absorbs more thermal neutrons via $^{1}\text{H}(n,\gamma){}^{2}\text{H}$).

Thus $k_\infty(V_M/V_F)$ exhibits a clear peak (optimal moderation). **Every commercial PWR is deliberately designed on the UNDER-MODERATED side** ($V_M / V_F < (V_M/V_F)_{\text{opt}}$, typically $V_M/V_F \approx 1.7\text{–}2.0$): if coolant heats up or boils into steam voids, moderator density drops, moving *left* down the curve—lowering $p$ and automatically inserting **negative reactivity** ($\alpha_M < 0$, $\alpha_V < 0$)!

---

## 5. Typical PWR Six-Factor Budget (HPR1000 / 3.2 wt% $\text{UO}_2$, BOC Hot Zero Power)

| Factor | Symbol | Typical PWR Value | Primary Governing Physics |
| :--- | :---: | :---: | :--- |
| Fast fission factor | $\epsilon$ | $1.04$ | High-energy ($>1.4\text{ MeV}$) $^{238}\text{U}$ fission |
| Resonance escape probability | $p$ | $0.87$ | $^{238}\text{U}$ resonance capture & fuel lumping |
| Thermal utilization factor | $f$ | $0.84$ | Fuel vs. water/boron/Zircaloy absorption |
| Reproduction factor | $\eta$ | $1.84$ | $^{235}\text{U}$ enrichment & $^{239}\text{Pu}$ buildup |
| **Infinite multiplication factor** | **$k_\infty$** | **$1.398$ (unborated) / $1.18$ (borated)** | $\epsilon p f \eta$ |
| Fast / Thermal non-leakage | $P_{\text{FNL}} \cdot P_{\text{TNL}}$ | $0.965 \times 0.995 \approx 0.960$ | Core size ($B_g^2$) & reflector |

---

## 6. Worked Problems

### Problem 5.1 · Computing $\eta$ for $3.2\text{ wt\%}$ Enriched Uranium
**Statement:** Calculate the thermal reproduction factor $\eta$ for $3.2\text{ wt\%}$ enriched uranium ($\text{U}$) at $293.6\text{ K}$, given $\sigma_{f,235} = 585\text{ b}$, $\sigma_{a,235} = 684\text{ b}$, $\nu_{235} = 2.435$, $\sigma_{a,238} = 2.68\text{ b}$.

**Solution:**
1. Atom fraction $e_a$ from weight fraction $e_w = 0.032$:
   $$\frac{N_{235}}{N_{238}} = \frac{0.032 / 235.04}{0.968 / 238.05} = 0.03348$$
2. Reproduction factor:
   $$\eta = \frac{\nu_{235}\sigma_{f,235}}{\sigma_{a,235} + (N_{238}/N_{235})\sigma_{a,238}} = \frac{2.435 \times 585}{684 + 29.87 \times 2.68} = \frac{1424.5}{684 + 80.05} = \mathbf{1.864}$$

### Problem 5.2 · Thermal Average Cross Section at PWR Operating Temperature
**Statement:** A $1/v$ absorber ($^{10}\text{B}$) has $\sigma_a(0.0253\text{ eV}) = 3837\text{ b}$. Calculate its Maxwellian-averaged absorption cross section $\bar{\sigma}_a$ at PWR coolant temperature $T = 580\text{ K}$.

**Solution:**
$$\bar{\sigma}_a(580\text{ K}) = \frac{\sqrt{\pi}}{2} \cdot 3837 \cdot \sqrt{\frac{293.6}{580.0}} = 0.88623 \times 3837 \times 0.71148 = \mathbf{2419.4\text{ b}}$$
*(Notice how thermal spectrum hardening at operating temperature reduces boron's effective microscopic cross section by $37\%$ compared to the $2200\text{ m/s}$ room-temperature value!)*
