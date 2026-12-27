# Chapter 01 · Nuclear Binding Energy, Bethe–Weizsäcker SEMF & Reaction Q-Values
# 第一章 · 核结合能、液滴半经验质量公式与核反应 Q 值

> **Tier:** I · Microscopic Foundations | **Prerequisites:** Modern Physics, Calculus  
> **Canonical Sources:** Lamarsh & Baratta Ch. 2; Duderstadt & Hamilton Ch. 1–2; Stacey Ch. 1  
> **Solver Reference:** [`solvers/nuclear_data.py`](../solvers/nuclear_data.py) (`semf_binding_energy`, `most_stable_z`)

---

## 1. Physical Intuition

Why does splitting a single $^{235}\text{U}$ nucleus release roughly $200\text{ MeV}$—nearly **50 million times** more energy per reaction than oxidizing a carbon atom ($\sim 4\text{ eV}$)? The answer lies in the tug-of-war inside the atomic nucleus between the **short-range attractive strong nuclear force** (which binds adjacent nucleons within $\sim 1\text{–}3\text{ fm}$) and the **long-range repulsive Coulomb force** (which pushes all $Z$ protons apart across the entire nuclear radius $R \approx r_0 A^{1/3}$, with $r_0 \approx 1.25\text{ fm}$).

Because the strong force saturates (each nucleon only interacts with its nearest neighbors), the attractive energy grows linearly with mass number $A$, whereas Coulomb repulsion grows as $Z(Z-1)/A^{1/3} \propto A^{5/3}$. Consequently, the **binding energy per nucleon** $B/A$ rises steeply for light nuclei (driving exothermic **nuclear fusion**), peaks around iron-nickel ($^{56}\text{Fe}, {}^{62}\text{Ni}$ at $\approx 8.79\text{ MeV/nucleon}$), and gently declines toward heavy actinides ($^{235}\text{U}$ at $7.59\text{ MeV/nucleon}$), making heavy-nucleus **fission** strongly exothermic.

![Nuclear Binding Energy per Nucleon](../assets/figures/01-semf-binding-energy.svg)

---

## 2. Mass Defect, Binding Energy & Separation Energy

For a neutral atom ${}^A_Z X$ with atomic mass $M({}^A_Z X)$ (in atomic mass units $\text{u}$, where $1\text{ u} \cdot c^2 = 931.4941\text{ MeV}$), the **mass defect** $\Delta m$ and total **binding energy** $B(A, Z)$ are defined using neutral hydrogen atoms ($m({}^1\text{H}) = 1.007825\text{ u}$) and free neutrons ($m_n = 1.008665\text{ u}$) so that atomic electron masses cancel identically:

$$\Delta m = Z\,m({}^1\text{H}) + (A - Z)\,m_n - M({}^A_Z X)$$

$$B(A, Z) = \Delta m \cdot c^2 = \left[ Z\,m({}^1\text{H}) + N\,m_n - M({}^A_Z X) \right] c^2$$

The **neutron separation energy** $S_n$—crucial for understanding why $^{235}\text{U}$ is *fissile* with thermal neutrons while $^{238}\text{U}$ is only *fissionable* above $\sim 1\text{ MeV}$—is the energy gained when a nucleus $(A-1, Z)$ absorbs a zero-kinetic-energy neutron to form the compound nucleus $(A, Z)^*$:

$$S_n(A, Z) = B(A, Z) - B(A - 1, Z) = \left[ M({}^{A-1}_Z X) + m_n - M({}^A_Z X) \right] c^2$$

Because $^{235}\text{U}$ (even $Z=92$, odd $N=143$) forms an **even-even** compound nucleus $^{236}\text{U}^*$ upon neutron capture, the pairing term adds extra binding energy ($S_n({}^{236}\text{U}) \approx 6.55\text{ MeV} > E_f \approx 5.7\text{ MeV}$, the fission barrier). Conversely, $^{238}\text{U} + n \to {}^{239}\text{U}^*$ forms an even-odd nucleus with $S_n({}^{239}\text{U}) \approx 4.81\text{ MeV} < E_f \approx 6.2\text{ MeV}$, requiring a fast neutron of at least $\sim 1.4\text{ MeV}$ to overcome the fission barrier!

---

## 3. Bethe–Weizsäcker Semi-Empirical Mass Formula (SEMF)

Modeling the nucleus as an incompressible charged Fermi liquid drop yields the five-term Bethe–Weizsäcker formula:

$$B(A, Z) = \underbrace{a_v A}_{\text{Volume}} - \underbrace{a_s A^{2/3}}_{\text{Surface}} - \underbrace{a_c \frac{Z(Z-1)}{A^{1/3}}}_{\text{Coulomb}} - \underbrace{a_a \frac{(A - 2Z)^2}{A}}_{\text{Asymmetry}} + \underbrace{\delta(A, Z)}_{\text{Pairing}}$$

where the pairing term captures nucleon spin-coupling stability:

$$\delta(A, Z) = \begin{cases} +a_p A^{-1/2}, & Z \text{ even, } N \text{ even (even-even)} \\ 0, & A \text{ odd (even-odd / odd-even)} \\ -a_p A^{-1/2}, & Z \text{ odd, } N \text{ odd (odd-odd)} \end{cases}$$

### Valley of $\beta$-Stability
For a fixed isobaric mass number $A$, the atomic mass $M(A, Z) = Z m({}^1\text{H}) + (A - Z) m_n - B(A, Z)/c^2$ forms a parabola in $Z$. Setting $\partial M / \partial Z = 0$ locates the most stable proton number $Z^*(A)$:

$$Z^*(A) = \frac{A}{2} \cdot \frac{1 + \dfrac{(m_n - m_{\text{H}})c^2 + a_c A^{-1/3}}{4 a_a}}{1 + \dfrac{a_c}{4 a_a} A^{2/3}} \approx \frac{A}{2 + 0.0150\, A^{2/3}}$$

For light nuclei ($A < 40$), $Z^* \approx A/2$ ($N \approx Z$). For heavy nuclei ($A = 235$), Coulomb repulsion bends the valley toward neutron excess ($Z^* \approx 92$, $N/Z \approx 1.55$). Consequently, fission fragments born from heavy actinides inherit too many neutrons and undergo sequential $\beta^-$ decays—emitting **delayed neutrons** and **decay heat**!

---

## 4. Nuclear Reaction Kinematics & $Q$-Value

For a binary nuclear reaction $a + X \to Y + b$, conservation of total relativistic energy defines the **reaction $Q$-value**:

$$Q = \left[ (M_a + M_X) - (M_Y + M_b) \right] c^2 = (T_Y + T_b) - (T_a + T_X) = \left( B_Y + B_b \right) - \left( B_a + B_X \right)$$

- **$Q > 0$ (Exothermic / Exoergic):** Net mass converts into kinetic energy (e.g., thermal fission of $^{235}\text{U}$, D–T fusion).
- **$Q < 0$ (Endothermic / Endoergic):** Reaction requires a minimum laboratory kinetic energy **threshold** $T_{\text{th}}$ to conserve both energy and center-of-mass momentum:

$$T_{\text{th}} = (-Q)\,\frac{M_a + M_X}{M_X} \approx (-Q)\left(1 + \frac{m_a}{M_X}\right)$$

---

## 5. Canonical Constants & Reference Data

| Parameter / Nuclide | Symbol | Canonical Value | Physical Role |
| :--- | :---: | :---: | :--- |
| Atomic mass unit energy | $1\text{ u}\cdot c^2$ | $931.4941\text{ MeV}$ | Mass–energy conversion |
| Neutral $^{1}\text{H}$ mass | $m({}^1\text{H})$ | $1.007825\text{ u}$ | Binding energy reference |
| Free neutron mass | $m_n$ | $1.008665\text{ u}$ | Binding energy reference |
| SEMF Volume / Surface | $a_v,\; a_s$ | $15.75,\; 17.80\text{ MeV}$ | Strong force saturation & surface deficit |
| SEMF Coulomb / Asymmetry / Pairing | $a_c,\; a_a,\; a_p$ | $0.711,\; 23.70,\; 11.18\text{ MeV}$ | Electrostatics, Pauli exclusion, spin pairing |
| $^{56}\text{Fe}$ binding energy / nucleon | $B/A$ | $8.7904\text{ MeV}$ | Peak nuclear stability |
| $^{235}\text{U}$ recoverable fission energy | $E_{\text{rec}}$ | $\approx 200.0\text{ MeV}$ | $3.12 \times 10^{10}\text{ fissions/J}$ ($1\text{ W} \approx 3.12 \times 10^{10}\text{ fiss/s}$) |

---

## 6. Worked Problems

### Problem 1.1 · Fission Energy Budget from Binding Energy Curve
**Statement:** Estimate the total energy released per fission of $^{235}\text{U}$ ($B/A \approx 7.59\text{ MeV}$) into two medium-mass fission fragments near $A \approx 117$ ($B/A \approx 8.48\text{ MeV}$), and compute the daily mass of $^{235}\text{U}$ fissioned in an HPR1000 unit operating at $3150\text{ MW}_{\text{th}}$ assuming $200\text{ MeV}$ recoverable energy per fission.

**Solution:**
1. Change in total binding energy:
   $$Q \approx 236 \times (8.48 - 7.59)\text{ MeV} \approx 210\text{ MeV}$$
   Subtracting $\sim 10\text{ MeV}$ carried away by escaping antineutrinos ($\bar{\nu}_e$) leaves $E_{\text{rec}} \approx 200\text{ MeV} = 3.204 \times 10^{-11}\text{ J}$ per fission.
2. Fission rate at $P = 3.15 \times 10^9\text{ W}$:
   $$\dot{F} = \frac{P}{E_{\text{rec}}} = \frac{3.15 \times 10^9\text{ J/s}}{3.204 \times 10^{-11}\text{ J/fiss}} = 9.83 \times 10^{19}\text{ fissions/s}$$
3. Daily $^{235}\text{U}$ mass fissioned ($86{,}400\text{ s/day}$):
   $$m_{235} = \frac{\dot{F} \cdot 86400}{N_A} \cdot 235.04\text{ g/mol} = \frac{9.83 \times 10^{19} \times 86400}{6.022 \times 10^{23}} \times 235.04 \approx \mathbf{3.32\text{ kg/day}}$$
   *(Including radiative capture $\alpha = \sigma_\gamma / \sigma_f \approx 0.169$, total $^{235}\text{U}$ consumption is $\sim 3.88\text{ kg/day}$, matching the rule of thumb $\approx 1.05\text{ g/MWd}$ fissioned!)*

### Problem 1.2 · SEMF Evaluation & Verification
**Statement:** Compute $B/A$ for $^{56}_{26}\text{Fe}$ using the SEMF coefficients above and compare against AME2020 ($8.790\text{ MeV}$).

**Solution:**
With $A = 56$, $Z = 26$, $N = 30$ (even-even):
- Volume: $15.75 \times 56 = 882.00\text{ MeV}$
- Surface: $-17.80 \times 56^{2/3} = -17.80 \times 14.637 = -260.54\text{ MeV}$
- Coulomb: $-0.711 \times \frac{26 \times 25}{56^{1/3}} = -0.711 \times \frac{650}{3.8259} = -120.80\text{ MeV}$
- Asymmetry: $-23.70 \times \frac{(56 - 52)^2}{56} = -23.70 \times \frac{16}{56} = -6.77\text{ MeV}$
- Pairing: $+11.18 / \sqrt{56} = +1.49\text{ MeV}$

Summing gives $B = 495.38\text{ MeV}$, hence $B/A = 495.38 / 56 = \mathbf{8.846\text{ MeV/nucleon}}$ (within $0.63\%$ of experiment, verified directly by `solvers.semf_binding_energy_per_nucleon(56, 26)`).

### Problem 1.3 · Threshold Energy for $^{16}\text{O}(n, p){}^{16}\text{N}$ Activation in PWR Coolant
**Statement:** In a PWR primary loop, fast neutrons activate coolant oxygen via $^{16}\text{O}(n, p){}^{16}\text{N}$ ($Q = -9.64\text{ MeV}$), producing hard $6.13\text{ MeV}$ gamma rays ($T_{1/2} = 7.13\text{ s}$). Calculate the threshold neutron kinetic energy in the lab frame.

**Solution:**
$$T_{\text{th}} = (-Q)\left(1 + \frac{m_n}{M_{^{16}\text{O}}}\right) = 9.64 \times \left(1 + \frac{1.00866}{15.9949}\right) = 9.64 \times 1.0631 = \mathbf{10.25\text{ MeV}}$$
Only the far high-energy tail of the Watt fission spectrum ($E > 10.25\text{ MeV}$) triggers this activation—yet it dominates primary coolant pipe dose rates during full-power operation!
