# Chapter 10 · Point Reactor Kinetics, Six-Group Delayed Neutrons & the Inhour Equation
# 第十章 · 点堆动力学、六组缓发中子与倒时数方程

> **Tier:** III · Kinetics, Feedback & Fuel Cycle | **Prerequisites:** Chapters 02, 09, Stiff ODEs  
> **Canonical Sources:** Lamarsh & Baratta Ch. 7; Duderstadt & Hamilton Ch. 6; Stacey Ch. 5; Keepin (1965)  
> **Solver Reference:** [`solvers/kinetics.py`](../solvers/kinetics.py) (`solve_point_kinetics`, `solve_inhour_roots`, `inhour_reactivity`)

---

## 1. Physical Intuition

If all fission neutrons were emitted instantaneously ("prompt neutrons", generation time $\Lambda \approx 5 \times 10^{-5}\text{ s}$ in a PWR), a tiny $+0.1\%$ reactivity insertion ($\rho = +100\text{ pcm}$) would multiply reactor power by $e^{20} \approx 4.8 \times 10^8$ in **one single second**—making mechanical control utterly impossible! What makes nuclear reactors peacefully controllable is a tiny $0.65\%$ miracle of nuclear physics: **delayed neutrons**, emitted seconds to nearly a minute after fission by $\beta^-$-decaying fission-product precursors (such as $^{87}\text{Br}$ with $T_{1/2} = 55.6\text{ s}$ and $^{137}\text{I}$ with $T_{1/2} = 24.5\text{ s}$). Those $0.65\%$ delayed neutrons stretch the effective neutron lifetime from $50\,\mu\text{s}$ to **$\approx 0.085\text{ s}$**—slowing reactor transients by over a factor of $1700$!

![Six-Group Point Reactor Kinetics & Inhour Dispersion Relation](../assets/figures/04-inhour-and-kinetics.svg)

---

## 2. Six-Group Point Reactor Kinetics Equations

Factoring the neutron flux into a fixed spatial shape $\psi(\mathbf{r})$ times a time-varying amplitude $n(t)$ and grouping delayed neutron precursors into $6$ canonical Keepin groups ($i = 1, \dots, 6$) yields the **Point Reactor Kinetics Equations (PRKE)**:

$$\frac{dn(t)}{dt} = \frac{\rho(t) - \beta_{\text{eff}}}{\Lambda}\, n(t) + \sum_{i=1}^{6} \lambda_i C_i(t) + S(t)$$

$$\frac{dC_i(t)}{dt} = \frac{\beta_i}{\Lambda}\, n(t) - \lambda_i C_i(t), \qquad i = 1, \dots, 6$$

Key definitions:
- **Reactivity:** $\rho \equiv \dfrac{k_{\text{eff}} - 1}{k_{\text{eff}}}$. Units:
  - **$1\text{ pcm}$** (percent mille) $= 10^{-5}\,\Delta k/k$
  - **$1\text{ dollar } (\$)$** $= \beta_{\text{eff}}$ ($\approx 650\text{ pcm}$ for fresh $^{235}\text{U}$ PWR; drops to $\approx 500\text{ pcm}$ at EOC as $^{239}\text{Pu}$ builds in because $\beta({}^{239}\text{Pu}) = 210\text{ pcm}$!)
- **Prompt neutron generation time:** $\Lambda = \dfrac{\ell}{k_{\text{eff}}} \approx 5\times 10^{-5}\text{ s}$ (thermal PWR) or $\sim 5\times 10^{-7}\text{ s}$ (fast SFR).
- **Critical equilibrium initial condition** ($\rho = 0, S = 0$): $C_i(0) = \dfrac{\beta_i}{\Lambda \lambda_i}\, n(0)$.

Because $\beta_{\text{eff}}/\Lambda \approx 130\text{ s}^{-1}$ while $\lambda_1 = 0.0124\text{ s}^{-1}$ (a stiffness ratio of $> 10^4$), explicit solvers like RK4 blow up unless $\Delta t \lesssim 10^{-3}\text{ s}$. Our solver (`solvers/kinetics.py`) integrates the exact Jacobian with **implicit Radau IIA**!

---

## 3. The Inhour Equation & Its Seven Real Roots

For a constant step reactivity $\rho$ (with $S = 0$), substituting exponential modes $n(t) = \sum_{k=0}^6 A_k e^{\omega_k t}$ and $C_i(t) = \sum_{k=0}^6 B_{ik} e^{\omega_k t}$ yields the **Inhour (Nordheim) Equation**:

$$\boxed{\rho(\omega) = \omega \Lambda + \sum_{i=1}^{6} \frac{\omega\,\beta_i}{\omega + \lambda_i}}$$

For any $\rho$, this 7th-degree rational equation has **seven distinct real roots** interlaced with the six precursor poles:
$$\omega_0 > -\lambda_1 > \omega_1 > -\lambda_2 > \omega_2 > \dots > -\lambda_6 > \omega_6$$

After transient modes decay, reactor power follows the **asymptotic reactor period** $T = 1/\omega_0$:
1. **Small reactivity ($|\rho| \ll \beta_{\text{eff}}$):** $|\omega_0| \ll \lambda_i$, so
   $$\rho \approx \omega_0\!\left(\Lambda + \sum_{i=1}^6 \frac{\beta_i}{\lambda_i}\right) = \omega_0\,\ell_{\text{eff}}, \qquad \ell_{\text{eff}} \approx \Lambda + \frac{\beta_{\text{eff}}}{\bar{\lambda}} \approx 0.085\text{ s}$$
2. **Prompt Jump Approximation ($\rho < \beta_{\text{eff}}$):** Immediately after a reactivity step, precursors cannot change instantaneously ($C_i(0^+) = C_i(0^-)$), so prompt flux jumps within $\sim 0.05\text{ s}$ by:
   $$\frac{n(0^+)}{n(0^-)} = \frac{\beta_{\text{eff}}}{\beta_{\text{eff}} - \rho} = \frac{1}{1 - \rho_\$}$$
3. **SCRAM Negative Period Floor ($\rho \ll -\beta_{\text{eff}}$):** No matter how deeply control rods slam into the core ($-\$5$ or $-\$20$), the dominant root is trapped strictly above $-\lambda_1 = -0.0124\text{ s}^{-1}$! Therefore, after the instantaneous prompt drop to $\frac{1}{1 + |\rho_\$|}$, neutron flux can decay no faster than **$T_{\min} = -1/\lambda_1 \approx -80.6\text{ s}$** (governed by $^{87}\text{Br}$ decay!).
4. **Prompt Criticality ($\rho \ge \beta_{\text{eff}}$, i.e., $\ge +\$1.00$):** The chain reaction becomes self-sustaining on prompt neutrons alone, with explosive inverse period $\omega_0 \approx (\rho - \beta_{\text{eff}})/\Lambda$—a strict safety boundary forbidden in normal reactor operation!

---

## 4. Keepin (1965) Six-Group Delayed Neutron Parameters ($^{235}\text{U}$ Thermal Fission)

| Group $i$ | Dominant Precursor(s) | Half-Life $T_{1/2,i}$ (s) | $\lambda_i$ ($\text{s}^{-1}$) | Relative Yield $a_i$ | $\beta_i$ ($\beta_{\text{eff}} = 0.00650$) |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1** | $^{87}\text{Br}$ | $55.72$ | $0.0124$ | $0.033$ | $0.000215$ |
| **2** | $^{137}\text{I}, {}^{88}\text{Br}$ | $22.72$ | $0.0305$ | $0.219$ | $0.001424$ |
| **3** | $^{89}\text{Br}, {}^{138}\text{I}$ | $6.22$ | $0.111$ | $0.196$ | $0.001274$ |
| **4** | $^{139}\text{I}, {}^{93}\text{Rb}$ | $2.30$ | $0.301$ | $0.395$ | $0.002568$ |
| **5** | $^{140}\text{I}, {}^{94}\text{Rb}$ | $0.61$ | $1.14$ | $0.115$ | $0.000748$ |
| **6** | $^{90}\text{Br}, {}^{95}\text{Rb}$ | $0.23$ | $3.01$ | $0.042$ | $0.000271$ |

---

## 5. Worked Problems

### Problem 10.1 · Prompt Jump & Asymptotic Period for $+\$0.50$ Step Insertion
**Statement:** A critical $^{235}\text{U}$ PWR ($\beta_{\text{eff}} = 0.00650$, $\Lambda = 50\,\mu\text{s}$) experiences a sudden step insertion of $+\$0.50$ ($+325\text{ pcm}$). Calculate the prompt jump ratio, the exact asymptotic period from the 6-group Inhour equation, and compare against the 1-group approximation ($\bar{\lambda} = 0.0767\text{ s}^{-1}$).

**Solution:**
1. Prompt jump ratio:
   $$\frac{n(0^+)}{n(0^-)} = \frac{1}{1 - 0.50} = \mathbf{2.000}$$
   Power doubles within $\sim 0.05\text{ s}$!
2. One-group approximation:
   $$\omega_0 \approx \frac{\bar{\lambda}\,\rho}{\beta_{\text{eff}} - \rho} = \frac{0.0767 \times 0.50}{0.50} = 0.0767\text{ s}^{-1} \implies T_{\text{1g}} \approx 13.0\text{ s}$$
3. Exact 6-group Inhour root (computed by `solvers.solve_inhour_roots(0.5 * beta)`):
   $$\omega_0 = \mathbf{0.17351\text{ s}^{-1}} \implies T = \mathbf{5.76\text{ s}}$$
   *Critical lesson:* At $+\$0.50$, the 1-group model underpredicts the growth rate by more than $2\times$ because faster precursor groups (Groups 3–5) dominate intermediate reactivity insertions!

### Problem 10.2 · SCRAM Transient ($-\$5.00$ Insertion)
**Statement:** During a reactor SCRAM, control rods insert $-\$5.00$ ($-3250\text{ pcm}$) into a full-power PWR. Estimate the relative neutron flux $0.5\text{ s}$ after SCRAM and $120\text{ s}$ after SCRAM.

**Solution:**
1. Prompt drop immediately after rod insertion:
   $$\frac{n(0^+)}{n_0} = \frac{1}{1 - (-5.0)} = \frac{1}{6} = \mathbf{0.1667} \;(16.7\%\text{ of initial flux})$$
2. Exact 6-group dominant root for $-\$5.00$: $\omega_0 = -0.01232\text{ s}^{-1}$ ($T = -81.20\text{ s}$).
   After $120\text{ s}$, short-lived precursors have decayed away and the slowest Group 1 tail dominates, yielding $n(120\text{ s})/n_0 \approx \mathbf{0.01\text{–}0.02}$ (neutronic power drops below $2\%$, while radioactive **decay heat** remains $\sim 3\text{–}4\%$ of full thermal power and governs post-SCRAM cooling!).
