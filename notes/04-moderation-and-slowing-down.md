# Chapter 04 · Neutron Moderation, Lethargy, Elastic Slowing Down & Resonance Escape
# 第四章 · 中子慢化、对数能降、弹性散射减速与逃脱共振俘获几率

> **Tier:** I · Microscopic Foundations | **Prerequisites:** Chapter 03  
> **Canonical Sources:** Lamarsh & Baratta Ch. 3 & 7; Duderstadt & Hamilton Ch. 8; Stacey Ch. 2  
> **Solver Reference:** [`solvers/diffusion_2g.py`](../solvers/diffusion_2g.py) (Downscatter $\Sigma_{1\to 2}$ modeling)

---

## 1. Physical Intuition

Prompt fission neutrons are born **fast** at an average kinetic energy of $\bar{E} \approx 2.0\text{ MeV}$ (most probable energy $\approx 0.73\text{ MeV}$), where $^{235}\text{U}$ has $\sigma_f \approx 1.3\text{ b}$. At thermal energy ($0.0253\text{ eV}$), $\sigma_f({}^{235}\text{U})$ jumps to **$585\text{ b}$**—a $450\times$ boost! To sustain a chain reaction in low-enriched uranium ($3\text{–}5\%\ {}^{235}\text{U}$), a **moderator** must slow neutrons down across **eight decades of energy** as quickly as possible via elastic billiard-ball collisions while losing as few neutrons as possible to parasitic capture in $^{238}\text{U}$ resonances ($6\text{ eV}$ to $10\text{ keV}$) or the moderator itself.

---

## 2. Elastic Scattering Kinematics & Lethargy

Consider a neutron of mass $1$ and kinetic energy $E$ scattering elastically off a stationary target nucleus of mass number $A$ at center-of-mass scattering angle $\theta_c$. Conservation of kinetic energy and momentum yields:

$$\frac{E'}{E} = \frac{1 + \alpha}{2} + \frac{1 - \alpha}{2}\cos\theta_c, \qquad \alpha \equiv \left(\frac{A - 1}{A + 1}\right)^2$$

Thus a single collision drops the neutron energy into the range $\alpha E \le E' \le E$:
- For **Hydrogen ($A = 1$)**: $\alpha = 0$ — a head-on collision ($\theta_c = \pi$) stops the neutron completely in **one bounce**!
- For **Carbon ($A = 12$)**: $\alpha = (11/13)^2 = 0.7160$ — max energy loss per bounce is $28.4\%$.
- For **$^{238}\text{U}$ ($A = 238$)**: $\alpha = 0.9833$ — max energy loss is only $1.67\%$!

### Lethargy $u$ & Average Logarithmic Energy Decrement $\xi$
Define **lethargy** relative to a high reference energy $E_0$ (typically $10\text{ MeV}$):

$$u \equiv \ln\!\left(\frac{E_0}{E}\right) \implies du = -\frac{dE}{E}$$

For isotropic scattering in the center-of-mass frame ($s$-wave scattering, valid below $\sim 100\text{ keV}$ for heavy nuclei and up to $\sim 10\text{ MeV}$ for hydrogen), the post-collision energy distribution is uniform on $[\alpha E, E]$:

$$P(E \to E')\,dE' = \frac{dE'}{(1 - \alpha)E}$$

The **average lethargy gain per collision** $\xi = \overline{\ln(E/E')}$ is remarkably **independent of initial energy $E$**:

$$\xi = 1 + \frac{\alpha}{1 - \alpha}\ln\alpha \approx \frac{2}{A + \frac{2}{3}} \quad (\text{exact for } A=1:\; \xi = 1.0)$$

The average number of collisions to thermalize a neutron from $2\text{ MeV}$ to $0.0253\text{ eV}$ ($\Delta u = \ln(2\times 10^6 / 0.0253) = 18.185$) is simply $\bar{n}_c = \Delta u / \xi$.

---

## 3. Slowing-Down Flux ($1/E$ Spectrum) & Moderating Ratio

In an infinite, non-absorbing medium with uniform fast source $S_0$, neutron conservation across energy $E$ defines the **slowing-down density** $q(E) = \xi \Sigma_s(E) E \phi(E) = S_0$. Hence the **asymptotic slowing-down flux** follows the universal **$1/E$ epithermal spectrum**:

$$\phi(E) = \frac{S_0}{\xi \Sigma_s(E)\, E} \quad \Longleftrightarrow \quad \phi(u) = \frac{S_0}{\xi \Sigma_s(u)} = \text{const}$$

Two figures of merit evaluate candidate moderators:
1. **Slowing-Down Power (SDP):** $\xi \Sigma_s$ ($\text{cm}^{-1}$) — how rapidly the moderator slows neutrons per cm of travel.
2. **Moderating Ratio (MR):** $\text{MR} = \dfrac{\xi \Sigma_s}{\Sigma_a}$ — how well it slows neutrons relative to parasitic absorption.

---

## 4. Resonance Escape Probability $p$ & Heterogeneous Lattice Magic

In an absorbing medium containing $^{238}\text{U}$ resonances, the slowing-down density attenuates as neutrons traverse resonance peaks. In the Narrow Resonance (NR) approximation:

$$p = \exp\!\left( -\frac{N_F}{\bar{\xi}\Sigma_s} I_{\text{eff}} \right), \qquad I_{\text{eff}} = \int_{\text{res}} \sigma_{a,\text{eff}}(E)\,\frac{dE}{E}$$

where $I_{\text{eff}}$ is the **effective resonance integral** (in barns). For an isolated $^{238}\text{U}$ atom at infinite dilution, $I_\infty \approx 275\text{ b}$—so large that a **homogeneous** mixture of natural uranium and light water has $p$ so low that $k_\infty < 1$ (cannot achieve criticality!).

**Fermi & Szilard's breakthrough (Lumping / Heterogeneity):** By concentrating $\text{UO}_2$ into cylindrical fuel pellets surrounded by moderator:
1. **Spatial self-shielding:** Resonance neutrons entering the fuel pin surface are absorbed in the outer rim, shielding the pellet interior.
2. **Energy self-shielding:** Neutrons slow down *outside* the fuel in pure $\text{H}_2\text{O}$ and jump right over the sharp $^{238}\text{U}$ resonance energies!

Empirically, the effective resonance integral scales with the fuel surface-to-mass ratio $S/M$ ($\text{cm}^2/\text{g}$):

$$I_{\text{eff}}({}^{238}\text{U in }\text{UO}_2) \approx 4.45 + 26.6\sqrt{\frac{S}{M}}\quad \text{(barns, } 300\text{ K)}$$

For a typical PWR $\text{UO}_2$ pellet ($r \approx 0.41\text{ cm}$, $\rho \approx 10.4\text{ g/cm}^3$), $I_{\text{eff}}$ drops from $275\text{ b}$ to **$\sim 20\text{ b}$**, lifting $p$ to $\approx 0.87$!

---

## 5. Canonical Moderator Comparison Table

| Moderator | $A$ | $\alpha$ | $\xi$ | Collisions ($2\text{ MeV}\to 0.025\text{ eV}$) | SDP $\xi\Sigma_s$ ($\text{cm}^{-1}$) | Moderating Ratio $\xi\Sigma_s/\Sigma_a$ | Reactor Type |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| Light Water ($\text{H}_2\text{O}$) | $1, 16$ | $0$ | $0.920$ | $\sim 20$ | $1.35$ | $71$ | PWR (HPR1000), BWR |
| Heavy Water ($\text{D}_2\text{O}$) | $2, 16$ | $0.111$ | $0.509$ | $\sim 36$ | $0.176$ | $5670$ | CANDU (natural U!) |
| Beryllium ($\text{Be}$) | $9$ | $0.640$ | $0.209$ | $\sim 87$ | $0.158$ | $143$ | Research reactors / reflectors |
| Graphite ($\text{C}$) | $12$ | $0.716$ | $0.158$ | $\sim 115$ | $0.060$ | $192$ | HTGR (HTR-PM), AGR |
| Sodium ($^{23}\text{Na}$) | $23$ | $0.840$ | $0.0845$ | $\sim 215$ | $0.0067$ | — | Fast reactor coolant (minimal moderation!) |

---

## 6. Worked Problems

### Problem 4.1 · Collision Count in Graphite vs. Light Water
**Statement:** Calculate $\alpha$, $\xi$, and the average number of elastic collisions required to slow a $2.0\text{ MeV}$ fission neutron down to $0.0253\text{ eV}$ in pure $^{12}\text{C}$ graphite versus pure $^{1}\text{H}$.

**Solution:**
1. Lethargy span: $\Delta u = \ln(2.0\times 10^6 / 0.0253) = 18.185$.
2. For $^{1}\text{H}$ ($A = 1$): $\alpha = 0$, $\xi = 1.000 \implies \bar{n}_c = \mathbf{18.2\text{ collisions}}$.
3. For $^{12}\text{C}$ ($A = 12$):
   $$\alpha = \left(\frac{11}{13}\right)^2 = 0.71598, \qquad \xi = 1 + \frac{0.71598}{0.28402}\ln(0.71598) = 1 - 0.8422 = \mathbf{0.1578}$$
   $$\bar{n}_c = \frac{18.185}{0.1578} = \mathbf{115.2\text{ collisions}}$$
   *(This explains why graphite-moderated HTGR cores must be physically much larger than compact light-water PWR cores!)*

### Problem 4.2 · Effective Resonance Integral & Resonance Escape in a PWR Fuel Pin
**Statement:** A PWR $\text{UO}_2$ fuel pellet has radius $r = 0.410\text{ cm}$ and density $\rho = 10.4\text{ g/cm}^3$. Compute $S/M$ (neglecting pellet ends) and $I_{\text{eff}}({}^{238}\text{U})$ using the empirical Hellstrand correlation.

**Solution:**
1. Surface-to-mass ratio for a long cylinder of radius $r$:
   $$\frac{S}{M} = \frac{2\pi r L}{\rho\,\pi r^2 L} = \frac{2}{\rho r} = \frac{2}{10.4 \times 0.410} = \mathbf{0.4690\text{ cm}^2/\text{g}}$$
2. Effective resonance integral:
   $$I_{\text{eff}} = 4.45 + 26.6\sqrt{0.4690} = 4.45 + 18.22 = \mathbf{22.67\text{ barns}}$$
   This $12\times$ reduction from the infinite-dilution value ($275\text{ b}$) is what enables light-water reactors to achieve criticality with just $\sim 3\text{–}5\%$ enriched $\text{UO}_2$.
