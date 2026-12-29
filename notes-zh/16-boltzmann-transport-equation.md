# 第十六章 · 玻尔兹曼中子输运方程（$S_N$ 离散纵标法与 $P_N$ 球谐函数法）

> **模块：** 第四篇 · 堆芯设计与中子输运 | **先修基础：** 第六、九章、微分方程  
> **核心教材：** 谢仲生《核反应堆物理分析》（中子输运专题）；Duderstadt & Hamilton Ch. 4, 8；Stacey Ch. 8–9；Lewis & Miller（*Computational Methods of Neutron Transport*）  
> **数值求解器：** 将 [`solvers/diffusion_2g.py`](../solvers/diffusion_2g.py) 由 $P_1$ 扩散推广至角通量输运理论

---

## 1. 物理直觉

斐克定律与扩散理论在大尺寸、介质缓变的燃料区内表现优异，但在高精度反应堆物理分析最关键的区域却会严重失效：强吸收“黑体” $\text{B}_4\text{C}$ 控制棒叶片内部、薄层燃料–包壳–慢化剂栅元界面、深穿透生物辐射屏蔽层以及真空边界附近！每当中子角通量 $\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)$ 呈现强烈**各向异性**（沿特定方向 $\boldsymbol{\Omega}$ 显著定向穿流）时，就必须回归核工程最根本的第一性原理主控方程：**线性玻尔兹曼中子输运方程**。

---

## 2. 七维玻尔兹曼中子输运方程

定义**中子角通量** $\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t) = v\, n(\mathbf{r}, \boldsymbol{\Omega}, E, t)$（单位 $\text{n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}\cdot\text{sr}^{-1}\cdot\text{eV}^{-1}$），则标通量与中子净流矢量是其严格的零阶与一阶角矩：

$$\phi(\mathbf{r}, E, t) = \int_{4\pi} \psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)\,d\Omega, \qquad \mathbf{J}(\mathbf{r}, E, t) = \int_{4\pi} \boldsymbol{\Omega}\,\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)\,d\Omega$$

由于中子之间相互碰撞的概率可完全忽略（中子数密度 $\sim 10^9\text{ cm}^{-3}$ 远低于介质原子核密度 $\sim 10^{22}\text{ cm}^{-3}$），中子输运方程关于 $\psi$ **严格线性**：

$$\underbrace{\frac{1}{v}\frac{\partial\psi}{\partial t}}_{\text{时间变化率}} + \underbrace{\boldsymbol{\Omega}\cdot\nabla\psi}_{\text{空间迁移项}} + \underbrace{\Sigma_t(\mathbf{r}, E)\,\psi}_{\text{总碰撞移出项}} = \underbrace{\int_0^\infty dE'\int_{4\pi} d\Omega'\,\Sigma_s(\mathbf{r}, E'\to E, \boldsymbol{\Omega}'\cdot\boldsymbol{\Omega})\,\psi(\mathbf{r}, \boldsymbol{\Omega}', E', t)}_{\text{散射转入源项}}$$
$$+ \underbrace{\frac{\chi(E)}{4\pi k_{\text{eff}}}\int_0^\infty dE'\,\nu\Sigma_f(\mathbf{r}, E')\,\phi(\mathbf{r}, E', t)}_{\text{各向同性裂变源项}} + \underbrace{Q_{\text{ext}}(\mathbf{r}, \boldsymbol{\Omega}, E, t)}_{\text{外源项}}$$

凸域外边界 $\partial V$（外法向单位矢量 $\hat{\mathbf{n}}$）上的严格真空边界条件为：
$$\psi(\mathbf{r}_s, \boldsymbol{\Omega}, E, t) = 0 \qquad \forall\;\boldsymbol{\Omega}\cdot\hat{\mathbf{n}} < 0 \quad (\text{无入射中子！})$$

---

## 3. $P_N$ 球谐函数展开与扩散理论（$P_1$ 近似）的严格推导

在一维平板几何（方向余弦 $\mu = \cos\theta \in [-1, 1]$）中，将 $\psi(x, \mu)$ 按正交**勒让德多项式** $P_\ell(\mu)$ 展开：

$$\psi(x, \mu) = \sum_{\ell=0}^{N} \frac{2\ell + 1}{2}\,\phi_\ell(x)\,P_\ell(\mu)$$

前两阶展开系数恰好对应精确的宏观物理量：$\phi_0(x) = \phi(x)$（标通量）与 $\phi_1(x) = J(x)$（中子净流）！将一维输运方程向 $P_\ell(\mu)$ 投影，即得耦合 **$P_N$ 矩方程组**：

$$\frac{\ell + 1}{2\ell + 1}\frac{d\phi_{\ell+1}}{dx} + \frac{\ell}{2\ell + 1}\frac{d\phi_{\ell-1}}{dx} + \Sigma_{t,\ell}\phi_\ell = Q_\ell, \qquad \Sigma_{t,\ell} = \Sigma_t - \Sigma_{s,\ell}$$

在 $N = 1$ 处截断（令 $\phi_2 \equiv 0$，即**线性各向异性角通量近似** $\psi \approx \frac{1}{2}\phi + \frac{3}{2}\mu J$），立即导出两个方程：
- $\ell = 0$：$\dfrac{dJ}{dx} + \Sigma_a \phi = Q_0$ *（严格中子连续性方程！）*
- $\ell = 1$：$\dfrac{1}{3}\dfrac{d\phi}{dx} + (\Sigma_t - \bar{\mu}_0\Sigma_s)J = 0 \implies J = -\dfrac{1}{3\Sigma_{\text{tr}}}\dfrac{d\phi}{dx}$ *（斐克定律直接从 $P_1$ 近似自然涌现！）*

高阶 **$SP_3$（简化 $P_3$ 近似）** 以极低额外计算代价保留了 $\phi_2, \phi_3$，已广泛应用于现代压水堆三维全堆芯节块分析程序！

---

## 4. $S_N$ 离散纵标法、特征线法（MOC）与蒙特卡罗方法

| 确定论 / 随机论方法 | 核心离散思想 | 主要优势 | 局限性 | 代表性程序 |
| :--- | :--- | :--- | :--- | :--- |
| **$S_N$ 离散纵标法** | 在 $N$ 个高斯–勒让德离散角度 $\mu_m$ 与求积权重 $w_m$ 上求解：$\phi \approx \sum_m w_m \psi_m$ | 扫描速度快，一维/二维屏蔽与快堆精度极高 | 低散射多维空腔区存在**射线效应（Ray Effects）** | DENOVO, PARTISN, TORT |
| **特征线法（MOC）** | 沿稠密特征射线直接解析积分一维常微分方程 $\frac{d\psi}{ds} + \Sigma_t\psi = q$ | 精确处理任意复杂二维/三维栅元与燃料组件几何 | 三维全堆芯射线追踪内存开销大 | MPACT, CASMO, OpenMOC |
| **连续能量蒙特卡罗法** | 基于连续能量 ENDF 核数据库模拟数十亿中子随机游走历程 | 无几何或能群离散近似（“数值金标准”） | $1/\sqrt{N}$ 统计收敛较慢，小网格计数方差偏大 | OpenMC, MCNP, Serpent, RMC |

### 一维 $S_N$ 菱形差分（Diamond Difference）扫描格式
对于方向余弦 $\mu_m > 0$ 的离散纵标，在宽度为 $\Delta x_i$ 的网格 $i$ 上离散：
$$\mu_m \frac{\psi_{m, i+1/2} - \psi_{m, i-1/2}}{\Delta x_i} + \Sigma_{t, i}\psi_{m, i} = q_{m, i}, \qquad \psi_{m, i} = \frac{1}{2}(\psi_{m, i+1/2} + \psi_{m, i-1/2})$$
显式解出网格中心角通量与出射面角通量，对 $\mu_m > 0$ 从左向右顺风扫描，对 $\mu_m < 0$ 从右向左扫描：
$$\psi_{m, i} = \frac{q_{m,i} + \frac{2|\mu_m|}{\Delta x_i}\psi_{m, \text{in}}}{\Sigma_{t,i} + \frac{2|\mu_m|}{\Delta x_i}}, \qquad \psi_{m, \text{out}} = 2\psi_{m,i} - \psi_{m, \text{in}}$$

---

## 5. 典型例题解析

### 例题 16.1 · 精确 $S_2$ 求积组及其与 $P_1$ 扩散衰减尺度的等价性
**题目：** 写出一维平板几何 $S_2$ 高斯–勒让德求积节点与权重 $(\mu_m, w_m)$，并证明在纯吸收平板（$\Sigma_s = 0$）中 $S_2$ 预言的衰减长度为 $\lambda_{\text{eff}} = \frac{1}{\sqrt{3}\Sigma_t}$。

**解：**
1. 令二阶勒让德多项式 $P_2(\mu) = \frac{1}{2}(3\mu^2 - 1) = 0$，得 $S_2$ 求积组：
   $$\mu_1 = -\frac{1}{\sqrt{3}} \approx -0.57735, \quad \mu_2 = +\frac{1}{\sqrt{3}} \approx +0.57735, \qquad w_1 = w_2 = 1.0$$
2. 对纯吸收介质中正向运动中子（$\mu_2 = +1/\sqrt{3}$）：
   $$\frac{1}{\sqrt{3}}\frac{d\psi_2}{dx} + \Sigma_t\psi_2 = 0 \implies \psi_2(x) = \psi_2(0)\,e^{-\sqrt{3}\Sigma_t x}$$
   故衰减长度 $\lambda_{\text{eff}} = \dfrac{1}{\sqrt{3}\Sigma_t}$——与一维 $P_1$ 扩散长度 $L = \sqrt{D/\Sigma_t} = \sqrt{1/(3\Sigma_t^2)} = \dfrac{1}{\sqrt{3}\Sigma_t}$ 完全一致！

### 例题 16.2 · 菱形差分格式的正性条件
**题目：** 由无源（$q = 0$）一维 $S_N$ 菱形差分扫描公式 $\psi_{\text{out}} = 2\psi_i - \psi_{\text{in}}$，推导保证出射角通量严格非负（$\psi_{\text{out}} \ge 0$）的最大光学网格厚度 $\Sigma_t \Delta x$。

**解：**
令 $q = 0$，则 $\psi_i = \dfrac{2|\mu_m|/\Delta x}{\Sigma_t + 2|\mu_m|/\Delta x}\psi_{\text{in}}$，代入得：
$$\psi_{\text{out}} = \left(\frac{4|\mu_m|/\Delta x}{\Sigma_t + 2|\mu_m|/\Delta x} - 1\right)\psi_{\text{in}} = \frac{2|\mu_m| - \Sigma_t\Delta x}{2|\mu_m| + \Sigma_t\Delta x}\,\psi_{\text{in}} \ge 0 \iff \boxed{\Sigma_t \Delta x \le 2|\mu_m|}$$
若光学厚度过大的屏蔽网格违反 $\Sigma_t \Delta x \le 2|\mu_{\min}|$，菱形差分将出现非物理负通量振荡，必须启用负通量修正（Negative Flux Fix-up）或步进特征格式（Step Characteristics）！
