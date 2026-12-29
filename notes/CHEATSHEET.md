# Reactor Physics Master Formula Cheatsheet
# 核反应堆物理核心公式速查手册

> **Scope:** Complete exam & engineering quick-reference spanning Chapters 01–18 (Lamarsh · Duderstadt & Hamilton · Stacey · HEU Nuclear Engineering Curriculum).

---

## 1. Fundamental Constants & Conversions

| Quantity | Symbol | Value |
| :--- | :---: | :--- |
| Avogadro's number | $N_A$ | $6.02214076 \times 10^{23}\text{ mol}^{-1}$ |
| Atomic mass unit | $1\text{ u}\cdot c^2$ | $931.4941\text{ MeV}$ |
| Boltzmann constant | $k_B$ | $8.617333 \times 10^{-5}\text{ eV/K}$ |
| Barn | $1\text{ b}$ | $10^{-24}\text{ cm}^2$ |
| Thermal reference ($293.6\text{ K}$) | $E_0,\; v_0$ | $0.0253\text{ eV},\; 2200\text{ m/s}$ |
| Recoverable $^{235}\text{U}$ fission energy | $E_{\text{rec}}$ | $\approx 200\text{ MeV} = 3.204 \times 10^{-11}\text{ J}$ |
| Fissions per Watt-second | $1\text{ W}$ | $3.121 \times 10^{10}\text{ fissions/s}$ ($\sim 1.05\text{ g }{}^{235}\text{U/MWd}$) |
| Reactivity units | $1\text{ pcm},\; 1\,\text{\$}$ | $10^{-5}\,\Delta k/k,\quad \beta_{\text{eff}} \approx 650\text{ pcm}\;({}^{235}\text{U})$ |

---

## 2. Nuclear Energetics, Decay & Cross Sections (Ch. 01–04)

- **SEMF Binding Energy:**
  $$B(A, Z) = a_v A - a_s A^{2/3} - a_c\frac{Z(Z-1)}{A^{1/3}} - a_a\frac{(A - 2Z)^2}{A} \pm \frac{a_p}{\sqrt{A}}$$
- **Reaction $Q$-Value & Endothermic Threshold:**
  $$Q = (M_a + M_X - M_Y - M_b)c^2, \qquad T_{\text{th}} = (-Q)\left(1 + \frac{m_a}{M_X}\right)$$
- **Bateman Matrix Exponential & Daughter Peak:**
  $$\mathbf{N}(t) = \exp(\mathbf{A} t)\mathbf{N}(0), \qquad t_{\max} = \frac{\ln(\lambda_2/\lambda_1)}{\lambda_2 - \lambda_1}, \qquad \frac{A_2}{A_1}\bigg|_{\text{eq}} = \frac{\lambda_2}{\lambda_2 - \lambda_1}$$
- **Cross Sections & Doppler Width:**
  $$\Sigma_x = N\sigma_x, \quad \lambda_t = \frac{1}{\Sigma_t}, \quad \Delta_D = \sqrt{\frac{4 E_0 k_B T}{A}}, \quad \bar{\sigma}_a(T) = \frac{\sqrt{\pi}}{2} g_a(T)\sigma_a(E_0)\sqrt{\frac{T_0}{T}}$$
- **Elastic Slowing Down:**
  $$\alpha = \left(\frac{A-1}{A+1}\right)^2, \quad \xi = 1 + \frac{\alpha}{1-\alpha}\ln\alpha \approx \frac{2}{A + 2/3}, \quad \phi(E) = \frac{S_0}{\xi\Sigma_s E}, \quad p = \exp\!\left(-\frac{N_F I_{\text{eff}}}{\bar{\xi}\Sigma_s}\right)$$

---

## 3. Diffusion Theory, Buckling & Two-Group Criticality (Ch. 05–09)

- **Six-Factor Formula:**
  $$k_\infty = \eta\, f\, p\, \epsilon, \qquad k_{\text{eff}} = k_\infty P_{\text{FNL}} P_{\text{TNL}} = \frac{k_\infty}{(1 + \tau_T B_g^2)(1 + L_T^2 B_g^2)}$$
- **Fick's Law & Diffusion Length:**
  $$\mathbf{J} = -D\nabla\phi, \quad D = \frac{1}{3\Sigma_{\text{tr}}}, \quad \Sigma_{\text{tr}} = \Sigma_t - \frac{2}{3A}\Sigma_s, \quad L = \sqrt{\frac{D}{\Sigma_a}}, \quad d = 2.131\, D$$
- **Bare One-Group Criticality ($B_g^2 = B_m^2$):**
  $$B_m^2 = \frac{\nu\Sigma_f - \Sigma_a}{D} = \frac{k_\infty - 1}{L^2}, \qquad k_{\text{eff}} = \frac{k_\infty}{1 + L^2 B_g^2}$$
  - Slab: $(\pi/\tilde{a})^2$ | Sphere: $(\pi/\tilde{R})^2$ | Cylinder: $(2.4048/\tilde{R})^2 + (\pi/\tilde{H})^2$ (optimal $\tilde{H}/\tilde{D} = 0.9237$)
- **1-Group Reflected Slab Transcendental Equation & Albedo:**
  $$D_c B_c \tan(B_c a_c) = D_r \kappa_r \coth(\kappa_r \tilde{b}), \qquad \delta = \frac{\pi}{2 B_c} - a_c, \qquad \beta = \frac{1 - 2 D_r\kappa_r \coth(\kappa_r \tilde{b})}{1 + 2 D_r\kappa_r \coth(\kappa_r \tilde{b})}$$
- **Two-Group Bare Eigenvalue:**
  $$k_{\text{eff}} = \frac{\nu\Sigma_{f1}}{D_1 B_g^2 + \Sigma_{R1}} + \frac{\Sigma_{1\to 2}}{D_1 B_g^2 + \Sigma_{R1}}\cdot\frac{\nu\Sigma_{f2}}{D_2 B_g^2 + \Sigma_{a2}}$$

---

## 4. Point Kinetics, Feedback, Xenon & Core Control (Ch. 10–15)

- **Six-Group Point Kinetics & Inhour Equation:**
  $$\frac{dn}{dt} = \frac{\rho - \beta}{\Lambda}n + \sum_{i=1}^6 \lambda_i C_i, \quad \frac{dC_i}{dt} = \frac{\beta_i}{\Lambda}n - \lambda_i C_i, \quad \rho(\omega) = \omega\Lambda + \sum_{i=1}^6\frac{\omega\beta_i}{\omega + \lambda_i}$$
- **Prompt Jump & SCRAM Asymptote:**
  $$\frac{n(0^+)}{n(0^-)} = \frac{\beta}{\beta - \rho}, \qquad T_{\text{SCRAM, min}} = -\frac{1}{\lambda_1} = -80.6\text{ s}$$
- **Doppler Feedback & Power Defect:**
  $$\alpha_F = -\frac{\beta_D \ln(1/p)}{2\sqrt{T_F}} < 0, \qquad \Delta\rho_{\text{PD}} \approx \alpha_F\Delta\bar{T}_F + \alpha_M\Delta\bar{T}_M$$
- **Xenon-135 Equilibrium & Shutdown Peak:**
  $$-\rho_{\text{Xe},\infty} = (\gamma_I + \gamma_X)\frac{\Sigma_f}{\Sigma_a}\frac{\phi_0}{\phi_0 + \phi_X}, \qquad \phi_X = \frac{\lambda_X}{\sigma_{aX}} = 7.89 \times 10^{12}\text{ n/cm}^2\text{s}$$
- **Control Rod S-Curve, $1/M$ Criticality & Multi-Batch Burnup:**
  $$\Delta\rho(z) = -\rho_{\text{tot}}\left[\frac{z}{H} - \frac{1}{2\pi}\sin\!\left(\frac{2\pi z}{H}\right)\right], \qquad \frac{1}{M} = 1 - k_{\text{eff}}, \qquad B_d(n) = \frac{2n}{n+1}B_1$$
