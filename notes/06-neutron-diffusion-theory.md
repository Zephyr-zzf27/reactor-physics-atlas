# Chapter 06 · Neutron Diffusion Theory, Fick's Law & Diffusion Length $L$
# 第六章 · 中子扩散理论、斐克定律与扩散长度

> **Tier:** II · Diffusion & Criticality | **Prerequisites:** Chapter 05, Vector Calculus  
> **Canonical Sources:** Lamarsh & Baratta Ch. 5; Duderstadt & Hamilton Ch. 5; Stacey Ch. 3  
> **Solver Reference:** [`solvers/buckling.py`](../solvers/buckling.py) (`MaterialProperties1G`)

---

## 1. Physical Intuition

Neutrons inside a reactor core behave remarkably like molecules of a dilute gas diffusing through a background medium—random-walking from high-concentration zones toward low-concentration zones—except that neutrons can be **absorbed**, **born from fission**, or **leak out of the boundary**. Rather than solving the full seven-dimensional Boltzmann transport equation (Chapter 16) for angular flux $\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)$, **neutron diffusion theory** integrates over direction $\boldsymbol{\Omega}$ and relates the net neutron current $\mathbf{J}$ to the scalar flux gradient via **Fick's Law**, reducing core physics to an elegant Helmholtz elliptic PDE!

---

## 2. Neutron Continuity Equation & Fick's Law

Balancing neutrons in an arbitrary differential volume $dV$ yields the exact **one-speed continuity equation**:

$$\frac{1}{v}\frac{\partial \phi(\mathbf{r}, t)}{\partial t} = S(\mathbf{r}, t) - \Sigma_a(\mathbf{r})\,\phi(\mathbf{r}, t) - \nabla \cdot \mathbf{J}(\mathbf{r}, t)$$

where $\mathbf{J}(\mathbf{r}, t)$ is the **net neutron current vector** ($\text{n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}$). Under three assumptions—(i) weakly absorbing medium ($\Sigma_a \ll \Sigma_s$), (ii) distances $> 2\text{–}3\,\lambda_t$ away from localized sources or vacuum boundaries, and (iii) slowly varying time dependence—transport theory reduces to **Fick's Law**:

$$\mathbf{J}(\mathbf{r}) = -D(\mathbf{r})\,\nabla\phi(\mathbf{r}), \qquad D = \frac{1}{3\Sigma_{\text{tr}}} = \frac{1}{3(\Sigma_t - \bar{\mu}_0 \Sigma_s)}$$

where $\bar{\mu}_0 = \overline{\cos\theta_{\text{lab}}} = \dfrac{2}{3A}$ is the average cosine of the laboratory elastic scattering angle. Because scattering off light hydrogen ($A = 1$) is strongly forward-peaked ($\bar{\mu}_0 = 2/3$), the **transport cross section** $\Sigma_{\text{tr}} = \Sigma_t - \bar{\mu}_0\Sigma_s$ is substantially smaller than $\Sigma_t$, increasing the diffusion coefficient $D$!

Substituting Fick's Law into the continuity equation gives the **One-Group Neutron Diffusion Equation**:

$$\frac{1}{v}\frac{\partial\phi}{\partial t} - \nabla \cdot \left(D\nabla\phi\right) + \Sigma_a \phi = S$$

For a steady-state uniform medium ($D = \text{const}$):

$$-\nabla^2 \phi(\mathbf{r}) + \frac{1}{L^2}\phi(\mathbf{r}) = \frac{S(\mathbf{r})}{D}, \qquad L \equiv \sqrt{\frac{D}{\Sigma_a}}$$

---

## 3. Physical Meaning of the Diffusion Length $L$

Consider a point isotropic source of strength $S_0$ ($\text{n/s}$) in an infinite uniform absorbing medium. Solving the spherical diffusion equation gives:

$$\phi(r) = \frac{S_0}{4\pi D r}\, e^{-r / L}$$

Computing the **mean squared crow-flight distance** $\overline{r^2}$ from birth to absorption:

$$\overline{r^2} = \frac{\int_0^\infty r^2 \Sigma_a \phi(r)\,4\pi r^2\,dr}{\int_0^\infty \Sigma_a \phi(r)\,4\pi r^2\,dr} = \frac{\int_0^\infty r^3 e^{-r/L}\,dr}{\int_0^\infty r e^{-r/L}\,dr} = \frac{6 L^4}{L^2} = \mathbf{6 L^2}$$

Thus **$L = \sqrt{\overline{r^2}/6}$** directly measures how far a thermal neutron wanders before absorption! In a two-group/age-diffusion view, the total **migration area** from fission birth to thermal absorption is $M^2 = L_T^2 + \tau_T$, giving total crow-flight distance $\overline{r^2}_{\text{total}} = 6 M^2$.

---

## 4. Boundary & Interface Conditions in Diffusion Theory

1. **Material Interface Continuity (between regions $A$ and $B$):**
   Both scalar flux and normal net current must be strictly continuous:
   $$\phi_A(\mathbf{r}_s) = \phi_B(\mathbf{r}_s), \qquad -D_A\frac{\partial \phi_A}{\partial n}\bigg|_{\mathbf{r}_s} = -D_B\frac{\partial \phi_B}{\partial n}\bigg|_{\mathbf{r}_s}$$
   *(Notice why `solvers/diffusion_2g.py` uses the harmonic mean $D_{i+1/2} = \frac{2 D_i D_{i+1}}{D_i + D_{i+1}}$ at cell interfaces—it enforces exact flux & current continuity automatically!)*

2. **Vacuum Boundary & Extrapolation Distance $d$:**
   At a free boundary facing vacuum, zero incoming partial current $J_- = \frac{\phi}{4} + \frac{D}{2}\frac{\partial\phi}{\partial n} = 0$ gives the Robin condition $\phi / (-\partial\phi/\partial n) = 2 D$. Linearly extrapolating $\phi$ to zero locates the **extrapolated boundary** a distance $d$ outside the physical surface:
   $$d = \begin{cases} 2D = \frac{2}{3}\lambda_{\text{tr}}, & \text{diffusion theory (Marshak)} \\ 0.7104\,\lambda_{\text{tr}} = 2.131\, D, & \text{exact Milne transport theory} \end{cases}$$

3. **Symmetry / Reflective Boundary:** $\left.\dfrac{\partial \phi}{\partial n}\right|_{\mathbf{r}_s} = 0$ (zero net current).

---

## 5. Canonical Thermal Diffusion Parameters ($20^\circ\text{C}$)

| Medium | $D$ (cm) | $\Sigma_a$ ($\text{cm}^{-1}$) | $L = \sqrt{D/\Sigma_a}$ (cm) | Fermi Age $\tau_T$ ($\text{cm}^2$) | Migration Length $M = \sqrt{L^2 + \tau_T}$ (cm) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Light Water ($\text{H}_2\text{O}$) | $0.16$ | $0.0197$ | $2.85$ | $27$ | $5.9$ |
| Heavy Water ($\text{D}_2\text{O}$) | $0.87$ | $2.9\times 10^{-5}$ | $173$ | $131$ | $173$ |
| Graphite ($\text{C}$, $1.60\text{ g/cm}^3$) | $0.84$ | $2.4\times 10^{-4}$ | $59$ | $368$ | $62$ |
| Beryllium ($\text{Be}$) | $0.50$ | $1.0\times 10^{-3}$ | $21$ | $102$ | $23$ |
| Hot PWR Core ($\text{UO}_2 + \text{H}_2\text{O}$, $580\text{ K}$) | $0.39$ | $0.088$ | $2.11$ | $53$ | $7.6$ |

---

## 6. Worked Problems

### Problem 6.1 · Planar Isotropic Source in an Infinite Slab of Water
**Statement:** An infinite planar thermal neutron source emits $S_0 = 1.0 \times 10^8\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}$ at $x = 0$ inside a large water tank ($D = 0.16\text{ cm}$, $L = 2.85\text{ cm}$). Derive $\phi(x)$ and calculate the scalar flux at $x = 10\text{ cm}$.

**Solution:**
For $x > 0$, $-D\phi'' + \Sigma_a\phi = 0 \implies \phi(x) = A e^{-x/L}$. By symmetry, half the source flows right ($J(0^+) = S_0 / 2$):
$$-D \phi'(0^+) = \frac{D A}{L} = \frac{S_0}{2} \implies A = \frac{S_0 L}{2 D}$$
$$\phi(x) = \frac{S_0 L}{2 D} e^{-|x|/L}$$
At $x = 10\text{ cm}$:
$$\phi(10) = \frac{10^8 \times 2.85}{2 \times 0.16}\, e^{-10 / 2.85} = (8.906 \times 10^8) \times 0.02993 = \mathbf{2.67 \times 10^7\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}}$$

### Problem 6.2 · Diffusion Coefficient & Extrapolation Distance in Graphite
**Statement:** Reactor-grade graphite has $N_C = 8.02 \times 10^{22}\text{ cm}^{-3}$, $\sigma_s = 4.74\text{ b}$, $\sigma_a = 0.00353\text{ b}$. Calculate $\bar{\mu}_0$, $\Sigma_{\text{tr}}$, $D$, and the Milne extrapolation distance $d$.

**Solution:**
1. $\bar{\mu}_0 = \dfrac{2}{3A} = \dfrac{2}{36} = 0.05556$.
2. $\Sigma_s = 8.02\times 10^{22} \times 4.74\times 10^{-24} = 0.3801\text{ cm}^{-1}$, $\Sigma_a = 2.83\times 10^{-4}\text{ cm}^{-1}$.
3. $\Sigma_{\text{tr}} = \Sigma_a + (1 - \bar{\mu}_0)\Sigma_s = 2.83\times 10^{-4} + 0.94444 \times 0.3801 = \mathbf{0.3593\text{ cm}^{-1}}$.
4. $D = \dfrac{1}{3\Sigma_{\text{tr}}} = \mathbf{0.9278\text{ cm}}$, and $d = 2.131\, D = \mathbf{1.977\text{ cm}}$.
