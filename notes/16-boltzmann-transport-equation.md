# Chapter 16 · Boltzmann Neutron Transport Equation ($S_N$ Discrete Ordinates & $P_N$ Spherical Harmonics)
# 第十六章 · 玻尔兹曼中子输运方程（$S_N$ 离散纵标法与 $P_N$ 球谐函数法）

> **Tier:** IV · Core Design & Transport | **Prerequisites:** Chapters 06, 09, Differential Equations  
> **Canonical Sources:** Duderstadt & Hamilton Ch. 4 & 8; Stacey Ch. 8–9; Lewis & Miller (*Computational Methods of Neutron Transport*)  
> **Solver Reference:** Extends [`solvers/diffusion_2g.py`](../solvers/diffusion_2g.py) from $P_1$ diffusion to angular transport

---

## 1. Physical Intuition

Fick's Law and diffusion theory work wonderfully inside large, smoothly varying fuel zones—but they break down violently right where high-precision reactor physics matters most: inside black $\text{B}_4\text{C}$ control blades, across thin fuel-cladding-moderator pin cells, through deep biological radiation shields, and near vacuum boundaries! Whenever the neutron angular flux $\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)$ becomes strongly **anisotropic** (streaming preferentially along specific directions $\boldsymbol{\Omega}$), we must return to the **exact first-principles master equation of nuclear engineering**: the **Linear Boltzmann Neutron Transport Equation**.

---

## 2. The Seven-Dimensional Boltzmann Neutron Transport Equation

Define the **angular neutron flux** $\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t) = v\, n(\mathbf{r}, \boldsymbol{\Omega}, E, t)$ ($\text{n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}\cdot\text{sr}^{-1}\cdot\text{eV}^{-1}$), from which scalar flux and net current are exact angular moments:

$$\phi(\mathbf{r}, E, t) = \int_{4\pi} \psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)\,d\Omega, \qquad \mathbf{J}(\mathbf{r}, E, t) = \int_{4\pi} \boldsymbol{\Omega}\,\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)\,d\Omega$$

Because neutron–neutron collisions are utterly negligible (neutron density $\sim 10^9\text{ cm}^{-3}$ vs. atomic density $\sim 10^{22}\text{ cm}^{-3}$), the neutron transport equation is **strictly linear** in $\psi$:

$$\underbrace{\frac{1}{v}\frac{\partial\psi}{\partial t}}_{\text{Time Rate}} + \underbrace{\boldsymbol{\Omega}\cdot\nabla\psi}_{\text{Streaming}} + \underbrace{\Sigma_t(\mathbf{r}, E)\,\psi}_{\text{Total Removal}} = \underbrace{\int_0^\infty dE'\int_{4\pi} d\Omega'\,\Sigma_s(\mathbf{r}, E'\to E, \boldsymbol{\Omega}'\cdot\boldsymbol{\Omega})\,\psi(\mathbf{r}, \boldsymbol{\Omega}', E', t)}_{\text{In-Scattering Source}}$$
$$+ \underbrace{\frac{\chi(E)}{4\pi k_{\text{eff}}}\int_0^\infty dE'\,\nu\Sigma_f(\mathbf{r}, E')\,\phi(\mathbf{r}, E', t)}_{\text{Isotropic Fission Source}} + \underbrace{Q_{\text{ext}}(\mathbf{r}, \boldsymbol{\Omega}, E, t)}_{\text{External Source}}$$

Exact vacuum boundary condition on convex outer surface $\partial V$ with outward normal $\hat{\mathbf{n}}$:
$$\psi(\mathbf{r}_s, \boldsymbol{\Omega}, E, t) = 0 \qquad \forall\;\boldsymbol{\Omega}\cdot\hat{\mathbf{n}} < 0 \quad (\text{zero incoming neutrons!})$$

---

## 3. $P_N$ Spherical Harmonics Expansion & Derivation of Diffusion Theory ($P_1$)

In 1D planar geometry ($\mu = \cos\theta \in [-1, 1]$), expand $\psi(x, \mu)$ in orthogonal **Legendre polynomials** $P_\ell(\mu)$:

$$\psi(x, \mu) = \sum_{\ell=0}^{N} \frac{2\ell + 1}{2}\,\phi_\ell(x)\,P_\ell(\mu)$$

Notice the first two moments are exact physical quantities: $\phi_0(x) = \phi(x)$ (scalar flux) and $\phi_1(x) = J(x)$ (net current)! Projecting the 1D transport equation onto $P_\ell(\mu)$ generates the coupled **$P_N$ moment hierarchy**:

$$\frac{\ell + 1}{2\ell + 1}\frac{d\phi_{\ell+1}}{dx} + \frac{\ell}{2\ell + 1}\frac{d\phi_{\ell-1}}{dx} + \Sigma_{t,\ell}\phi_\ell = Q_\ell, \qquad \Sigma_{t,\ell} = \Sigma_t - \Sigma_{s,\ell}$$

Truncating at $N = 1$ ($\phi_2 \equiv 0$, i.e., **linearly anisotropic angular flux** $\psi \approx \frac{1}{2}\phi + \frac{3}{2}\mu J$) yields two equations:
- $\ell = 0$: $\dfrac{dJ}{dx} + \Sigma_a \phi = Q_0$ *(exact continuity!)*
- $\ell = 1$: $\dfrac{1}{3}\dfrac{d\phi}{dx} + (\Sigma_t - \bar{\mu}_0\Sigma_s)J = 0 \implies J = -\dfrac{1}{3\Sigma_{\text{tr}}}\dfrac{d\phi}{dx}$ *(Fick's Law emerges directly from $P_1$!)*

Higher-order **$SP_3$ (Simplified $P_3$)** retains $\phi_2, \phi_3$ with minimal cost and is widely used in modern PWR whole-core nodal codes!

---

## 4. $S_N$ Discrete Ordinates, Method of Characteristics (MOC) & Monte Carlo

| Deterministic / Stochastic Method | Core Discretization Idea | Strengths | Limitations | Reference Codes |
| :--- | :--- | :--- | :--- | :--- |
| **$S_N$ Discrete Ordinates** | Evaluate $\psi$ at $N$ Gauss–Legendre angles $\mu_m$ with quadrature weights $w_m$: $\phi \approx \sum_m w_m \psi_m$ | Fast sweeps, high accuracy in 1D/2D shielding & fast cores | **Ray effects** in low-scattering multi-D voids | DENOVO, PARTISN, TORT |
| **Method of Characteristics (MOC)** | Integrate exact 1D ODE $\frac{d\psi}{ds} + \Sigma_t\psi = q$ along dense ray tracks across arbitrary pin geometry | Exact 2D/3D pin-cell & assembly lattice geometry | High memory for 3D whole-core ray tracks | MPACT, CASMO, OpenMOC |
| **Continuous-Energy Monte Carlo** | Simulate billions of individual stochastic neutron random walks using exact ENDF cross sections | Zero geometric or energy-group approximation ("gold standard") | Slow $1/\sqrt{N}$ statistical convergence; noisy tallies in small cells | OpenMC, MCNP, Serpent, RMC |

### 1D $S_N$ Diamond-Difference Sweep Scheme
For discrete ordinate direction $\mu_m > 0$ across cell $i$ of width $\Delta x_i$:
$$\mu_m \frac{\psi_{m, i+1/2} - \psi_{m, i-1/2}}{\Delta x_i} + \Sigma_{t, i}\psi_{m, i} = q_{m, i}, \qquad \psi_{m, i} = \frac{1}{2}(\psi_{m, i+1/2} + \psi_{m, i-1/2})$$
Solving explicitly for the cell-centered and outgoing face flux sweeps cleanly from left to right for $\mu_m > 0$ and right to left for $\mu_m < 0$:
$$\psi_{m, i} = \frac{q_{m,i} + \frac{2|\mu_m|}{\Delta x_i}\psi_{m, \text{in}}}{\Sigma_{t,i} + \frac{2|\mu_m|}{\Delta x_i}}, \qquad \psi_{m, \text{out}} = 2\psi_{m,i} - \psi_{m, \text{in}}$$

---

## 5. Worked Problems

### Problem 16.1 · Exact $S_2$ Quadrature & Equivalence to Diffusion Scaling
**Statement:** In 1D slab geometry, write the $S_2$ Gauss–Legendre quadrature abscissas and weights $(\mu_m, w_m)$, and show that in a purely absorbing slab ($\Sigma_s = 0$) with incident isotropic flux $\psi_{\text{in}}$, $S_2$ predicts an attenuation length $\lambda_{\text{eff}} = \frac{1}{\sqrt{3}\Sigma_t}$.

**Solution:**
1. The roots of $P_2(\mu) = \frac{1}{2}(3\mu^2 - 1) = 0$ give the $S_2$ quadrature set:
   $$\mu_1 = -\frac{1}{\sqrt{3}} \approx -0.57735, \quad \mu_2 = +\frac{1}{\sqrt{3}} \approx +0.57735, \qquad w_1 = w_2 = 1.0$$
2. For forward-moving neutrons ($\mu_2 = +1/\sqrt{3}$) in a pure absorber:
   $$\frac{1}{\sqrt{3}}\frac{d\psi_2}{dx} + \Sigma_t\psi_2 = 0 \implies \psi_2(x) = \psi_2(0)\,e^{-\sqrt{3}\Sigma_t x}$$
   Hence $\lambda_{\text{eff}} = \dfrac{1}{\sqrt{3}\Sigma_t}$—matching the exact 1D $P_1$ diffusion length $L = \sqrt{D/\Sigma_t} = \sqrt{1/(3\Sigma_t^2)} = \dfrac{1}{\sqrt{3}\Sigma_t}$!

### Problem 16.2 · Diamond-Difference Positivity Condition
**Statement:** From the 1D $S_N$ diamond-difference sweep formula $\psi_{\text{out}} = 2\psi_i - \psi_{\text{in}}$ with $q = 0$, derive the maximum optical mesh thickness $\Sigma_t \Delta x$ that guarantees strictly non-negative outgoing flux $\psi_{\text{out}} \ge 0$.

**Solution:**
With $q = 0$, $\psi_i = \dfrac{2|\mu_m|/\Delta x}{\Sigma_t + 2|\mu_m|/\Delta x}\psi_{\text{in}}$, so:
$$\psi_{\text{out}} = \left(\frac{4|\mu_m|/\Delta x}{\Sigma_t + 2|\mu_m|/\Delta x} - 1\right)\psi_{\text{in}} = \frac{2|\mu_m| - \Sigma_t\Delta x}{2|\mu_m| + \Sigma_t\Delta x}\,\psi_{\text{in}} \ge 0 \iff \boxed{\Sigma_t \Delta x \le 2|\mu_m|}$$
If an optically thick shield cell violates $\Sigma_t \Delta x \le 2|\mu_{\min}|$, diamond difference oscillates negative—requiring negative flux fix-up or Step Characteristics!
