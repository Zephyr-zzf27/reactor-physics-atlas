# 第六章 · 中子扩散理论、斐克定律与扩散长度 $L$

> **模块：** 第二篇 · 扩散与临界理论 | **先修基础：** 第五章、矢量微积分  
> **核心教材：** 谢仲生《核反应堆物理分析》第 3 章；Lamarsh & Baratta Ch. 5；Duderstadt & Hamilton Ch. 5；Stacey Ch. 3  
> **数值求解器：** [`solvers/buckling.py`](../solvers/buckling.py)（`MaterialProperties1G`）

---

## 1. 物理直觉

反应堆堆芯内的中子在宏观行为上颇似在背景介质中扩散的稀薄气体分子——通过随机游走从高通量区域向低通量区域净迁移——但与普通气体分子不同，中子还会被介质**吸收**、由核裂变**新生**或从堆芯边界**泄漏**。与其直接求解关于角通量 $\psi(\mathbf{r}, \boldsymbol{\Omega}, E, t)$ 的完整七维玻尔兹曼输运方程（第十六章），**中子扩散理论**通过对运动方向 $\boldsymbol{\Omega}$ 积分，并借助**斐克定律（Fick's Law）**将中子净流密度 $\mathbf{J}$ 与标通量梯度关联起来，从而将堆芯物理问题约化为优美的亥姆霍兹型椭圆偏微分方程！

---

## 2. 中子连续性方程与斐克定律

对任意微元体积 $dV$ 建立中子数守恒平衡，可直接写出严格的**单速中子连续性方程**：

$$\frac{1}{v}\frac{\partial \phi(\mathbf{r}, t)}{\partial t} = S(\mathbf{r}, t) - \Sigma_a(\mathbf{r})\,\phi(\mathbf{r}, t) - \nabla \cdot \mathbf{J}(\mathbf{r}, t)$$

式中 $\mathbf{J}(\mathbf{r}, t)$ 为**中子净流密度矢量**（单位 $\text{n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}$）。在满足以下三个假设条件下：（1）弱吸收介质（$\Sigma_a \ll \Sigma_s$）；（2）考察点远离局域强源、强吸收体或真空边界至少 $2\text{–}3\,\lambda_t$；（3）通量随时间缓慢变化，输运理论即可退化为**斐克定律**：

$$\mathbf{J}(\mathbf{r}) = -D(\mathbf{r})\,\nabla\phi(\mathbf{r}), \qquad D = \frac{1}{3\Sigma_{\text{tr}}} = \frac{1}{3(\Sigma_t - \bar{\mu}_0 \Sigma_s)}$$

式中 $\bar{\mu}_0 = \overline{\cos\theta_{\text{lab}}} = \dfrac{2}{3A}$ 为实验室系弹性散射角的平均余弦。由于轻氢核（$A = 1$）散射呈现显著的前向各向异性（$\bar{\mu}_0 = 2/3$），**宏观传输截面** $\Sigma_{\text{tr}} = \Sigma_t - \bar{\mu}_0\Sigma_s$ 远小于总截面 $\Sigma_t$，从而使扩散系数 $D$ 明显增大！

将斐克定律代入连续性方程，即得**单群中子扩散方程**：

$$\frac{1}{v}\frac{\partial\phi}{\partial t} - \nabla \cdot \left(D\nabla\phi\right) + \Sigma_a \phi = S$$

对于稳态均匀介质（$D = \text{const}$），方程简化为：

$$-\nabla^2 \phi(\mathbf{r}) + \frac{1}{L^2}\phi(\mathbf{r}) = \frac{S(\mathbf{r})}{D}, \qquad L \equiv \sqrt{\frac{D}{\Sigma_a}}$$

---

## 3. 扩散长度 $L$ 的物理意义

考虑无限均匀吸收介质中强度为 $S_0$（$\text{n/s}$）的各向同性点源。求解球对称扩散方程可得：

$$\phi(r) = \frac{S_0}{4\pi D r}\, e^{-r / L}$$

计算热中子从诞生位置到被吸收位置之间的**均方直线距离** $\overline{r^2}$：

$$\overline{r^2} = \frac{\int_0^\infty r^2 \Sigma_a \phi(r)\,4\pi r^2\,dr}{\int_0^\infty \Sigma_a \phi(r)\,4\pi r^2\,dr} = \frac{\int_0^\infty r^3 e^{-r/L}\,dr}{\int_0^\infty r e^{-r/L}\,dr} = \frac{6 L^4}{L^2} = \mathbf{6 L^2}$$

可见 **$L = \sqrt{\overline{r^2}/6}$** 直接刻画了热中子在被吸收前平均扩散漂移的空间尺度！在两群 / 年龄扩散理论框架下，中子从裂变诞生经减速到热吸收的总**徙动面积**为 $M^2 = L_T^2 + \tau_T$，对应的总均方直线距离为 $\overline{r^2}_{\text{total}} = 6 M^2$。

---

## 4. 扩散理论中的界面与边界条件

1. **介质界面连续性条件（区域 $A$ 与区域 $B$ 交界面）：**
   中子标通量与法向中子净流密度均严格连续：
   $$\phi_A(\mathbf{r}_s) = \phi_B(\mathbf{r}_s), \qquad -D_A\frac{\partial \phi_A}{\partial n}\bigg|_{\mathbf{r}_s} = -D_B\frac{\partial \phi_B}{\partial n}\bigg|_{\mathbf{r}_s}$$
   *（这正是 `solvers/diffusion_2g.py` 在网格界面采用调和平均扩散系数 $D_{i+1/2} = \frac{2 D_i D_{i+1}}{D_i + D_{i+1}}$ 的根本原因——它天然保证离散通量与净流的严格连续性！）*

2. **真空边界条件与外推距离 $d$：**
   在面向真空的自由表面上，入射分流为零 $J_- = \frac{\phi}{4} + \frac{D}{2}\frac{\partial\phi}{\partial n} = 0$，给出罗宾（Robin）边界条件 $\phi / (-\partial\phi/\partial n) = 2 D$。将通量沿表面斜率线性外推至零，得到位于物理边界外侧距离 $d$ 处的**外推边界**：
   $$d = \begin{cases} 2D = \frac{2}{3}\lambda_{\text{tr}}, & \text{扩散理论近似（Marshak 条件）} \\ 0.7104\,\lambda_{\text{tr}} = 2.131\, D, & \text{严格 Milne 输运理论解} \end{cases}$$

3. **对称 / 反射边界条件：** $\left.\dfrac{\partial \phi}{\partial n}\right|_{\mathbf{r}_s} = 0$（法向净流为零）。

---

## 5. 常用介质的热中子扩散参数（$20^\circ\text{C}$ 基准）

| 介质 | $D$ (cm) | $\Sigma_a$ ($\text{cm}^{-1}$) | 扩散长度 $L = \sqrt{D/\Sigma_a}$ (cm) | 费米年龄 $\tau_T$ ($\text{cm}^2$) | 徙动长度 $M = \sqrt{L^2 + \tau_T}$ (cm) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 轻水（$\text{H}_2\text{O}$） | $0.16$ | $0.0197$ | $2.85$ | $27$ | $5.9$ |
| 重水（$\text{D}_2\text{O}$） | $0.87$ | $2.9\times 10^{-5}$ | $173$ | $131$ | $173$ |
| 石墨（$\text{C}$，$1.60\text{ g/cm}^3$） | $0.84$ | $2.4\times 10^{-4}$ | $59$ | $368$ | $62$ |
| 铍（$\text{Be}$） | $0.50$ | $1.0\times 10^{-3}$ | $21$ | $102$ | $23$ |
| 热态压水堆堆芯（$\text{UO}_2 + \text{H}_2\text{O}$，$580\text{ K}$） | $0.39$ | $0.088$ | $2.11$ | $53$ | $7.6$ |

---

## 6. 典型例题解析

### 例题 6.1 · 无限大水介质中的平面各向同性源
**题目：** 位于大水箱内 $x = 0$ 处的无限大平面热中子源发射强度 $S_0 = 1.0 \times 10^8\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}$（水的 $D = 0.16\text{ cm}$，$L = 2.85\text{ cm}$）。推导通量分布 $\phi(x)$，并计算 $x = 10\text{ cm}$ 处的标通量。

**解：**
在 $x > 0$ 区域，$-D\phi'' + \Sigma_a\phi = 0 \implies \phi(x) = A e^{-x/L}$。由对称性，一半源中子向右流动（$J(0^+) = S_0 / 2$）：
$$-D \phi'(0^+) = \frac{D A}{L} = \frac{S_0}{2} \implies A = \frac{S_0 L}{2 D}$$
$$\phi(x) = \frac{S_0 L}{2 D} e^{-|x|/L}$$
在 $x = 10\text{ cm}$ 处：
$$\phi(10) = \frac{10^8 \times 2.85}{2 \times 0.16}\, e^{-10 / 2.85} = (8.906 \times 10^8) \times 0.02993 = \mathbf{2.67 \times 10^7\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}}$$

### 例题 6.2 · 反应堆级石墨的扩散系数与外推距离
**题目：** 反应堆级石墨的核密度 $N_C = 8.02 \times 10^{22}\text{ cm}^{-3}$，热中子散射截面 $\sigma_s = 4.74\text{ b}$，吸收截面 $\sigma_a = 0.00353\text{ b}$。求 $\bar{\mu}_0$、$\Sigma_{\text{tr}}$、扩散系数 $D$ 与 Milne 外推距离 $d$。

**解：**
1. 平均散射角余弦：$\bar{\mu}_0 = \dfrac{2}{3A} = \dfrac{2}{36} = 0.05556$。
2. 宏观截面：$\Sigma_s = 8.02\times 10^{22} \times 4.74\times 10^{-24} = 0.3801\text{ cm}^{-1}$，$\Sigma_a = 2.83\times 10^{-4}\text{ cm}^{-1}$。
3. 宏观传输截面：$\Sigma_{\text{tr}} = \Sigma_a + (1 - \bar{\mu}_0)\Sigma_s = 2.83\times 10^{-4} + 0.94444 \times 0.3801 = \mathbf{0.3593\text{ cm}^{-1}}$。
4. 扩散系数与外推距离：$D = \dfrac{1}{3\Sigma_{\text{tr}}} = \mathbf{0.9278\text{ cm}}$，$d = 2.131\, D = \mathbf{1.977\text{ cm}}$。
