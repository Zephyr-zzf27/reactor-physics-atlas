# 第七章 · 裸均匀反应堆：平板、球体、圆柱堆与几何曲率/材料曲率（$B_g^2 = B_m^2$）

> **模块：** 第二篇 · 扩散与临界理论 | **先修基础：** 第六章、本征值偏微分方程  
> **核心教材：** 谢仲生《核反应堆物理分析》第 4 章；Lamarsh & Baratta Ch. 6；Duderstadt & Hamilton Ch. 6；Stacey Ch. 3  
> **数值求解器：** [`solvers/buckling.py`](../solvers/buckling.py)（`geometric_buckling`, `critical_bare_geometry`, `critical_mass_kg`）

---

## 1. 物理直觉

为何一小块富集铀无法维持链式裂变反应，而同样成分、更大体积的铀块却能达到临界？其根源在于**裂变中子产生率与堆芯体积成正比**（$\propto R^3$），而**边界中子泄漏率与堆芯表面积成正比**（$\propto R^2$）。随着堆芯尺寸增大，比表面积不断减小，直至中子产生与“吸收 + 泄漏”精确抵消。在数学上，这一竞争关系由基波通量分布的空间弯曲程度——**曲率（Buckling）** $B^2 = -\nabla^2\phi / \phi$ 严格刻画！

---

## 2. 单群反应堆临界方程与曲率条件

在稳态均匀扩散方程中令裂变源项 $S = \frac{1}{k_{\text{eff}}}\nu\Sigma_f \phi$，得：

$$-D\nabla^2\phi + \Sigma_a \phi = \frac{1}{k_{\text{eff}}}\nu\Sigma_f \phi \implies \nabla^2\phi + B^2\phi = 0$$

在外推边界施加零通量条件（$\phi(\tilde{\mathbf{r}}_s) = 0$），该亥姆霍兹本征值问题存在离散本征谱；其中处处严格为正的**基波本征模**对应的最小本征值称为**几何曲率** $B_g^2$：

$$B_g^2 \equiv -\frac{\nabla^2 \phi_0}{\phi_0} \quad (\text{仅取决于堆芯几何形状与尺寸})$$

与此同时，仅由燃料介质核参数决定的量称为**材料曲率** $B_m^2$：

$$B_m^2 \equiv \frac{\nu\Sigma_f - \Sigma_a}{D} = \frac{k_\infty - 1}{L^2} \quad (\text{仅取决于介质宏观截面})$$

将 $\nabla^2\phi_0 = -B_g^2 \phi_0$ 代入扩散方程，即得**单群临界公式**：

$$k_{\text{eff}} = \frac{k_\infty}{1 + L^2 B_g^2} = \frac{1 + L^2 B_m^2}{1 + L^2 B_g^2}$$

因此，裸均匀反应堆**精确达到临界（$k_{\text{eff}} = 1$）的充分必要条件**是：

$$\boxed{B_g^2 = B_m^2}$$

- $B_g^2 > B_m^2$：堆芯尺寸**偏小**（泄漏过大 $\implies k_{\text{eff}} < 1$，次临界）。
- $B_g^2 < B_m^2$：堆芯尺寸**大于临界尺寸**（$k_{\text{eff}} > 1$，超临界）。

---

## 3. 典型裸堆几何构型与功率峰因子

下表所列尺寸均为**外推尺寸**（每个真空自由表面加上外推距离 $d = 2.131 D$）：

| 几何形状 | 基波通量分布 $\phi(\mathbf{r})$ | 几何曲率 $B_g^2$ | 最大/平均通量比 $\Omega = \phi_{\max}/\bar{\phi}$ | 最小临界体积 $V_{\min}$ |
| :--- | :--- | :---: | :---: | :---: |
| **无限大平板**（厚 $\tilde{a}$） | $\cos\!\left(\frac{\pi x}{\tilde{a}}\right)$ | $\left(\dfrac{\pi}{\tilde{a}}\right)^2$ | $\dfrac{\pi}{2} = 1.571$ | — |
| **球体**（半径 $\tilde{R}$） | $\dfrac{\sin(\pi r / \tilde{R})}{\pi r / \tilde{R}}$ | $\left(\dfrac{\pi}{\tilde{R}}\right)^2$ | $\dfrac{\pi^2}{3} = 3.290$ | $\dfrac{4\pi^4}{3 B_m^3} = \dfrac{129.88}{B_m^3}$ |
| **有限圆柱**（$\tilde{R}, \tilde{H}$） | $J_0\!\left(\frac{j_{0,1} r}{\tilde{R}}\right)\cos\!\left(\frac{\pi z}{\tilde{H}}\right)$ | $\left(\dfrac{j_{0,1}}{\tilde{R}}\right)^2 + \left(\dfrac{\pi}{\tilde{H}}\right)^2$ | $\dfrac{\pi}{2}\cdot\dfrac{j_{0,1}}{2 J_1(j_{0,1})} = 3.639$ | $\dfrac{3\sqrt{3}\pi^2 j_{0,1}^2}{2 B_m^3} = \dfrac{148.29}{B_m^3}$ |
| **长方体**（$\tilde{a}, \tilde{b}, \tilde{c}$） | $\cos\!\left(\frac{\pi x}{\tilde{a}}\right)\cos\!\left(\frac{\pi y}{\tilde{b}}\right)\cos\!\left(\frac{\pi z}{\tilde{c}}\right)$ | $\left(\dfrac{\pi}{\tilde{a}}\right)^2 + \left(\dfrac{\pi}{\tilde{b}}\right)^2 + \left(\dfrac{\pi}{\tilde{c}}\right)^2$ | $\left(\dfrac{\pi}{2}\right)^3 = 3.876$ | $\dfrac{3\sqrt{3}\pi^3}{B_m^3} = \dfrac{161.13}{B_m^3}$ |

式中 $j_{0,1} = 2.404826$ 为零阶第一类贝塞尔函数 $J_0(x)$ 的第一个正零点，且 $J_1(j_{0,1}) = 0.519147$。

### 最小体积圆柱堆的最佳高径比推导
在临界约束 $(j_{0,1}/\tilde{R})^2 + (\pi/\tilde{H})^2 = B_m^2$ 下极小化体积 $V = \pi \tilde{R}^2 \tilde{H}$：
解出 $\tilde{R}^2 = j_{0,1}^2 / [B_m^2 - (\pi/\tilde{H})^2]$ 并令 $dV/d\tilde{H} = 0$，得：

$$\left(\frac{\pi}{\tilde{H}}\right)^2 = \frac{1}{3}B_m^2, \qquad \left(\frac{j_{0,1}}{\tilde{R}}\right)^2 = \frac{2}{3}B_m^2 \implies \frac{\tilde{H}}{\tilde{D}} = \frac{\tilde{H}}{2\tilde{R}} = \frac{\pi}{\sqrt{2}\,j_{0,1}} \approx \mathbf{0.92374}$$

正因如此，商用压水堆压力容器内的活性区（例如华龙一号：活性区高度 $\approx 3.66\text{ m}$、等效直径 $\approx 3.16\text{ m}$）的高径比普遍维持在 $H/D \approx 1.0\text{–}1.2$ 附近！同时注意 `tests/test_solvers.py` 所验证的普适临界体积排序规律：
$$V_{\text{球体}} < V_{\text{最佳圆柱}} < V_{\text{立方体}} \quad (1.000 : 1.142 : 1.241)$$

---

## 4. 通量按堆芯热功率 $P$ 归一化

由于齐次本征值方程关于 $\phi$ 线性，通量绝对幅值必须由反应堆总热功率 $P$ 唯一标定：

$$P = E_{\text{rec}} \int_V \Sigma_f \phi(\mathbf{r})\,dV = E_{\text{rec}}\, \Sigma_f\, \bar{\phi}\, V \implies \phi_{\max} = \Omega \cdot \frac{P}{E_{\text{rec}}\,\Sigma_f\, V}$$

---

## 5. 典型例题解析

### 例题 7.1 · 临界半径与几何临界体积比较
**题目：** 某均匀反应堆介质的扩散系数 $D = 0.85\text{ cm}$、$\Sigma_a = 0.065\text{ cm}^{-1}$、$\nu\Sigma_f = 0.078\text{ cm}^{-1}$。求 $k_\infty$、$L$、材料曲率 $B_m^2$、临界球堆外推半径 $\tilde{R}$ 及最小体积临界圆柱堆尺寸 $(\tilde{R}_{\text{cyl}}, \tilde{H}_{\text{cyl}})$。

**解：**
1. 介质材料参数：
   $$k_\infty = \frac{0.078}{0.065} = 1.2000, \qquad L^2 = \frac{0.85}{0.065} = 13.077\text{ cm}^2 \;(L = 3.616\text{ cm})$$
   $$B_m^2 = \frac{0.078 - 0.065}{0.85} = 0.015294\text{ cm}^{-2} \implies B_m = 0.12367\text{ cm}^{-1}$$
2. 临界球堆：
   $$\tilde{R} = \frac{\pi}{B_m} = \frac{3.14159}{0.12367} = \mathbf{25.40\text{ cm}}, \qquad V_{\text{sph}} = \frac{4}{3}\pi (25.40)^3 = \mathbf{68{,}660\text{ cm}^3}$$
   物理半径：$R = \tilde{R} - 2.131 D = 25.40 - 1.81 = \mathbf{23.59\text{ cm}}$。
3. 最小体积圆柱堆：
   $$\tilde{R}_{\text{cyl}} = \frac{2.40483\sqrt{1.5}}{0.12367} = \mathbf{23.82\text{ cm}}, \qquad \tilde{H}_{\text{cyl}} = \frac{\pi\sqrt{3}}{0.12367} = \mathbf{44.00\text{ cm}}$$
   $$V_{\text{cyl}} = \pi (23.82)^2 (44.00) = \mathbf{78{,}392\text{ cm}^3} \;(= 1.142\, V_{\text{sph}})$$
   *（上述全部结果均由 `solvers/buckling.py` 验证至 12 位有效数字！）*

### 例题 7.2 · 圆柱堆芯的最大热中子通量
**题目：** 某裸均匀圆柱反应堆（$\tilde{R} = 150\text{ cm}$，$\tilde{H} = 350\text{ cm}$）在热功率 $P = 3000\text{ MW}_{\text{th}}$ 下运行，均匀化 $\Sigma_f = 0.052\text{ cm}^{-1}$，$E_{\text{rec}} = 3.204 \times 10^{-11}\text{ J/裂变}$。求平均与峰值中子通量。

**解：**
1. 堆芯体积：$V = \pi (150)^2 (350) = 2.474 \times 10^7\text{ cm}^3$。
2. 平均中子通量：
   $$\bar{\phi} = \frac{3.0 \times 10^9}{3.204\times 10^{-11} \times 0.052 \times 2.474\times 10^7} = \mathbf{7.28 \times 10^{13}\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}}$$
3. 堆芯中心峰值通量（$\Omega_{\text{cyl}} = 3.639$）：
   $$\phi_{\max} = 3.639 \times 7.28\times 10^{13} = \mathbf{2.65 \times 10^{14}\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}}$$
   *（在实际动力堆中，反射层与径向分区富集装载会将这一总功率峰因子从 $3.64$ 大幅压低至 $\lesssim 2.1$！）*
