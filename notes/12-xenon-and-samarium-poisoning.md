# Chapter 12 · Fission Product Poisoning: $^{135}\text{I} \to {}^{135}\text{Xe}$ & $^{149}\text{Pm} \to {}^{149}\text{Sm}$ Transients
# 第十二章 · 裂变产物中毒：碘-135/氙-135 与钷-149/钐-149 瞬态及“碘坑”死时间

> **Tier:** III · Kinetics, Feedback & Fuel Cycle | **Prerequisites:** Chapters 02, 05, 10  
> **Canonical Sources:** Lamarsh & Baratta Ch. 7; Duderstadt & Hamilton Ch. 15; Stacey Ch. 6  
> **Solver Reference:** [`solvers/xenon.py`](../solvers/xenon.py) (`equilibrium_iodine_xenon`, `solve_xenon_shutdown`, `solve_xenon_general`)

---

## 1. Physical Intuition

Among hundreds of fission products accumulating in nuclear fuel, one nuclide dominates operational reactor physics like no other: **Xenon-135 ($^{135}\text{Xe}$)**, with an astonishing thermal neutron absorption cross section of **$\sigma_{aX} = 2.65 \times 10^6\text{ barns}$**—nearly $4000\times$ larger than $^{235}\text{U}$! Even trickier, $96.5\%$ of $^{135}\text{Xe}$ is *not* born directly from fission, but arrives hours later via $\beta^-$ decay of its parent **Iodine-135 ($^{135}\text{I}$, $T_{1/2} = 6.7\text{ h}$)**. When a high-flux reactor shuts down, neutron burnout of $^{135}\text{Xe}$ vanishes instantly while stored $^{135}\text{I}$ keeps decaying into $^{135}\text{Xe}$ faster than $^{135}\text{Xe}$ ($T_{1/2} = 9.2\text{ h}$) decays away—producing a towering post-shutdown poisoning spike known as the **"Iodine Pit" (碘坑)** that can lock the reactor out of restart for $15\text{–}40$ hours (**Xenon Dead-Time**)!

![Xe-135 Post-Shutdown Poisoning Transients & Reactor Dead-Time](../assets/figures/05-xenon-dead-time.svg)

---

## 2. Coupled $^{135}\text{I}$–$^{135}\text{Xe}$ Rate Equations

Neglecting the tiny $19\text{ s}$ precursor $^{135}\text{Te}$ (lumping its yield into cumulative $\gamma_I = 0.0639$, with direct xenon yield $\gamma_X = 0.00228$) and noting $^{135}\text{I}$ has negligible neutron capture ($\sigma_{aI} \approx 7\text{ b}$):

$$\frac{dI}{dt} = \gamma_I \Sigma_f \phi(t) - \lambda_I I(t)$$

$$\frac{dX}{dt} = \gamma_X \Sigma_f \phi(t) + \lambda_I I(t) - \left(\lambda_X + \sigma_{aX}\phi(t)\right) X(t)$$

### Equilibrium Xenon & Flux Saturation
Setting $dI/dt = dX/dt = 0$ at steady thermal flux $\phi_0$:

$$I_\infty = \frac{\gamma_I \Sigma_f \phi_0}{\lambda_I}, \qquad X_\infty = \frac{(\gamma_I + \gamma_X)\Sigma_f \phi_0}{\lambda_X + \sigma_{aX}\phi_0} = \frac{(\gamma_I + \gamma_X)\Sigma_f}{\sigma_{aX}} \cdot \frac{\phi_0}{\phi_0 + \phi_X}$$

where the **characteristic xenon flux** is $\phi_X \equiv \dfrac{\lambda_X}{\sigma_{aX}} = \dfrac{2.09\times 10^{-5}}{2.65\times 10^{-18}} \approx \mathbf{7.89 \times 10^{12}\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}}$.

The negative reactivity worth of xenon poisoning is:

$$\rho_{\text{Xe}}(t) = -\frac{\sigma_{aX} X(t)}{\Sigma_{a,\text{core}}} \implies -\rho_{\text{Xe},\infty}(\phi_0) = (\gamma_I + \gamma_X)\frac{\Sigma_f}{\Sigma_a} \cdot \frac{\phi_0}{\phi_0 + \phi_X}$$

*Remarkable saturation behavior:* While $I_\infty$ grows **linearly** with $\phi_0$ without bound, equilibrium xenon $X_\infty$ **saturates** for $\phi_0 \gg \phi_X$ at a ceiling of $\approx \mathbf{3185\text{ pcm}}$ ($\sim -3.2\%\,\Delta k/k$)!

---

## 3. Post-Shutdown Xenon Peak & Dead-Time Analysis

Upon instantaneous shutdown ($\phi(t) = 0$ for $t > 0$) from equilibrium $(I_0, X_0)$:

$$I(t) = I_0 e^{-\lambda_I t}$$

$$X(t) = X_0 e^{-\lambda_X t} + \frac{\lambda_I}{\lambda_I - \lambda_X} I_0 \left(e^{-\lambda_X t} - e^{-\lambda_I t}\right)$$

Notice why the spike scales dramatically with $\phi_0$: $I_0 \propto \phi_0$ is **unbounded**, whereas $X_0$ saturated! Setting $dX/dt = 0$ yields the exact **time to peak xenon**:

$$t_{\text{peak}} = \frac{1}{\lambda_I - \lambda_X} \ln\!\left[\frac{\lambda_I}{\lambda_X}\left(1 - \frac{\lambda_I - \lambda_X}{\lambda_I}\frac{X_0}{I_0}\right)\right]$$

As $\phi_0 \to \infty$ ($X_0 / I_0 \to 0$), $t_{\text{peak}}$ approaches an asymptotic universal limit of $\dfrac{\ln(\lambda_I/\lambda_X)}{\lambda_I - \lambda_X} = \mathbf{11.3\text{ hours}}$!

### Exact Solver Benchmarks (`solvers/xenon.py`, $\rho_{\text{excess}} = 10{,}000\text{ pcm}$)

| Pre-Shutdown Flux $\phi_0$ ($\text{n/cm}^2\text{s}$) | Equilibrium Worth (pcm) | Peak Shutdown Worth (pcm) | Time to Peak $t_{\text{peak}}$ (h) | Dead-Time Duration (h) |
| :---: | :---: | :---: | :---: | :---: |
| $1 \times 10^{13}$ | $1{,}781$ | $2{,}157$ | $4.64$ | $0.00$ (no lockout) |
| $5 \times 10^{13}$ | $2{,}752$ | $7{,}334$ | $9.37$ | $0.00$ (no lockout) |
| $1 \times 10^{14}$ | $2{,}954$ | $13{,}456$ | $10.27$ | $17.80$ |
| $2 \times 10^{14}$ | $3{,}066$ | $25{,}626$ | $10.77$ | $32.94$ |

*Marine nuclear propulsion note (HEU "三海一核"):* Submarine and icebreaker reactors demand immediate restart capability after an emergency SCRAM—they MUST carry large built-in excess reactivity (high $^{235}\text{U}$ loading) specifically to **override the Xenon peak** with zero dead-time!

---

## 4. Samarium-149 Poisoning & Spatial Xenon Oscillations

### Samarium-149 ($^{149}\text{Nd} \xrightarrow{1.7\text{ h}} {}^{149}\text{Pm} \xrightarrow{53.1\text{ h}} {}^{149}\text{Sm}$ stable!)
Because $^{149}\text{Sm}$ ($\gamma_{\text{Pm}} = 0.0108$, $\sigma_{a,\text{Sm}} = 41{,}000\text{ b}$) is **stable** ($\lambda_{\text{Sm}} = 0$):
1. Equilibrium samarium is **completely independent of flux**:
   $$S_\infty = \frac{\gamma_{\text{Pm}}\Sigma_f}{\sigma_{a,\text{Sm}}} \implies -\rho_{\text{Sm},\infty} = \gamma_{\text{Pm}}\frac{\Sigma_f}{\Sigma_a} \approx \mathbf{520\text{–}700\text{ pcm}}$$
2. After shutdown, $^{149}\text{Pm}$ decays irreversibly into $^{149}\text{Sm}$ and **never decays away**—persisting until the reactor restarts and burns it back down!

### Axial & Azimuthal Xenon Oscillations
In tall commercial PWR cores ($H \gtrsim 3.5\text{ m}$), if flux tilts slightly upward, $^{135}\text{Xe}$ burns out faster in the top half while $^{135}\text{I}$ accumulates there—amplifying the tilt, then hours later $^{135}\text{I}$ decays into fresh $^{135}\text{Xe}$ that crushes the top half and flips power to the bottom half! Left undamped, this creates $24\text{–}30\text{ h}$ **axial xenon oscillations** controlled operationally via gray control rods and **Axial Offset (AO)** monitoring.

---

## 5. Worked Problems

### Problem 12.1 · Equilibrium Xenon Worth in a PWR
**Statement:** Using `DEFAULT_XENON_PARAMS` ($\gamma_I = 0.0639, \gamma_X = 0.00228, \lambda_X = 2.09\times 10^{-5}\text{ s}^{-1}, \sigma_{aX} = 2.65\times 10^{-18}\text{ cm}^2, \Sigma_f = 0.052\text{ cm}^{-1}, \Sigma_a = 0.108\text{ cm}^{-1}$), calculate equilibrium xenon reactivity worth at $\phi_0 = 5.0 \times 10^{13}\text{ n/cm}^2\text{s}$ and the infinite-flux ceiling.

**Solution:**
1. Asymptotic ceiling:
   $$|\rho_{\text{Xe},\max,\text{eq}}| = (0.0639 + 0.00228)\times \frac{0.052}{0.108} \times 10^5 = 0.06618 \times 0.48148 \times 10^5 = \mathbf{3186\text{ pcm}}$$
2. At $\phi_0 = 5.0 \times 10^{13}$ ($\phi_X = 7.887 \times 10^{12}$):
   $$|\rho_{\text{Xe},\text{eq}}| = 3186 \times \frac{50.0}{50.0 + 7.887} = 3186 \times 0.86375 = \mathbf{2752\text{ pcm}}$$

### Problem 12.2 · Startup vs. Shutdown Asymmetry
**Statement:** Explain physically why ramping a PWR down from $100\%$ to $50\%$ power initially causes reactivity to **decrease** for $\sim 6\text{ hours}$ before rising, requiring operators to withdraw rods or dilute boron during a power *reduction*!

**Solution:**
When flux drops by half, xenon burnout $\sigma_{aX}\phi X$ drops immediately by half while $^{135}\text{I}$ stored at the $100\%$ power inventory keeps decaying into $^{135}\text{Xe}$ at the old full-power rate. Consequently, $X(t)$ temporarily surges *above* equilibrium, inserting negative reactivity until $^{135}\text{I}$ decays down to the new $50\%$ equilibrium over the next $\sim 20\text{–}30$ hours! Try simulating this directly in **Tab 2 of the Interactive Workbench**.
