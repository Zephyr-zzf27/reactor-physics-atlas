# Chapter 07 · Bare Homogeneous Reactors: Slab, Sphere, Cylinder & Geometric vs. Material Buckling ($B_g^2 = B_m^2$)
# 第七章 · 裸均匀反应堆：平板、球体、圆柱堆与几何曲率/材料曲率

> **Tier:** II · Diffusion & Criticality | **Prerequisites:** Chapter 06, Eigenvalue PDEs  
> **Canonical Sources:** Lamarsh & Baratta Ch. 6; Duderstadt & Hamilton Ch. 6; Stacey Ch. 3  
> **Solver Reference:** [`solvers/buckling.py`](../solvers/buckling.py) (`geometric_buckling`, `critical_bare_geometry`, `critical_mass_kg`)

---

## 1. Physical Intuition

Why can a small lump of enriched uranium never sustain a chain reaction, whereas a larger mass of the *exact same fuel* becomes critical? Because **fission production scales with core volume** ($\propto R^3$), while **neutron leakage scales with surface area** ($\propto R^2$). As a reactor grows, its surface-to-volume ratio shrinks until neutron production exactly balances absorption plus leakage. Mathematically, this competition is captured by the curvature—the **buckling** $B^2 = -\nabla^2\phi / \phi$—of the fundamental flux eigenmode!

---

## 2. The One-Group Reactor Equation & Criticality Condition

Setting the fission source $S = \frac{1}{k_{\text{eff}}}\nu\Sigma_f \phi$ in the steady-state uniform diffusion equation gives:

$$-D\nabla^2\phi + \Sigma_a \phi = \frac{1}{k_{\text{eff}}}\nu\Sigma_f \phi \implies \nabla^2\phi + B^2\phi = 0$$

With zero flux imposed on the extrapolated boundary ($\phi(\tilde{\mathbf{r}}_s) = 0$), this Helmholtz eigenvalue problem admits a discrete spectrum of modes, where the **fundamental mode** (strictly positive everywhere!) defines the **geometric buckling** $B_g^2$:

$$B_g^2 \equiv -\frac{\nabla^2 \phi_0}{\phi_0} \quad (\text{depends ONLY on core shape \& size})$$

Meanwhile, the fuel composition alone determines the **material buckling** $B_m^2$:

$$B_m^2 \equiv \frac{\nu\Sigma_f - \Sigma_a}{D} = \frac{k_\infty - 1}{L^2} \quad (\text{depends ONLY on material cross sections})$$

Substituting $\nabla^2\phi_0 = -B_g^2 \phi_0$ yields the **One-Group Criticality Formula**:

$$k_{\text{eff}} = \frac{k_\infty}{1 + L^2 B_g^2} = \frac{1 + L^2 B_m^2}{1 + L^2 B_g^2}$$

Therefore, a bare homogeneous reactor is **exactly critical ($k_{\text{eff}} = 1$) if and only if**:

$$\boxed{B_g^2 = B_m^2}$$

- $B_g^2 > B_m^2$: core is **too small** (excess leakage $\implies k_{\text{eff}} < 1$, subcritical).
- $B_g^2 < B_m^2$: core is **larger than critical** ($k_{\text{eff}} > 1$, supercritical).

---

## 3. Canonical Bare Reactor Geometries & Power Peaking Factors

All dimensions below are **extrapolated dimensions** (physical dimension plus $d = 2.13 D$ on each vacuum face):

| Geometry | Fundamental Flux Mode $\phi(\mathbf{r})$ | Geometric Buckling $B_g^2$ | Peak-to-Average Flux $\Omega = \phi_{\max}/\bar{\phi}$ | Minimum Critical Volume $V_{\min}$ |
| :--- | :--- | :---: | :---: | :---: |
| **Infinite Slab** (width $\tilde{a}$) | $\cos\!\left(\frac{\pi x}{\tilde{a}}\right)$ | $\left(\dfrac{\pi}{\tilde{a}}\right)^2$ | $\dfrac{\pi}{2} = 1.571$ | — |
| **Sphere** (radius $\tilde{R}$) | $\dfrac{\sin(\pi r / \tilde{R})}{\pi r / \tilde{R}}$ | $\left(\dfrac{\pi}{\tilde{R}}\right)^2$ | $\dfrac{\pi^2}{3} = 3.290$ | $\dfrac{4\pi^4}{3 B_m^3} = \dfrac{129.88}{B_m^3}$ |
| **Finite Cylinder** ($\tilde{R}, \tilde{H}$) | $J_0\!\left(\frac{j_{0,1} r}{\tilde{R}}\right)\cos\!\left(\frac{\pi z}{\tilde{H}}\right)$ | $\left(\dfrac{j_{0,1}}{\tilde{R}}\right)^2 + \left(\dfrac{\pi}{\tilde{H}}\right)^2$ | $\dfrac{\pi}{2}\cdot\dfrac{j_{0,1}}{2 J_1(j_{0,1})} = 3.639$ | $\dfrac{3\sqrt{3}\pi^2 j_{0,1}^2}{2 B_m^3} = \dfrac{148.29}{B_m^3}$ |
| **Parallelepiped** ($\tilde{a}, \tilde{b}, \tilde{c}$) | $\cos\!\left(\frac{\pi x}{\tilde{a}}\right)\cos\!\left(\frac{\pi y}{\tilde{b}}\right)\cos\!\left(\frac{\pi z}{\tilde{c}}\right)$ | $\left(\dfrac{\pi}{\tilde{a}}\right)^2 + \left(\dfrac{\pi}{\tilde{b}}\right)^2 + \left(\dfrac{\pi}{\tilde{c}}\right)^2$ | $\left(\dfrac{\pi}{2}\right)^3 = 3.876$ | $\dfrac{3\sqrt{3}\pi^3}{B_m^3} = \dfrac{161.13}{B_m^3}$ |

where $j_{0,1} = 2.404826$ is the first positive zero of the Bessel function $J_0(x)$ and $J_1(j_{0,1}) = 0.519147$.

### Optimal Minimum-Volume Cylinder Derivation
Minimizing $V = \pi \tilde{R}^2 \tilde{H}$ subject to $(j_{0,1}/\tilde{R})^2 + (\pi/\tilde{H})^2 = B_m^2$:
Expressing $\tilde{R}^2 = j_{0,1}^2 / [B_m^2 - (\pi/\tilde{H})^2]$ and setting $dV/d\tilde{H} = 0$ yields:

$$\left(\frac{\pi}{\tilde{H}}\right)^2 = \frac{1}{3}B_m^2, \qquad \left(\frac{j_{0,1}}{\tilde{R}}\right)^2 = \frac{2}{3}B_m^2 \implies \frac{\tilde{H}}{\tilde{D}} = \frac{\tilde{H}}{2\tilde{R}} = \frac{\pi}{\sqrt{2}\,j_{0,1}} \approx \mathbf{0.92374}$$

That is why commercial PWR pressure-vessel cores (like HPR1000: active height $\approx 3.66\text{ m}$, equivalent diameter $\approx 3.16\text{ m}$) maintain an aspect ratio close to $H/D \approx 1.0\text{–}1.2$! Notice also the universal critical volume hierarchy verified in `tests/test_solvers.py`:
$$V_{\text{sphere}} < V_{\text{opt cylinder}} < V_{\text{cube}} \quad (1.000 : 1.142 : 1.241)$$

---

## 4. Flux Normalization to Thermal Power $P$

Because the eigenvalue equation is linear, the flux amplitude is arbitrary until fixed by total reactor thermal power $P$:

$$P = E_{\text{rec}} \int_V \Sigma_f \phi(\mathbf{r})\,dV = E_{\text{rec}}\, \Sigma_f\, \bar{\phi}\, V \implies \phi_{\max} = \Omega \cdot \frac{P}{E_{\text{rec}}\,\Sigma_f\, V}$$

---

## 5. Worked Problems

### Problem 7.1 · Critical Radius & Volume Comparison
**Statement:** A homogeneous reactor medium has $D = 0.85\text{ cm}$, $\Sigma_a = 0.065\text{ cm}^{-1}$, and $\nu\Sigma_f = 0.078\text{ cm}^{-1}$. Compute $k_\infty$, $L$, $B_m^2$, the critical extrapolated sphere radius $\tilde{R}$, and the minimum-volume critical cylinder dimensions $(\tilde{R}_{\text{cyl}}, \tilde{H}_{\text{cyl}})$.

**Solution:**
1. Material properties:
   $$k_\infty = \frac{0.078}{0.065} = 1.2000, \qquad L^2 = \frac{0.85}{0.065} = 13.077\text{ cm}^2 \;(L = 3.616\text{ cm})$$
   $$B_m^2 = \frac{0.078 - 0.065}{0.85} = 0.015294\text{ cm}^{-2} \implies B_m = 0.12367\text{ cm}^{-1}$$
2. Critical sphere:
   $$\tilde{R} = \frac{\pi}{B_m} = \frac{3.14159}{0.12367} = \mathbf{25.40\text{ cm}}, \qquad V_{\text{sph}} = \frac{4}{3}\pi (25.40)^3 = \mathbf{68{,}660\text{ cm}^3}$$
   Physical radius: $R = \tilde{R} - 2.131 D = 25.40 - 1.81 = \mathbf{23.59\text{ cm}}$.
3. Minimum-volume cylinder:
   $$\tilde{R}_{\text{cyl}} = \frac{2.40483\sqrt{1.5}}{0.12367} = \mathbf{23.82\text{ cm}}, \qquad \tilde{H}_{\text{cyl}} = \frac{\pi\sqrt{3}}{0.12367} = \mathbf{44.00\text{ cm}}$$
   $$V_{\text{cyl}} = \pi (23.82)^2 (44.00) = \mathbf{78{,}392\text{ cm}^3} \;(= 1.142\, V_{\text{sph}})$$
   *(All verified to 12 significant figures in `solvers/buckling.py`!)*

### Problem 7.2 · Maximum Thermal Flux in a Cylindrical Core
**Statement:** A bare cylindrical reactor ($\tilde{R} = 150\text{ cm}$, $\tilde{H} = 350\text{ cm}$) operates at $P = 3000\text{ MW}_{\text{th}}$ with homogenized $\Sigma_f = 0.052\text{ cm}^{-1}$ and $E_{\text{rec}} = 3.204 \times 10^{-11}\text{ J/fiss}$. Find the average and peak neutron flux.

**Solution:**
1. Core volume: $V = \pi (150)^2 (350) = 2.474 \times 10^7\text{ cm}^3$.
2. Average flux:
   $$\bar{\phi} = \frac{3.0 \times 10^9}{3.204\times 10^{-11} \times 0.052 \times 2.474\times 10^7} = \mathbf{7.28 \times 10^{13}\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}}$$
3. Peak centerline flux ($\Omega_{\text{cyl}} = 3.639$):
   $$\phi_{\max} = 3.639 \times 7.28\times 10^{13} = \mathbf{2.65 \times 10^{14}\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}}$$
   *(In real power reactors, reflectors and radial enrichment zoning slash this peaking factor from $3.64$ down to $\lesssim 2.1$!)*
