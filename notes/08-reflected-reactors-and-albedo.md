# Chapter 08 · Reflected Reactors, Reflector Savings $\delta$ & Albedo Boundary Conditions
# 第八章 · 带反射层反应堆、反射层节省与反照率边界条件

> **Tier:** II · Diffusion & Criticality | **Prerequisites:** Chapter 07  
> **Canonical Sources:** Lamarsh & Baratta Ch. 6; Duderstadt & Hamilton Ch. 6; Stacey Ch. 3  
> **Solver Reference:** [`solvers/buckling.py`](../solvers/buckling.py) (`solve_reflected_slab_1g`)

---

## 1. Physical Intuition

Surrounding a nuclear core with a non-fissile, low-absorption scattering blanket—pressurized $\text{H}_2\text{O}$ in a PWR, graphite in an HTGR, heavy water, or beryllium—delivers a double engineering jackpot:
1. **Reduced Critical Mass (Reflector Savings $\delta$):** Escaping neutrons bounce back into the core, cutting leakage and shrinking the required core radius by $\delta$.
2. **Power Flattening:** Returning neutrons elevate the flux near the core periphery, reducing the peak-to-average power ratio $F_q$ and allowing higher total core thermal output without violating centerline fuel melting or Departure from Nucleate Boiling (DNB) limits!

---

## 2. Exact One-Group Reflected Slab Criticality Equation

Consider a symmetric slab core occupying $|x| \le a_c$ ($D_c, \Sigma_{ac}, \nu\Sigma_{fc}$ with $B_c = \sqrt{B_m^2}$) flanked by a reflector of extrapolated thickness $\tilde{b}$ ($D_r, \Sigma_{ar}$, inverse diffusion length $\kappa_r = 1/L_r = \sqrt{\Sigma_{ar}/D_r}$):

- **Inside the core** ($0 \le x \le a_c$):
  $$\frac{d^2\phi_c}{dx^2} + B_c^2 \phi_c = 0 \implies \phi_c(x) = A\cos(B_c x)$$
- **Inside the reflector** ($a_c \le x \le a_c + \tilde{b}$):
  $$\frac{d^2\phi_r}{dx^2} - \kappa_r^2 \phi_r = 0 \implies \phi_r(x) = C\sinh\!\left[\kappa_r(a_c + \tilde{b} - x)\right]$$
  *(For an infinite reflector $\tilde{b} \to \infty$, $\phi_r(x) = C' e^{-\kappa_r(x - a_c)}$.)*

Enforcing **flux continuity** $\phi_c(a_c) = \phi_r(a_c)$ and **Fickian current continuity** $-D_c \phi_c'(a_c) = -D_r \phi_r'(a_c)$, then dividing the two equations eliminates $A$ and $C$ and yields the exact **reflected slab criticality transcendental equation**:

$$\boxed{D_c B_c \tan(B_c a_c) = D_r \kappa_r \coth(\kappa_r \tilde{b})}$$

---

## 3. Reflector Savings $\delta$ & Saturation Thickness

Compare the reflected critical half-thickness $a_c$ to the bare critical half-thickness $a_0 = \dfrac{\pi}{2 B_c}$. The **reflector savings** is defined as:

$$\delta \equiv a_0 - a_c = \frac{\pi}{2 B_c} - a_c$$

Since $\tan(B_c a_c) = \tan\!\left(\frac{\pi}{2} - B_c \delta\right) = \cot(B_c \delta)$, the criticality condition becomes:

$$\tan(B_c \delta) = \frac{D_c B_c}{D_r \kappa_r}\tanh(\kappa_r \tilde{b})$$

For a large core ($B_c \delta \ll 1$, $\tan(B_c\delta) \approx B_c\delta$), this simplifies to the famous rule-of-thumb formula:

$$\delta \approx \frac{D_c}{D_r} L_r \tanh\!\left(\frac{\tilde{b}}{L_r}\right)$$

**Crucial engineering insight:** Because $\tanh(2) = 0.964$ and $\tanh(3) = 0.995$, increasing reflector thickness beyond **$\sim 2\text{–}3\, L_r$** yields virtually zero additional reactivity savings! For water ($L_r \approx 3\text{–}4\text{ cm}$ at PWR temperatures, migration length $M_r \approx 7\text{–}8\text{ cm}$), a $20\text{–}25\text{ cm}$ water-plus-steel baffle reflector behaves effectively like an **infinite reflector**.

---

## 4. Albedo Boundary Condition

In full-core 3D nodal codes, modeling thick reflectors explicitly wastes mesh cells. Instead, the entire reflector can be replaced by a single **albedo boundary condition** at the core edge! Define the **albedo** $\beta$ as the ratio of returning to outgoing partial neutron currents:

$$\beta \equiv \frac{J_-(a_c)}{J_+(a_c)} = \frac{\frac{1}{4}\phi + \frac{1}{2}D\phi'}{\frac{1}{4}\phi - \frac{1}{2}D\phi'} = \frac{1 - 2 D_r \kappa_r \coth(\kappa_r \tilde{b})}{1 + 2 D_r \kappa_r \coth(\kappa_r \tilde{b})}$$

The boundary condition imposed directly on the core surface becomes a clean Robin condition:

$$\left.\frac{J_c}{\phi_c}\right|_{a_c} = -\left.\frac{D_c}{\phi_c}\frac{d\phi_c}{dx}\right|_{a_c} = \frac{1}{2}\left(\frac{1 - \beta}{1 + \beta}\right)$$

- $\beta = 0$: pure vacuum boundary (Marshak condition $J/\phi = 1/2$).
- $\beta \to 1$: ideal mirror reflector ($J = 0$, $\phi' = 0$).

---

## 5. Typical Infinite-Thickness Thermal Reflector Properties

| Reflector Material | $D_r$ (cm) | $L_r$ (cm) | Infinite Albedo $\beta_\infty$ | Practical Saturation Thickness |
| :--- | :---: | :---: | :---: | :---: |
| Light Water ($\text{H}_2\text{O}$, $20^\circ\text{C}$) | $0.16$ | $2.85$ | $0.80$ | $\sim 15\text{–}20\text{ cm}$ |
| Heavy Water ($\text{D}_2\text{O}$) | $0.87$ | $173$ | $0.98$ | $\sim 80\text{–}100\text{ cm}$ |
| Graphite ($\text{C}$) | $0.84$ | $59$ | $0.94$ | $\sim 60\text{–}100\text{ cm}$ |
| Beryllium ($\text{Be}$) | $0.50$ | $21$ | $0.91$ | $\sim 30\text{–}45\text{ cm}$ |

---

## 6. Worked Problems

### Problem 8.1 · Exact 1-Group Reflected Slab Savings
**Statement:** Consider the core from Problem 7.1 ($D_c = 0.85\text{ cm}$, $\Sigma_{ac} = 0.065\text{ cm}^{-1}$, $\nu\Sigma_{fc} = 0.078\text{ cm}^{-1}$, $B_c = 0.12367\text{ cm}^{-1}$) surrounded by an infinite water reflector ($D_r = 0.25\text{ cm}$, $\Sigma_{ar} = 0.015\text{ cm}^{-1}$). Calculate the bare critical half-thickness $a_0$, the reflected critical half-thickness $a_c$, the reflector savings $\delta$, and the reflector albedo $\beta$.

**Solution:**
1. Bare half-thickness: $a_0 = \dfrac{\pi}{2 \times 0.12367} = \mathbf{12.702\text{ cm}}$.
2. Reflector inverse diffusion length: $\kappa_r = \sqrt{0.015 / 0.25} = 0.24495\text{ cm}^{-1}$ ($L_r = 4.082\text{ cm}$).
3. Transcendental equation:
   $$D_c B_c \tan(B_c a_c) = D_r \kappa_r \implies \tan(0.12367\,a_c) = \frac{0.25 \times 0.24495}{0.85 \times 0.12367} = 0.5825$$
   $$0.12367\,a_c = \arctan(0.5825) = 0.5274\text{ rad} \implies a_c = \mathbf{4.265\text{ cm}}$$
4. Reflector savings: $\delta = 12.702 - 4.265 = \mathbf{8.437\text{ cm}}$ (a $66\%$ reduction in slab core thickness!).
5. Albedo:
   $$D_r \kappa_r = 0.06124 \implies \beta = \frac{1 - 2(0.06124)}{1 + 2(0.06124)} = \frac{0.8775}{1.1225} = \mathbf{0.7818}$$
   *(Verified directly by `solvers.solve_reflected_slab_1g`!)*

### Problem 8.2 · Why 1-Group Theory Misses the Thermal Flux Peak
**Statement:** In the 1-group reflected slab solution above, $\phi_r(x) = \phi(a_c)e^{-\kappa_r(x-a_c)}$ decays strictly monotonically in the reflector. Why does a *real* water-reflected PWR exhibit a **thermal flux peak** inside the reflector?

**Solution:**
One-group theory lumps fast and thermal neutrons together and sets the reflector source $S_r = 0$. In reality, **fast neutrons** leak from the core into the water reflector, where large $\Sigma_{1\to 2}$ rapidly thermalizes them into a strong volumetric **thermal neutron source** $S_2(x) = \Sigma_{1\to 2}\phi_1(x)$ right inside a low-absorption medium ($\Sigma_{a2,\text{water}} \ll \Sigma_{a2,\text{fuel}}$). Modeling this iconic phenomenon requires **Two-Group Diffusion Theory**—the subject of Chapter 09!
