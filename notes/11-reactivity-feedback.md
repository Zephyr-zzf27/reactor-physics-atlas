# Chapter 11 · Reactivity Feedback: Fuel Doppler & Moderator Temperature/Void Coefficients
# 第十一章 · 反应性反馈：燃料多普勒效应与慢化剂温度/空泡系数

> **Tier:** III · Kinetics, Feedback & Fuel Cycle | **Prerequisites:** Chapters 03, 05, 10  
> **Canonical Sources:** Lamarsh & Baratta Ch. 7; Duderstadt & Hamilton Ch. 14; Stacey Ch. 5–6  
> **Solver Reference:** [`solvers/kinetics.py`](../solvers/kinetics.py) (Time-dependent $\rho(t)$ feedback hooks)

---

## 1. Physical Intuition

No engineered control rod system could react fast enough to arrest a sudden rod-ejection accident on its own—safe nuclear reactors rely first and foremost on **laws of physics that push back automatically**. Whenever core power rises, fuel temperature spikes within milliseconds and coolant temperature/voids follow within seconds. In a properly designed light-water reactor, *both* physical effects inject strong **negative reactivity** ($\alpha_F < 0$ and $\alpha_M < 0$), creating an intrinsic self-regulating thermostat: if the turbine draws more steam, the primary coolant cools slightly, positive reactivity enters automatically, and reactor power rises effortlessly to match load!

---

## 2. Temperature, Void & Power Reactivity Coefficients

The **temperature reactivity coefficient** with respect to state variable $x$ ($T_F$ fuel, $T_M$ moderator, $\alpha_v$ steam void fraction, $P$ power) is defined as:

$$\alpha_x \equiv \frac{\partial \rho}{\partial x} = \frac{1}{k^2}\frac{\partial k}{\partial x} \approx \frac{1}{k}\frac{\partial k}{\partial x} \quad (\text{typically in pcm/K or pcm/\% void})$$

From the Six-Factor Formula $k_{\text{eff}} = \epsilon p f \eta P_{\text{FNL}} P_{\text{TNL}}$, taking the logarithmic derivative decomposes any coefficient cleanly into its six physical channels:

$$\alpha_T = \frac{1}{\epsilon}\frac{\partial\epsilon}{\partial T} + \frac{1}{p}\frac{\partial p}{\partial T} + \frac{1}{f}\frac{\partial f}{\partial T} + \frac{1}{\eta}\frac{\partial\eta}{\partial T} + \frac{1}{P_{\text{NL}}}\frac{\partial P_{\text{NL}}}{\partial T}$$

---

## 3. Prompt Fuel Temperature Coefficient (Doppler Coefficient $\alpha_F$)

Because fission energy is deposited directly inside the $\text{UO}_2$ fuel pellets, $T_F$ responds **instantaneously** (prompt feedback, $\tau \sim 10^{-3}\text{ s}$). Heating $^{238}\text{U}$ broadens its capture resonances (Chapter 03), increasing the effective resonance integral empirically as:

$$I_{\text{eff}}(T_F) = I_{\text{eff}}(T_0)\left[1 + \beta_D\left(\sqrt{T_F} - \sqrt{T_0}\right)\right]$$

Since $p = \exp\!\left(-\frac{N_F I_{\text{eff}}}{\bar{\xi}\Sigma_s}\right)$, differentiating $\ln p$ with respect to $T_F$ gives the celebrated $T_F^{-1/2}$ **Doppler coefficient law**:

$$\boxed{\alpha_F = \frac{1}{p}\frac{\partial p}{\partial T_F} = -\frac{\beta_D \ln(1/p)}{2\sqrt{T_F}} \propto -\frac{1}{\sqrt{T_F}} < 0}$$

- Typical PWR value: **$\alpha_F \approx -2.0\text{ to }-3.5\text{ pcm/K}$** (strongest at low temperature, always strictly negative in $^{238}\text{U}$-bearing cores!).
- **Nordheim–Fuchs Prompt Excursion Self-Termination:** Even in a hypothetical super-prompt-critical insertion $\rho_0 > \beta_{\text{eff}}$ with zero heat removal, adiabatic fuel heating $dT_F/dt = P(t)/C_F$ drives $\rho(t) = \rho_0 - |\alpha_F|(T_F - T_0)$ down through prompt criticality and quenches the pulse symmetrically at total energy release:
  $$E_{\text{pulse}} = \frac{2 C_F (\rho_0 - \beta_{\text{eff}})}{|\alpha_F|}$$

---

## 4. Moderator Temperature Coefficient ($\alpha_M$) & Boron Limit

When pressurized water heats up at constant pressure ($15.5\text{ MPa}$), thermal expansion drops water density $\rho_{\text{H}_2\text{O}}(T_M)$ sharply ($\frac{1}{\rho}\frac{\partial\rho}{\partial T} \approx -0.0025\text{ K}^{-1}$ at $580\text{ K}$). Three competing effects occur:
1. **Resonance escape $p$ drops (NEGATIVE):** Fewer hydrogen atoms per $\text{cm}^3$ slows moderation in an under-moderated lattice $\implies$ stronger $^{238}\text{U}$ capture.
2. **Leakage increases ($P_{\text{NL}}$ drops, NEGATIVE):** Lower water density lengthens $L_1$ and $L_2$, increasing neutron leakage.
3. **Thermal utilization $f$ rises (POSITIVE if high soluble boron!):** Expanding water expels **dissolved boric acid ($^{10}\text{B}$)** right out of the core along with water!

**Critical Operational Safety Limit:** At Beginning of Cycle (BOC), if soluble boron concentration exceeds $\sim 1400\text{–}1800\text{ ppm}$, the positive boron-expulsion channel can overwhelm the negative under-moderation channel, threatening to make $\alpha_M > 0$! That is *precisely* why modern PWRs (like HPR1000 / AP1000) load solid **burnable absorbers** ($\text{Gd}_2\text{O}_3$ or $\text{ZrB}_2$ IFBA) into fresh fuel assemblies—to cap BOC soluble boron below $\sim 1200\text{ ppm}$ and guarantee **$\alpha_M \le 0$ at full power** across the entire 18-month cycle!

---

## 5. Power Coefficient, Power Defect & Reactor Safety Comparison

Combining fuel and moderator feedback gives the total **power coefficient** $\alpha_P = \dfrac{\partial\rho}{\partial P}$ and **power defect** (reactivity lost going from Hot Zero Power to $100\%$ Full Power):

$$\Delta\rho_{\text{power defect}} = \int_{0}^{P_{\text{full}}} \alpha_P\,dP \approx \alpha_F\,\Delta\bar{T}_F + \alpha_M\,\Delta\bar{T}_M$$

| Reactor Concept | Fuel Doppler $\alpha_F$ (pcm/K) | Moderator / Coolant $\alpha_M$ (pcm/K) | Void Coefficient $\alpha_V$ (pcm/% void) | Inherent Stability |
| :--- | :---: | :---: | :---: | :--- |
| **PWR (HPR1000, BOC→EOC)** | $-3.2 \to -2.2$ | $-5 \to -65$ | $-100 \to -300$ | Strongly self-stabilizing |
| **BWR (Boiling Water)** | $-2.5$ | $-15$ | $-120\text{ to }-250$ | Load-follows via recirculation flow! |
| **HTGR (Graphite Pebble)** | $-4.0$ | $-2.0$ | $0$ (He gas) | Walk-away passive decay heat safety |
| **RBMK (Chernobyl, 1986)** | $-1.2$ | $+2.0$ | **$+45\text{ to }+50$ (POSITIVE!)** | Over-moderated graphite + $\text{H}_2\text{O}$ absorber! |

*Historical lesson (Chernobyl 1986):* Because the RBMK was moderated by **graphite** while **light water** acted mainly as a *thermal neutron absorber* (rather than the primary moderator), boiling water into steam removed neutron poison without losing graphite moderation—creating a catastrophic **positive void coefficient**!

---

## 6. Worked Problems

### Problem 11.1 · PWR Power Defect & Required Control Margin (HZP $\to$ HFP)
**Statement:** A PWR transitions from Hot Zero Power ($T_F = T_M = 565\text{ K}$) to $100\%$ Full Power ($\bar{T}_F = 980\text{ K}$, $\bar{T}_M = 585\text{ K}$). Given average $\alpha_F = -2.6\text{ pcm/K}$ and $\alpha_M = -32\text{ pcm/K}$, calculate the power defect and the soluble boron dilution required (boron worth $= -10.5\text{ pcm/ppm}$) to hold criticality.

**Solution:**
1. Fuel Doppler defect:
   $$\Delta\rho_F = (-2.6)\times (980 - 565) = -2.6 \times 415 = -1079\text{ pcm}$$
2. Moderator temperature defect:
   $$\Delta\rho_M = (-32)\times (585 - 565) = -32 \times 20 = -640\text{ pcm}$$
3. Total power defect:
   $$\Delta\rho_{\text{PD}} = -1079 - 640 = \mathbf{-1719\text{ pcm}} \quad (-2.64\,\$)$$
4. Required boron dilution to compensate $+1719\text{ pcm}$:
   $$\Delta C_B = -\frac{1719}{10.5} = \mathbf{-163.7\text{ ppm}}$$
   *(Conversely, when the reactor trips from HFP to HZP, $+1719\text{ pcm}$ of positive reactivity returns immediately—which is why Shutdown Margin calculations MUST subtract the full power defect from available rod worth!)*

### Problem 11.2 · Steady-State Temperature Drift After Uncompensated Reactivity Insertion
**Statement:** With all control rods stationary, $+150\text{ pcm}$ is accidentally inserted into a PWR operating at constant average coolant temperature ($\Delta T_M = 0$). If $\alpha_F = -2.5\text{ pcm/K}$ and fuel-to-coolant temperature rise scales linearly with power ($\bar{T}_F - \bar{T}_M = 400\text{ K}$ at $100\%$ power), find the new equilibrium fuel temperature and equilibrium power level!

**Solution:**
At the new critical equilibrium, Doppler feedback cancels the $+150\text{ pcm}$ insertion:
$$\Delta\rho_{\text{net}} = +150 + (-2.5)\Delta\bar{T}_F = 0 \implies \Delta\bar{T}_F = \mathbf{+60\text{ K}}$$
Since $\bar{T}_F - \bar{T}_M$ increases from $400\text{ K}$ to $460\text{ K}$, steady-state power rises automatically to:
$$\frac{P_{\text{new}}}{P_0} = \frac{460}{400} = \mathbf{115\%\text{ power}}$$
and stabilizes cleanly without runaway!
