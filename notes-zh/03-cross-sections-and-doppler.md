# 第三章 · 中子截面、平均自由程、布赖特–维格纳共振与多普勒展宽

> **模块：** 第一篇 · 微观核物理基础 | **先修基础：** 第一、二章  
> **核心教材：** 谢仲生《核反应堆物理分析》第 1、2 章；Lamarsh & Baratta Ch. 3；Duderstadt & Hamilton Ch. 2；Stacey Ch. 1  
> **数值求解器：** [`solvers/nuclear_data.py`](../solvers/nuclear_data.py)

---

## 1. 物理直觉

中子不带电荷，能够无视库仑势垒自由穿过原子核外电子云，直抵半径仅约 $10^{-12}\text{ cm}$ 的原子核。然而，原子核对入射中子呈现的等效“靶面积”——即以**靶恩（barn）**（$1\text{ b} = 10^{-24}\text{ cm}^2$）量度的**微观截面** $\sigma(E)$——绝非其经典几何截面积 $\pi R^2 \approx 2\text{ b}$！由于中子的量子德布罗意波长（$\lambda_{\text{dB}} = h/p$）与复核共振能级效应，$\sigma(E)$ 的跨度超过**八个数量级**：从 $^{16}\text{O}$ 的热中子吸收截面 $0.0002\text{ b}$，一直飙升至 $^{135}\text{Xe}$ 的 $2.65 \times 10^6\text{ b}$！

---

## 2. 微观截面、宏观截面与中子反应率

设单能准直中子束强度 $I(x)$ 穿过核素原子数密度为 $N$（$\text{atoms/cm}^3$）的靶材：

$$\frac{dI}{dx} = -N\sigma_t\, I(x) \equiv -\Sigma_t\, I(x) \implies I(x) = I_0 e^{-\Sigma_t x}$$

- **宏观截面** $\Sigma_x = N \sigma_x$（$\text{cm}^{-1}$）：中子每飞行单位距离（$1\text{ cm}$）发生 $x \in \{s, \gamma, f, a, t\}$ 类核反应的概率。
- **原子数密度：** 对质量密度为 $\rho$（$\text{g/cm}^3$）、摩尔质量为 $M$ 的核素，有 $N = \dfrac{\rho N_A}{M}$。
- **平均自由程**（相邻两次碰撞间的平均飞行距离）：
  $$\lambda_t = \frac{1}{\Sigma_t} = \int_0^\infty x\,\Sigma_t e^{-\Sigma_t x}\,dx$$
- **体积反应率：** 在标通量密度 $\phi(\mathbf{r}, E) = n(\mathbf{r}, E)\,v(E)$（$\text{n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}$）中：
  $$R_x(\mathbf{r}) = \int_0^\infty \Sigma_x(\mathbf{r}, E)\,\phi(\mathbf{r}, E)\,dE$$

对于均匀混合物（如 $\text{UO}_2$ 燃料或含可溶硼酸 $\text{H}_3\text{BO}_3$ 的轻水），宏观截面满足线性叠加律：$\Sigma_x = \sum_i N_i \sigma_{x,i}$。

---

## 3. 截面的能量依赖：$1/v$ 律与单能级布赖特–维格纳共振公式

在反应堆中子能区（$10^{-3}\text{ eV}$ 至 $10\text{ MeV}$），吸收截面 $\sigma_a(E)$ 呈现三个鲜明区段：

1. **热能 $1/v$ 区（$E \lesssim 1\text{ eV}$）：** 低速中子在原子核附近逗留时间 $\Delta t \propto 1/v$，故吸收截面与中子速率成反比：
   $$\sigma_a(E) = \sigma_a(E_0)\sqrt{\frac{E_0}{E}}, \qquad E_0 = 0.0253\text{ eV} \;(v_0 = 2200\text{ m/s})$$
   *重要推论：* 在纯 $1/v$ 吸收体中，反应率 $R_a = N\sigma_a(v)\,n v = N\sigma_a(v_0)v_0\, n$ **仅取决于中子数密度 $n$**，与中子能谱形状完全无关！

2. **分辨共振区（$1\text{ eV} \lesssim E \lesssim 10\text{ keV}$）：** 当 $E + S_n$ 恰好匹配复核的某个准稳激发能级 $E_0$ 时出现尖锐共振峰，由**单能级布赖特–维格纳（Breit–Wigner）公式**描述：
   $$\sigma_\gamma(E) = \sigma_0 \frac{\Gamma_\gamma}{\Gamma} \sqrt{\frac{E_0}{E}} \frac{1}{1 + y^2}, \qquad y = \frac{2(E - E_0)}{\Gamma}$$
   其中 $\Gamma = \Gamma_n + \Gamma_\gamma + \Gamma_f$ 为总共振能级宽度（半高全宽，与复核寿命满足 $\tau = \hbar/\Gamma$），$\sigma_0 = 4\pi \bar{\lambda}_0^2 g_J \frac{\Gamma_n}{\Gamma}$ 为绝对零度下的共振峰顶截面（约化波长 $\bar{\lambda} = \lambda_{\text{dB}} / 2\pi$）。

3. **快中子连续区（$E \gtrsim 100\text{ keV}$）：** 各共振峰高度重叠并趋于平滑，总截面逼近阴影散射极限 $\sigma_t \to 2\pi(R + \bar{\lambda})^2$。

---

## 4. 靶核热运动与多普勒展宽（瞬发负反馈的物理起源）

在运行工况的 $\text{UO}_2$ 燃料中（$T_f \approx 900\text{–}1500\text{ K}$），$^{238}\text{U}$ 靶核并非静止，而是按麦克斯韦–玻尔兹曼分布剧烈热振动。将布赖特–维格纳线型对中子–靶核相对速度作热平均卷积后，洛伦兹线型 $(1+y^2)^{-1}$ 变为 **Voigt / 多普勒展宽函数** $\psi(\xi, x)$：

$$\sigma_\gamma(E, T) = \sigma_0 \frac{\Gamma_\gamma}{\Gamma} \sqrt{\frac{E_0}{E}}\,\psi(\xi, x)$$

$$\psi(\xi, x) = \frac{\xi}{2\sqrt{\pi}} \int_{-\infty}^{\infty} \frac{\exp\!\left[-\frac{1}{4}\xi^2(x - y)^2\right]}{1 + y^2}\,dy, \qquad \xi = \frac{\Gamma}{\Delta_D}, \quad \Delta_D = \sqrt{\frac{4 E_0 k_B T}{A}}$$

其中 $\Delta_D$ 为**多普勒宽度**。核心物理规律如下：
- 孤立共振曲线下的**积分面积** $\int \sigma_\gamma(E, T)\,dE$ 严格与温度 $T$ **无关（面积守恒）**；
- 然而随着温度 $T$ 升高，共振峰顶降低、两翼展宽。由于燃料棒内的自屏效应在峰顶处已将通量大幅压低（$\phi(E) \propto [\Sigma_t(E)]^{-1}$），峰降翼展反而削弱了自屏，**必然导致 $^{238}\text{U}$ 的有效共振吸收显著增大**！
- 由此赋予所有含 $^{238}\text{U}$ 的轻水堆一种瞬时响应、无需任何外部机械动作的固有安全保障——**负多普勒燃料温度系数（$\alpha_D < 0$）**（第十一章将做定量分析）。

---

## 5. 标准热中子（$0.0253\text{ eV}$）微观截面参考表

| 核素 | $\sigma_s$ (b) | $\sigma_\gamma$ (b) | $\sigma_f$ (b) | $\nu$ | $\eta = \nu \sigma_f / \sigma_a$ | 堆芯角色 |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| $^{1}\text{H}$ | $20.49$ | $0.3326$ | $0$ | — | — | 轻水慢化剂 |
| $^{2}\text{H}$ | $3.39$ | $0.000519$ | $0$ | — | — | 重水慢化剂（CANDU） |
| $^{10}\text{B}$ | $2.1$ | $3837\; (n,\alpha)$ | $0$ | — | — | 可溶硼酸与 $\text{B}_4\text{C}$ 控制棒 |
| $^{12}\text{C}$ | $4.74$ | $0.00353$ | $0$ | — | — | 石墨慢化剂（高温气冷堆） |
| $^{135}\text{Xe}$ | $4.3\times 10^5$ | $2.65 \times 10^6$ | $0$ | — | — | 最强裂变产物毒物 |
| $^{235}\text{U}$ | $15.0$ | $98.7$ | $585.1$ | $2.435$ | $2.083$ | 主易裂变核素 |
| $^{238}\text{U}$ | $9.36$ | $2.68$ | $0$（热能） | $2.82$（快能） | — | 可转换核素与共振吸收体 |
| $^{239}\text{Pu}$ | $7.8$ | $270.3$ | $747.4$ | $2.883$ | $2.117$ | 转换增殖易裂变核素 |

---

## 6. 典型例题解析

### 例题 3.1 · 压水堆一回路轻水的宏观截面与散射平均自由程
**题目：** 计算 $580\text{ K}$、$15.5\text{ MPa}$ 工况下轻水（$\rho = 0.712\text{ g/cm}^3$，$M_{\text{H}_2\text{O}} = 18.015\text{ g/mol}$）在 $E_0$ 处的热宏观吸收截面 $\Sigma_a$ 与自由氢近似下的散射平均自由程 $\lambda_s$。已知 $\sigma_{a,\text{H}} = 0.3326\text{ b}$、$\sigma_{s,\text{H}} = 20.49\text{ b}$（注：水分子束缚氢有效散射截面约 $49\text{ b}$）、$\sigma_{a,\text{O}} \approx 0.0002\text{ b}$、$\sigma_{s,\text{O}} = 3.76\text{ b}$。

**解：**
1. 水分子数密度：
   $$N_{\text{H}_2\text{O}} = \frac{0.712 \times 6.0221 \times 10^{23}}{18.015} = 2.380 \times 10^{22}\text{ 分子/cm}^3$$
   故 $N_{\text{H}} = 4.760 \times 10^{22}\text{ cm}^{-3}$，$N_{\text{O}} = 2.380 \times 10^{22}\text{ cm}^{-3}$。
2. $E_0 = 0.0253\text{ eV}$ 处的宏观吸收截面（若按 $580\text{ K}$ 麦克斯韦能谱热平均，需乘以 $\frac{\sqrt{\pi}}{2}\sqrt{293.6/580} = 0.630$）：
   $$\Sigma_a(E_0) = 4.760\times 10^{22}(0.3326\times 10^{-24}) + 2.380\times 10^{22}(2\times 10^{-28}) = \mathbf{0.01583\text{ cm}^{-1}}$$
   这一数值与本库 `water_reflector_2g()` 求解器中含微量硼与结构材料的 $\Sigma_{a2} \approx 0.0185\text{ cm}^{-1}$ 高度一致！
3. 散射平均自由程（自由氢近似）：
   $$\Sigma_s = 4.760\times 10^{22}(20.49\times 10^{-24}) + 2.380\times 10^{22}(3.76\times 10^{-24}) = 0.975 + 0.0895 = 1.065\text{ cm}^{-1}$$
   $$\lambda_s = \frac{1}{\Sigma_s} = \mathbf{0.939\text{ cm}}$$

### 例题 3.2 · $^{238}\text{U}$ 经典 $6.67\text{ eV}$ 共振峰的多普勒宽度
**题目：** 计算 $^{238}\text{U}$ 第一主共振峰（$E_0 = 6.674\text{ eV}$，自然宽度 $\Gamma = 0.0245\text{ eV}$）在冷态停堆（$300\text{ K}$）与满功率芯块中心（$1500\text{ K}$）处的多普勒宽度 $\Delta_D$。

**解：**
代入 $k_B = 8.6173 \times 10^{-5}\text{ eV/K}$ 与 $A = 238$：
- 在 $T = 300\text{ K}$ 时：
  $$\Delta_D(300\text{ K}) = \sqrt{\frac{4 \times 6.674 \times 8.6173\times 10^{-5} \times 300}{238}} = \sqrt{2.899 \times 10^{-3}} = \mathbf{0.0538\text{ eV}}$$
- 在 $T = 1500\text{ K}$ 时：
  $$\Delta_D(1500\text{ K}) = 0.0538 \times \sqrt{5} = \mathbf{0.1204\text{ eV}}$$
由于 $\Delta_D$ 已达自然量子宽度 $\Gamma = 0.0245\text{ eV}$ 的 $2\text{–}5$ 倍，动力堆中 $^{238}\text{U}$ 共振峰的实际形状几乎完全由靶核热多普勒运动主导！
