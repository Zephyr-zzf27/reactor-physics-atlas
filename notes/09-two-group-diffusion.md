# Chapter 09 · Two-Group & Multi-Group Neutron Diffusion Theory
# 第九章 · 两群与多群中子扩散理论

> **Tier:** II · Diffusion & Criticality | **Prerequisites:** Chapters 05–08, Linear Algebra  
> **Canonical Sources:** Lamarsh & Baratta Ch. 6; Duderstadt & Hamilton Ch. 7 & 10; Stacey Ch. 3  
> **Solver Reference:** [`solvers/diffusion_2g.py`](../solvers/diffusion_2g.py) (`solve_2g_1d`, `solve_2g_2d`, `analytical_bare_2g_keff`)

---

## 1. Physical Intuition

Because neutron cross sections vary by orders of magnitude across $10\text{ MeV}$ down to $0.001\text{ eV}$, collapsing all neutrons into one speed fails to capture two defining features of real light-water reactors: (1) fast neutrons diffuse far and trigger $^{238}\text{U}$ resonance capture, while thermal neutrons diffuse short distances and drive $^{235}\text{U}$ fission, and (2) fast neutrons leaking into a water reflector slow down to create the iconic **thermal neutron flux peak** just outside the fuel boundary. Partitioning energy into $G$ discrete energy groups—especially the workhorse **Two-Group Diffusion Model** (Group 1: fast/epithermal $E > 0.625\text{ eV}$; Group 2: thermal $E \le 0.625\text{ eV}$)—unlocks industrial-grade PWR core physics!

![1D Two-Group Reflected PWR Core Neutron Flux Profile](../assets/figures/03-two-group-flux-profile.svg)

---

## 2. Coupled Two-Group Steady-State Eigenvalue Equations

Assuming all fission neutrons are born into the fast group ($\chi_1 = 1, \chi_2 = 0$) and neglecting thermal-to-fast upscattering ($\Sigma_{2\to 1} = 0$), the coupled two-group diffusion eigenvalue system reads:

$$-\nabla \cdot (D_1 \nabla \phi_1) + \Sigma_{R1}\phi_1 = \frac{1}{k_{\text{eff}}}\left(\nu\Sigma_{f1}\phi_1 + \nu\Sigma_{f2}\phi_2\right)$$

$$-\nabla \cdot (D_2 \nabla \phi_2) + \Sigma_{a2}\phi_2 = \Sigma_{1\to 2}\phi_1$$

where the **fast removal cross section** is $\Sigma_{R1} = \Sigma_{a1} + \Sigma_{1\to 2}$.

### Exact Bare Homogeneous Two-Group Criticality
For a bare homogeneous core where $\nabla^2\phi_g = -B_g^2\phi_g$, the differential equations become a $2 \times 2$ algebraic eigenvalue problem:

$$\begin{pmatrix} D_1 B_g^2 + \Sigma_{R1} & 0 \\ -\Sigma_{1\to 2} & D_2 B_g^2 + \Sigma_{a2} \end{pmatrix} \begin{pmatrix} \phi_1 \\ \phi_2 \end{pmatrix} = \frac{1}{k_{\text{eff}}} \begin{pmatrix} \nu\Sigma_{f1} & \nu\Sigma_{f2} \\ 0 & 0 \end{pmatrix} \begin{pmatrix} \phi_1 \\ \phi_2 \end{pmatrix}$$

Solving for the fast-to-thermal flux ratio and the exact eigenvalue $k_{\text{eff}}$ yields:

$$\frac{\phi_1}{\phi_2} = \frac{D_2 B_g^2 + \Sigma_{a2}}{\Sigma_{1\to 2}}$$

$$\boxed{k_{\text{eff}} = \frac{\nu\Sigma_{f1}}{D_1 B_g^2 + \Sigma_{R1}} + \left(\frac{\Sigma_{1\to 2}}{D_1 B_g^2 + \Sigma_{R1}}\right)\left(\frac{\nu\Sigma_{f2}}{D_2 B_g^2 + \Sigma_{a2}}\right)}$$

Notice how cleanly this reproduces the Six-Factor Formula! Factoring out $L_1^2 = D_1/\Sigma_{R1}$ (Fermi age $\tau_T$) and $L_2^2 = D_2/\Sigma_{a2}$:
- If $\nu\Sigma_{f1} = 0$, $k_\infty = \dfrac{\Sigma_{1\to 2}}{\Sigma_{R1}}\dfrac{\nu\Sigma_{f2}}{\Sigma_{a2}} = p \cdot (\eta f)$, and $k_{\text{eff}} = \dfrac{k_\infty}{(1 + L_1^2 B_g^2)(1 + L_2^2 B_g^2)} = k_\infty P_{\text{FNL}} P_{\text{TNL}}$!

---

## 3. Finite-Difference Discretization & Power Iteration Algorithm

For heterogeneous 1D/2D/3D cores with fuel enrichment zones, control rods, and water reflectors, we discretize onto cell-centered meshes $(i, j)$ with **harmonic-mean interface diffusion coefficients**:

$$D_{g, i+1/2} = \frac{2\, D_{g, i}\, D_{g, i+1}}{D_{g, i} + D_{g, i+1}}$$

Writing the discretized operators in block matrix form $\mathbf{M}_1 \boldsymbol{\phi}_1 = \frac{1}{k}\mathbf{F}(\boldsymbol{\phi}_1, \boldsymbol{\phi}_2)$ and $\mathbf{M}_2 \boldsymbol{\phi}_2 = \mathbf{S}_{12}\boldsymbol{\phi}_1$, **Power Iteration** converges monotonically to the dominant (fundamental positive) eigenmode $(k_{\text{eff}}, \boldsymbol{\phi}_1, \boldsymbol{\phi}_2)$:

1. Initialize $\boldsymbol{\phi}_1^{(0)} = \mathbf{1},\; \boldsymbol{\phi}_2^{(0)} = \mathbf{1},\; k^{(0)} = 1$, fission source $\mathbf{Q}^{(0)} = \nu\Sigma_{f1}\boldsymbol{\phi}_1^{(0)} + \nu\Sigma_{f2}\boldsymbol{\phi}_2^{(0)}$.
2. For iteration $m = 1, 2, \dots$:
   - Solve fast group: $\mathbf{M}_1 \boldsymbol{\phi}_1^{(m)} = \frac{1}{k^{(m-1)}} \mathbf{Q}^{(m-1)}$
   - Solve thermal group: $\mathbf{M}_2 \boldsymbol{\phi}_2^{(m)} = \mathbf{S}_{12} \boldsymbol{\phi}_1^{(m)}$
   - Update fission source: $\mathbf{Q}^{(m)} = \nu\Sigma_{f1}\boldsymbol{\phi}_1^{(m)} + \nu\Sigma_{f2}\boldsymbol{\phi}_2^{(m)}$
   - Update eigenvalue: $k^{(m)} = k^{(m-1)} \dfrac{\|\mathbf{Q}^{(m)}\|_1}{\|\mathbf{Q}^{(m-1)}\|_1}$
   - Normalize flux and check convergence $\max\!\left(\frac{|k^{(m)}-k^{(m-1)}|}{k^{(m)}},\; \|\boldsymbol{\phi}_2^{(m)} - \boldsymbol{\phi}_2^{(m-1)}\|_\infty\right) < \epsilon$.

The convergence rate is governed by the **dominance ratio** $\text{DR} = k_2 / k_1 < 1$ (larger cores have DR closer to 1, requiring more iterations or Chebyshev/Wielandt acceleration).

---

## 4. Multi-Group Generalization ($G$ Groups)

For general $G$-group core analysis (e.g., 4–8 groups for PWRs, 33–70 groups for fast reactors):

$$-\nabla\cdot(D_g\nabla\phi_g) + \Sigma_{r,g}\phi_g = \sum_{\substack{g'=1 \\ g'\neq g}}^{G} \Sigma_{s, g'\to g}\phi_{g'} + \frac{\chi_g}{k_{\text{eff}}}\sum_{g'=1}^{G} \nu\Sigma_{f,g'}\phi_{g'}, \qquad g = 1, \dots, G$$

---

## 5. Canonical Homogenized PWR Two-Group Constants (`solvers/diffusion_2g.py`)

| Region | $D_1$ (cm) | $D_2$ (cm) | $\Sigma_{a1}$ ($\text{cm}^{-1}$) | $\Sigma_{1\to 2}$ ($\text{cm}^{-1}$) | $\Sigma_{a2}$ ($\text{cm}^{-1}$) | $\nu\Sigma_{f1}$ ($\text{cm}^{-1}$) | $\nu\Sigma_{f2}$ ($\text{cm}^{-1}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| PWR Fuel ($3.2\%$, $600\text{ ppm B}$) | $1.430$ | $0.390$ | $0.0095$ | $0.0175$ | $0.0863$ | $0.0068$ | $0.1280$ |
| PWR Fuel (Rodded) | $1.430$ | $0.390$ | $0.0123$ | $0.0175$ | $0.1123$ | $0.0068$ | $0.1280$ |
| $\text{H}_2\text{O}$ Reflector ($580\text{ K}$) | $1.550$ | $0.260$ | $0.0005$ | $0.0320$ | $0.0185$ | $0.0000$ | $0.0000$ |

---

## 6. Worked Problems

### Problem 9.1 · Infinite-Medium $k_\infty$ & Fast-to-Thermal Flux Ratio
**Statement:** Using the unrodded PWR fuel constants in the table above, calculate $k_\infty$, the fast fission contribution fraction, and the infinite-medium fast-to-thermal flux ratio $\phi_1 / \phi_2$.

**Solution:**
1. Fast removal cross section: $\Sigma_{R1} = 0.0095 + 0.0175 = 0.0270\text{ cm}^{-1}$.
2. Fast and thermal contributions to $k_\infty$:
   $$k_{\infty, 1} = \frac{\nu\Sigma_{f1}}{\Sigma_{R1}} = \frac{0.0068}{0.0270} = 0.2519$$
   $$k_{\infty, 2} = \frac{\Sigma_{1\to 2}}{\Sigma_{R1}}\frac{\nu\Sigma_{f2}}{\Sigma_{a2}} = \frac{0.0175}{0.0270}\times\frac{0.1280}{0.0863} = 0.64815 \times 1.4832 = 0.9613$$
   $$k_\infty = 0.2519 + 0.9613 = \mathbf{1.2132}$$
   *(About $20.8\%$ of all fissions come from fast/epithermal neutrons in a typical PWR lattice!)*
3. Infinite-medium flux ratio:
   $$\frac{\phi_1}{\phi_2} = \frac{\Sigma_{a2}}{\Sigma_{1\to 2}} = \frac{0.0863}{0.0175} = \mathbf{4.931}$$
   Compare this against our full 1D reflected numerical simulation in Figure 3: $\phi_1(0)/\phi_2(0) = \mathbf{4.94}$!

### Problem 9.2 · Reflector Reactivity Worth & Flux Flattening (Solver Benchmark)
**Statement:** A 140 cm PWR slab core with the constants above is evaluated bare versus flanked by two 25 cm $\text{H}_2\text{O}$ reflectors using `solve_2g_1d` ($\Delta x = 0.5\text{ cm}$). Interpret the computed results: $k_{\text{bare}} = 1.17954$, $k_{\text{refl}} = 1.18705$, $F_{q,\text{bare}} = 1.571$, $F_{q,\text{refl}} = 1.395$.

**Solution:**
1. Reflector reactivity worth:
   $$\Delta\rho = \left(\frac{1}{k_{\text{bare}}} - \frac{1}{k_{\text{refl}}}\right)\times 10^5 = \left(0.84779 - 0.84242\right)\times 10^5 = \mathbf{+536\text{ pcm}}$$
2. Peaking factor reduction:
   The water reflector slows leaking fast neutrons into thermal neutrons that diffuse back into the outer fuel cells, boosting peripheral power and lowering the peak-to-average power ratio by $\frac{1.571 - 1.395}{1.571} = \mathbf{11.2\%}$! Explore this live in 2D on **Tab 1 of the Interactive Workbench**.
