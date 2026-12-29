# 核反应堆物理核心公式速查手册

> **适用范围：** 覆盖第 01–18 章全课程推导与工程速算（对标谢仲生《核反应堆物理分析》· Lamarsh & Baratta · Duderstadt & Hamilton · Stacey · 哈尔滨工程大学核工程专业核心课）。

---

## 1. 基础核物理常数与常用工程换算

| 物理量 | 符号 | 标准数值 |
| :--- | :---: | :--- |
| 阿伏伽德罗常数 | $N_A$ | $6.02214076 \times 10^{23}\text{ mol}^{-1}$ |
| 原子质量单位能当量 | $1\text{ u}\cdot c^2$ | $931.4941\text{ MeV}$ |
| 玻尔兹曼常数 | $k_B$ | $8.617333 \times 10^{-5}\text{ eV/K}$ |
| 靶恩（微观截面单位） | $1\text{ b}$ | $10^{-24}\text{ cm}^2$ |
| 室温热中子基准（$293.6\text{ K}$） | $E_0,\; v_0$ | $0.0253\text{ eV},\; 2200\text{ m/s}$ |
| $^{235}\text{U}$ 单次裂变可回收能量 | $E_{\text{rec}}$ | $\approx 200\text{ MeV} = 3.204 \times 10^{-11}\text{ J}$ |
| 功率与裂变率换算 | $1\text{ W}$ | $3.121 \times 10^{10}\text{ 裂变/s}$（约 $1.05\text{ g }{}^{235}\text{U/MWd}$） |
| 反应性常用单位 | $1\text{ pcm},\; 1\,\text{\$}$ | $10^{-5}\,\Delta k/k,\quad \beta_{\text{eff}} \approx 650\text{ pcm}\;({}^{235}\text{U})$ |

---

## 2. 核结合能、放射性衰变、截面与中子慢化（第 01–04 章）

- **Bethe–Weizsäcker 液滴半经验质量公式（SEMF）：**
  $$B(A, Z) = a_v A - a_s A^{2/3} - a_c\frac{Z(Z-1)}{A^{1/3}} - a_a\frac{(A - 2Z)^2}{A} \pm \frac{a_p}{\sqrt{A}}$$
- **核反应 $Q$ 值与吸能反应实验室系阈能：**
  $$Q = (M_a + M_X - M_Y - M_b)c^2, \qquad T_{\text{th}} = (-Q)\left(1 + \frac{m_a}{M_X}\right)$$
- **贝特曼（Bateman）矩阵指数解与子核达峰/暂时平衡：**
  $$\mathbf{N}(t) = \exp(\mathbf{A} t)\mathbf{N}(0), \qquad t_{\max} = \frac{\ln(\lambda_2/\lambda_1)}{\lambda_2 - \lambda_1}, \qquad \frac{A_2}{A_1}\bigg|_{\text{eq}} = \frac{\lambda_2}{\lambda_2 - \lambda_1}$$
- **宏观截面、多普勒展宽宽度与麦克斯韦热平均截面：**
  $$\Sigma_x = N\sigma_x, \quad \lambda_t = \frac{1}{\Sigma_t}, \quad \Delta_D = \sqrt{\frac{4 E_0 k_B T}{A}}, \quad \bar{\sigma}_a(T) = \frac{\sqrt{\pi}}{2} g_a(T)\sigma_a(E_0)\sqrt{\frac{T_0}{T}}$$
- **弹性散射慢化与逃脱共振俘获几率：**
  $$\alpha = \left(\frac{A-1}{A+1}\right)^2, \quad \xi = 1 + \frac{\alpha}{1-\alpha}\ln\alpha \approx \frac{2}{A + 2/3}, \quad \phi(E) = \frac{S_0}{\xi\Sigma_s E}, \quad p = \exp\!\left(-\frac{N_F I_{\text{eff}}}{\bar{\xi}\Sigma_s}\right)$$

---

## 3. 中子扩散、几何/材料曲率与两群临界理论（第 05–09 章）

- **四因子与六因子公式：**
  $$k_\infty = \eta\, f\, p\, \epsilon, \qquad k_{\text{eff}} = k_\infty P_{\text{FNL}} P_{\text{TNL}} = \frac{k_\infty}{(1 + \tau_T B_g^2)(1 + L_T^2 B_g^2)}$$
- **斐克定律、传输截面、扩散长度与外推距离：**
  $$\mathbf{J} = -D\nabla\phi, \quad D = \frac{1}{3\Sigma_{\text{tr}}}, \quad \Sigma_{\text{tr}} = \Sigma_t - \frac{2}{3A}\Sigma_s, \quad L = \sqrt{\frac{D}{\Sigma_a}}, \quad d = 2.131\, D$$
- **裸均匀反应堆单群临界条件（$B_g^2 = B_m^2$）：**
  $$B_m^2 = \frac{\nu\Sigma_f - \Sigma_a}{D} = \frac{k_\infty - 1}{L^2}, \qquad k_{\text{eff}} = \frac{k_\infty}{1 + L^2 B_g^2}$$
  - 平板：$(\pi/\tilde{a})^2$ | 球体：$(\pi/\tilde{R})^2$ | 圆柱：$(2.4048/\tilde{R})^2 + (\pi/\tilde{H})^2$（最小体积最佳高径比 $\tilde{H}/\tilde{D} = 0.9237$）
- **单群带反射层平板临界超越方程、反射层节省与反照率：**
  $$D_c B_c \tan(B_c a_c) = D_r \kappa_r \coth(\kappa_r \tilde{b}), \qquad \delta = \frac{\pi}{2 B_c} - a_c, \qquad \beta = \frac{1 - 2 D_r\kappa_r \coth(\kappa_r \tilde{b})}{1 + 2 D_r\kappa_r \coth(\kappa_r \tilde{b})}$$
- **两群裸均匀反应堆精确本征值：**
  $$k_{\text{eff}} = \frac{\nu\Sigma_{f1}}{D_1 B_g^2 + \Sigma_{R1}} + \frac{\Sigma_{1\to 2}}{D_1 B_g^2 + \Sigma_{R1}}\cdot\frac{\nu\Sigma_{f2}}{D_2 B_g^2 + \Sigma_{a2}}$$

---

## 4. 点堆动力学、反应性反馈、氙中毒与堆芯控制（第 10–15 章）

- **六组缓发中子点堆动力学与倒时数方程：**
  $$\frac{dn}{dt} = \frac{\rho - \beta}{\Lambda}n + \sum_{i=1}^6 \lambda_i C_i, \quad \frac{dC_i}{dt} = \frac{\beta_i}{\Lambda}n - \lambda_i C_i, \quad \rho(\omega) = \omega\Lambda + \sum_{i=1}^6\frac{\omega\beta_i}{\omega + \lambda_i}$$
- **瞬发跳变近似与紧急停堆（SCRAM）最短衰减周期极限：**
  $$\frac{n(0^+)}{n(0^-)} = \frac{\beta}{\beta - \rho}, \qquad T_{\text{SCRAM, min}} = -\frac{1}{\lambda_1} = -80.6\text{ s}$$
- **多普勒燃料温度系数与功率亏损：**
  $$\alpha_F = -\frac{\beta_D \ln(1/p)}{2\sqrt{T_F}} < 0, \qquad \Delta\rho_{\text{PD}} \approx \alpha_F\Delta\bar{T}_F + \alpha_M\Delta\bar{T}_M$$
- **氙-135 平衡中毒与特征通量：**
  $$-\rho_{\text{Xe},\infty} = (\gamma_I + \gamma_X)\frac{\Sigma_f}{\Sigma_a}\frac{\phi_0}{\phi_0 + \phi_X}, \qquad \phi_X = \frac{\lambda_X}{\sigma_{aX}} = 7.89 \times 10^{12}\text{ n/cm}^2\text{s}$$
- **控制棒 S 形积分价值曲线、$1/M$ 外推临界与多分批换料燃耗增益：**
  $$\Delta\rho(z) = -\rho_{\text{tot}}\left[\frac{z}{H} - \frac{1}{2\pi}\sin\!\left(\frac{2\pi z}{H}\right)\right], \qquad \frac{1}{M} = 1 - k_{\text{eff}}, \qquad B_d(n) = \frac{2n}{n+1}B_1$$
