# Chapter 14 · Control Rod Worth, First-Order Perturbation Theory & $1/M$ Critical Approach
# 第十四章 · 控制棒价值、一阶微扰理论与 $1/M$ 外推临界

> **Tier:** IV · Core Design & Transport | **Prerequisites:** Chapters 07, 09, 10  
> **Canonical Sources:** Lamarsh & Baratta Ch. 7; Duderstadt & Hamilton Ch. 13–14; Stacey Ch. 6 & 13  
> **Solver Reference:** [`solvers/diffusion_2g.py`](../solvers/diffusion_2g.py) (Rodded vs. unrodded assembly worth)

---

## 1. Physical Intuition

Inserting a control rod cluster ($\text{Ag–In–Cd}$ or $\text{B}_4\text{C}$) does not change reactivity linearly with insertion depth—moving a rod by $10\text{ cm}$ near the **center** of the core changes $k_{\text{eff}}$ dramatically, whereas moving the exact same rod $10\text{ cm}$ near the top or bottom boundary barely registers! Why? Because reactivity worth is weighted by **neutron importance squared** ($\phi^\dagger \phi \approx \phi^2$). Equally vital during initial reactor startup or refueling is knowing *how close* a subcritical core is to criticality without overshooting—accomplished universally via the **$1/M$ subcritical multiplication plot**.

---

## 2. First-Order Perturbation Theory & Differential/Integral Rod Worth

Write the unperturbed critical reactor operator as $\mathbf{M}\phi = \frac{1}{k}\mathbf{F}\phi$ (with adjoint/importance eigenfunction $\phi^\dagger$ satisfying $\mathbf{M}^\dagger \phi^\dagger = \frac{1}{k}\mathbf{F}^\dagger \phi^\dagger$). Introducing a small localized material perturbation $\delta\Sigma_a(\mathbf{r})$ or $\delta(\nu\Sigma_f)(\mathbf{r})$ shifts reactivity by the **First-Order Perturbation Formula**:

$$\boxed{\Delta\rho = \frac{\left\langle \phi^\dagger,\; \left(\delta\mathbf{F} - \delta\mathbf{M}\right)\phi \right\rangle}{\left\langle \phi^\dagger,\; \mathbf{F}\phi \right\rangle}}$$

In one-group diffusion theory (where the operator is self-adjoint, $\phi^\dagger(\mathbf{r}) = \phi(\mathbf{r})$!), inserting a small absorber perturbation $\delta\Sigma_a(\mathbf{r})$ shifts reactivity by:

$$\Delta\rho \approx -\frac{\displaystyle\int_V \delta\Sigma_a(\mathbf{r})\,\phi^2(\mathbf{r})\,dV}{\displaystyle\int_V \nu\Sigma_f\,\phi^2(\mathbf{r})\,dV}$$

### Iconic S-Shaped Integral Rod Worth Curve
Consider a control rod inserted a distance $z$ from the bottom ($0 \le z \le H$) into a bare axial cosine flux $\phi(z) = \phi_0 \sin(\pi z / H)$. The **differential rod worth** (pcm/cm) is proportional to $\sin^2(\pi z / H)$:

$$\frac{d\rho}{dz} = -\rho_{\text{tot}}\,\frac{2}{H}\sin^2\!\left(\frac{\pi z}{H}\right)$$

Integrating from $0$ to $z$ yields the classic **S-curve integral rod worth**:

$$\boxed{\Delta\rho(z) = -\rho_{\text{tot}}\left[\frac{z}{H} - \frac{1}{2\pi}\sin\!\left(\frac{2\pi z}{H}\right)\right]}$$

- At $z = 0$ and $z = H$: differential worth vanishes ($d\rho/dz = 0$).
- At midplane $z = H/2$: differential worth peaks at **$2 \times$ the average worth** ($2\rho_{\text{tot}}/H$)!
- **Rod Shadowing & Anti-Shadowing:** Two rods inserted right next to each other depress each other's flux, making combined worth *less* than the sum of individual worths (**shadowing**). Two rods on opposite sides push flux toward each other, making combined worth *greater* than the sum (**anti-shadowing**)—you can test both live in **Tab 1 of the Interactive Workbench**!

---

## 3. Subcritical Multiplication & $1/M$ Approach to Criticality

Consider a subcritical core ($k_{\text{eff}} < 1$) containing an external startup neutron source $S_0$ (e.g., $\text{Cf-252}$ or $\text{Sb–Be}$). Summing every subsequent fission generation $S_0 + k S_0 + k^2 S_0 + \dots$ yields the steady-state **subcritical multiplication factor** $M$:

$$M \equiv \frac{N_{\text{total}}}{S_0} = \frac{1}{1 - k_{\text{eff}}} \implies \boxed{\frac{1}{M} = 1 - k_{\text{eff}}}$$

In practice, absolute $S_0$ is unknown, so operators measure detector count rate $C_0$ in the initial deeply shutdown reference state and plot the **inverse count-rate ratio** $C_0 / C_j$ against control rod withdrawal position (or fuel assemblies loaded, or boron concentration diluted):

$$\frac{C_0}{C_j} = \frac{1 - k_j}{1 - k_0} \propto 1 - k_j$$

As the core approaches criticality ($k_j \to 1$), $C_0/C_j$ marches straight down toward **zero**! Linearly extrapolating the last two data points to $C_0 / C = 0$ predicts the exact critical rod position (or critical loading) safely before reaching $k = 1$. Strict nuclear safety protocol ("Half-Step Rule") allows withdrawing at most **half the extrapolated remaining distance** per step!

---

## 4. Shutdown Margin (SDM) & Stuck-Rod Criterion

**Shutdown Margin (SDM)** is the instantaneous negative reactivity by which the core remains subcritical if all control rods are tripped **EXCEPT the single rod of highest reactivity worth assumed stuck completely out of the core ($N - 1$ criterion)**! Commercial PWR technical specifications typically mandate $\text{SDM} \ge 1300\text{–}2000\text{ pcm}$ at all operating states.

---

## 5. Worked Problems

### Problem 14.1 · S-Curve Control Rod Worth at Quarter-Core Insertion
**Statement:** A control rod bank of total worth $\rho_{\text{tot}} = 1200\text{ pcm}$ is inserted $25\%$ of the way ($z = H/4$) into a $366\text{ cm}$ PWR core with an axial sine flux profile. Calculate the reactivity inserted so far and the differential rod worth at $z = H/4$ versus $z = H/2$.

**Solution:**
1. Reactivity inserted at $z / H = 0.25$:
   $$|\Delta\rho(H/4)| = 1200\left[0.25 - \frac{1}{2\pi}\sin\!\left(\frac{\pi}{2}\right)\right] = 1200(0.25 - 0.15915) = \mathbf{109.0\text{ pcm}}$$
   *(Only $9.1\%$ of the rod's worth is realized in the first $25\%$ of travel, whereas the middle $50\%$ of travel delivers **$81.8\%$** of the total worth!)*
2. Differential worth:
   - At $z = H/4$: $\left|\dfrac{d\rho}{dz}\right| = \dfrac{2 \times 1200}{366}\sin^2(\pi/4) = 6.557 \times 0.5 = \mathbf{3.28\text{ pcm/cm}}$.
   - At $z = H/2$: $\left|\dfrac{d\rho}{dz}\right| = 6.557 \times 1.0 = \mathbf{6.56\text{ pcm/cm}}$.

### Problem 14.2 · $1/M$ Critical Extrapolation During Fuel Loading
**Statement:** During initial core loading of a research reactor, a neutron detector records $C_0 = 200\text{ cps}$ at $10$ fuel elements, $C_1 = 400\text{ cps}$ at $20$ elements, and $C_2 = 1000\text{ cps}$ at $28$ elements. Use the $1/M$ linear extrapolation between the last two points to predict the critical number of fuel elements $N_c$, and find the next safe loading step under the Half-Step Rule.

**Solution:**
1. Compute inverse count-rate ratios $R_j = C_0 / C_j$:
   - $N = 10$: $R_0 = 1.000$
   - $N = 20$: $R_1 = 200 / 400 = 0.500$
   - $N = 28$: $R_2 = 200 / 1000 = 0.200$
2. Linear extrapolation from $(20, 0.500)$ and $(28, 0.200)$ to $R = 0$:
   $$\text{Slope } m = \frac{0.200 - 0.500}{28 - 20} = -0.0375\text{ /element}$$
   $$N_c = 28 + \frac{0 - 0.200}{-0.0375} = 28 + 5.33 = \mathbf{33.3\text{ elements}}$$
3. Half-Step Rule: Remaining predicted margin is $5.3$ elements $\implies$ add at most **2 fuel elements** (to $N = 30$) before recounting!
