# 第九章 · 两群与多群中子扩散理论

> **模块：** 第二篇 · 扩散与临界理论 | **先修基础：** 第五至八章、线性代数  
> **核心教材：** 谢仲生《核反应堆物理分析》第 5 章；Lamarsh & Baratta Ch. 6；Duderstadt & Hamilton Ch. 7, 10；Stacey Ch. 3  
> **数值求解器：** [`solvers/diffusion_2g.py`](../solvers/diffusion_2g.py)（`solve_2g_1d`, `solve_2g_2d`, `analytical_bare_2g_keff`）

---

## 1. 物理直觉

由于中子截面在 $10\text{ MeV}$ 至 $0.001\text{ eV}$ 的能量区间内跨越数个数量级，单速模型无法反映轻水反应堆的两大本质物理特征：（1）快中子扩散距离长并主导 $^{238}\text{U}$ 共振俘获，热中子扩散距离短并主导 $^{235}\text{U}$ 裂变；（2）泄漏进入轻水反射层的快中子经热化在燃料边界外侧形成标志性的**热中子通量峰**。将能量划分为 $G$ 个离散能群——尤其是工程中应用最广泛的**两群扩散模型**（第 1 群：快/超热中子 $E > 0.625\text{ eV}$；第 2 群：热中子 $E \le 0.625\text{ eV}$）——即可准确刻画商用压水堆堆芯中子物理！

![一维两群带轻水反射层压水堆通量分布](../assets/figures/03-two-group-flux-profile.svg)

---

## 2. 耦合两群稳态本征值扩散方程

假设裂变中子全部诞生于快群（$\chi_1 = 1, \chi_2 = 0$）且忽略热群向快群的上散射（$\Sigma_{2\to 1} = 0$），耦合两群稳态扩散本征值方程组写作：

$$-\nabla \cdot (D_1 \nabla \phi_1) + \Sigma_{R1}\phi_1 = \frac{1}{k_{\text{eff}}}\left(\nu\Sigma_{f1}\phi_1 + \nu\Sigma_{f2}\phi_2\right)$$

$$-\nabla \cdot (D_2 \nabla \phi_2) + \Sigma_{a2}\phi_2 = \Sigma_{1\to 2}\phi_1$$

式中**快群移出截面**定义为 $\Sigma_{R1} = \Sigma_{a1} + \Sigma_{1\to 2}$。

### 裸均匀反应堆两群精确临界解
对裸均匀堆芯，$\nabla^2\phi_g = -B_g^2\phi_g$，微分方程组直接化为 $2 \times 2$ 代数本征值问题：

$$\begin{pmatrix} D_1 B_g^2 + \Sigma_{R1} & 0 \\ -\Sigma_{1\to 2} & D_2 B_g^2 + \Sigma_{a2} \end{pmatrix} \begin{pmatrix} \phi_1 \\ \phi_2 \end{pmatrix} = \frac{1}{k_{\text{eff}}} \begin{pmatrix} \nu\Sigma_{f1} & \nu\Sigma_{f2} \\ 0 & 0 \end{pmatrix} \begin{pmatrix} \phi_1 \\ \phi_2 \end{pmatrix}$$

求解可得快热通量比与严格有效增殖因数 $k_{\text{eff}}$：

$$\frac{\phi_1}{\phi_2} = \frac{D_2 B_g^2 + \Sigma_{a2}}{\Sigma_{1\to 2}}$$

$$\boxed{k_{\text{eff}} = \frac{\nu\Sigma_{f1}}{D_1 B_g^2 + \Sigma_{R1}} + \left(\frac{\Sigma_{1\to 2}}{D_1 B_g^2 + \Sigma_{R1}}\right)\left(\frac{\nu\Sigma_{f2}}{D_2 B_g^2 + \Sigma_{a2}}\right)}$$

这一解析式自然重现了六因子公式！引入快群扩散面积（费米年龄）$L_1^2 = D_1/\Sigma_{R1} = \tau_T$ 与热群扩散面积 $L_2^2 = D_2/\Sigma_{a2}$：
- 当 $\nu\Sigma_{f1} = 0$ 时，$k_\infty = \dfrac{\Sigma_{1\to 2}}{\Sigma_{R1}}\dfrac{\nu\Sigma_{f2}}{\Sigma_{a2}} = p \cdot (\eta f)$，且 $k_{\text{eff}} = \dfrac{k_\infty}{(1 + L_1^2 B_g^2)(1 + L_2^2 B_g^2)} = k_\infty P_{\text{FNL}} P_{\text{TNL}}$！

---

## 3. 有限差分离散与源迭代（幂迭代）算法

对于含分区富集燃料、控制棒与轻水反射层的非均匀一维/二维/三维堆芯，在网格中心 $(i, j)$ 上采用**调和平均界面扩散系数**离散漏失项：

$$D_{g, i+1/2} = \frac{2\, D_{g, i}\, D_{g, i+1}}{D_{g, i} + D_{g, i+1}}$$

将离散算子写成矩阵形式 $\mathbf{M}_1 \boldsymbol{\phi}_1 = \frac{1}{k}\mathbf{F}(\boldsymbol{\phi}_1, \boldsymbol{\phi}_2)$ 与 $\mathbf{M}_2 \boldsymbol{\phi}_2 = \mathbf{S}_{12}\boldsymbol{\phi}_1$，**源迭代（幂迭代）法**保证单调收敛至主本征对（基波正通量分布）$(k_{\text{eff}}, \boldsymbol{\phi}_1, \boldsymbol{\phi}_2)$：

1. 初始化 $\boldsymbol{\phi}_1^{(0)} = \mathbf{1},\; \boldsymbol{\phi}_2^{(0)} = \mathbf{1},\; k^{(0)} = 1$，裂变源 $\mathbf{Q}^{(0)} = \nu\Sigma_{f1}\boldsymbol{\phi}_1^{(0)} + \nu\Sigma_{f2}\boldsymbol{\phi}_2^{(0)}$。
2. 对外迭代步 $m = 1, 2, \dots$：
   - 求解快群线性方程组：$\mathbf{M}_1 \boldsymbol{\phi}_1^{(m)} = \frac{1}{k^{(m-1)}} \mathbf{Q}^{(m-1)}$
   - 求解热群线性方程组：$\mathbf{M}_2 \boldsymbol{\phi}_2^{(m)} = \mathbf{S}_{12} \boldsymbol{\phi}_1^{(m)}$
   - 更新裂变源：$\mathbf{Q}^{(m)} = \nu\Sigma_{f1}\boldsymbol{\phi}_1^{(m)} + \nu\Sigma_{f2}\boldsymbol{\phi}_2^{(m)}$
   - 更新本征值：$k^{(m)} = k^{(m-1)} \dfrac{\|\mathbf{Q}^{(m)}\|_1}{\|\mathbf{Q}^{(m-1)}\|_1}$
   - 归一化通量并检验收敛判据 $\max\!\left(\frac{|k^{(m)}-k^{(m-1)}|}{k^{(m)}},\; \|\boldsymbol{\phi}_2^{(m)} - \boldsymbol{\phi}_2^{(m-1)}\|_\infty\right) < \epsilon$。

外迭代收敛速度由**优势比（Dominance Ratio）** $\text{DR} = k_2 / k_1 < 1$ 决定（大尺寸堆芯 $\text{DR}$ 更接近 $1$，通常需结合切比雪夫加速或 Wielandt 位移加速）。

---

## 4. 一般 $G$ 群扩散方程

对一般 $G$ 群堆芯计算（压水堆常取 4–8 群，快中子堆常取 33–70 群）：

$$-\nabla\cdot(D_g\nabla\phi_g) + \Sigma_{r,g}\phi_g = \sum_{\substack{g'=1 \\ g'\neq g}}^{G} \Sigma_{s, g'\to g}\phi_{g'} + \frac{\chi_g}{k_{\text{eff}}}\sum_{g'=1}^{G} \nu\Sigma_{f,g'}\phi_{g'}, \qquad g = 1, \dots, G$$

---

## 5. 典型均匀化压水堆两群常数（`solvers/diffusion_2g.py`）

| 区域 | $D_1$ (cm) | $D_2$ (cm) | $\Sigma_{a1}$ ($\text{cm}^{-1}$) | $\Sigma_{1\to 2}$ ($\text{cm}^{-1}$) | $\Sigma_{a2}$ ($\text{cm}^{-1}$) | $\nu\Sigma_{f1}$ ($\text{cm}^{-1}$) | $\nu\Sigma_{f2}$ ($\text{cm}^{-1}$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 压水堆燃料（$3.2\%$，$600\text{ ppm B}$） | $1.430$ | $0.390$ | $0.0095$ | $0.0175$ | $0.0863$ | $0.0068$ | $0.1280$ |
| 压水堆插棒燃料（含 $\text{Ag–In–Cd}$） | $1.430$ | $0.390$ | $0.0123$ | $0.0175$ | $0.1123$ | $0.0068$ | $0.1280$ |
| 轻水反射层（$580\text{ K}$） | $1.550$ | $0.260$ | $0.0005$ | $0.0320$ | $0.0185$ | $0.0000$ | $0.0000$ |

---

## 6. 典型例题解析

### 例题 9.1 · 无限介质 $k_\infty$ 与快热通量比
**题目：** 采用上表未插棒压水堆燃料两群常数，计算无限介质增殖因数 $k_\infty$、快中子裂变贡献份额及无限介质快热通量比 $\phi_1 / \phi_2$。

**解：**
1. 快群移出截面：$\Sigma_{R1} = 0.0095 + 0.0175 = 0.0270\text{ cm}^{-1}$。
2. 快群与热群对 $k_\infty$ 的贡献：
   $$k_{\infty, 1} = \frac{\nu\Sigma_{f1}}{\Sigma_{R1}} = \frac{0.0068}{0.0270} = 0.2519$$
   $$k_{\infty, 2} = \frac{\Sigma_{1\to 2}}{\Sigma_{R1}}\frac{\nu\Sigma_{f2}}{\Sigma_{a2}} = \frac{0.0175}{0.0270}\times\frac{0.1280}{0.0863} = 0.64815 \times 1.4832 = 0.9613$$
   $$k_\infty = 0.2519 + 0.9613 = \mathbf{1.2132}$$
   *（可见在典型压水堆栅格中，约 $20.8\%$ 的裂变中子源自快/超热群裂变！）*
3. 无限介质快热通量比：
   $$\frac{\phi_1}{\phi_2} = \frac{\Sigma_{a2}}{\Sigma_{1\to 2}} = \frac{0.0863}{0.0175} = \mathbf{4.931}$$
   与图 3 一维带反射层全堆数值求解得到的堆芯中心通量比 $\phi_1(0)/\phi_2(0) = \mathbf{4.94}$ 高度一致！

### 例题 9.2 · 反射层反应性价值与功率展平（求解器基准）
**题目：** 对采用上述常数的 $140\text{ cm}$ 压水堆平板堆芯，利用 `solve_2g_1d`（$\Delta x = 0.5\text{ cm}$）分别计算裸堆与两侧加装 $25\text{ cm}$ 轻水反射层工况，得 $k_{\text{bare}} = 1.17954$、$k_{\text{refl}} = 1.18705$、$F_{q,\text{bare}} = 1.571$、$F_{q,\text{refl}} = 1.395$。定量分析反射层的反应性价值与展平效果。

**解：**
1. 反射层反应性价值：
   $$\Delta\rho = \left(\frac{1}{k_{\text{bare}}} - \frac{1}{k_{\text{refl}}}\right)\times 10^5 = \left(0.84779 - 0.84242\right)\times 10^5 = \mathbf{+536\text{ pcm}}$$
2. 功率峰因子压低幅度：
   轻水反射层将外泄快中子慢化为热中子并回流至外围燃料，显著抬升边缘功率并使径向功率峰因子降低 $\frac{1.571 - 1.395}{1.571} = \mathbf{11.2\%}$！读者可在**交互工作台标签 01（二维两群堆芯临界）**中实时切换轻水反射层与裸堆边界加以观察。
