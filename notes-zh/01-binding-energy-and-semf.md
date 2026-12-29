# 第一章 · 核结合能、液滴半经验质量公式与核反应 Q 值

> **模块：** 第一篇 · 微观核物理基础 | **先修基础：** 近代物理、高等数学  
> **核心教材：** 谢仲生《核反应堆物理分析》第 1 章；Lamarsh & Baratta Ch. 2；Duderstadt & Hamilton Ch. 1–2；Stacey Ch. 1  
> **数值求解器：** [`solvers/nuclear_data.py`](../solvers/nuclear_data.py)（`semf_binding_energy`, `most_stable_z`）

---

## 1. 物理直觉

为何单个 $^{235}\text{U}$ 原子核发生裂变释放的能量约为 $200\text{ MeV}$——几乎是单个碳原子氧化燃烧化学能（约 $4\text{ eV}$）的 **5000 万倍**？其根本原因在于原子核内部两种基本相互作用的竞争：**短程吸引的强核力**（仅在约 $1\text{–}3\text{ fm}$ 范围内将邻近核子束缚在一起）与**长程排斥的库仑静电力**（作用于半径 $R \approx r_0 A^{1/3}$ 内的全部 $Z$ 个质子之间，其中 $r_0 \approx 1.25\text{ fm}$）。

由于核力具有饱和性（每个核子只与紧邻核子相互作用），核力吸引能随质量数 $A$ 线性增长，而库仑排斥能按 $Z(Z-1)/A^{1/3} \propto A^{5/3}$ 更快地增长。因此，**比结合能（每核子平均结合能）** $B/A$ 在轻核区陡峭上升（驱动放热的**核聚变**），在铁–镍区（$^{56}\text{Fe}, {}^{62}\text{Ni}$）达到极大值 $\approx 8.79\text{ MeV/核子}$，随后向重锕系核缓慢下降（$^{235}\text{U}$ 为 $7.59\text{ MeV/核子}$），从而使重核**裂变**释放巨大能量。

![核比结合能曲线与 Bethe-Weizsäcker 液滴模型对比](../assets/figures/01-semf-binding-energy.svg)

---

## 2. 质量亏损、结合能与中子分离能

对于质量数为 $A$、原子序数为 $Z$、中性原子质量为 $M({}^A_Z X)$（以原子质量单位 $\text{u}$ 计，$1\text{ u} \cdot c^2 = 931.4941\text{ MeV}$）的核素，使用中性氢原子质量（$m({}^1\text{H}) = 1.007825\text{ u}$）与自由中子质量（$m_n = 1.008665\text{ u}$）定义**质量亏损** $\Delta m$ 和总**结合能** $B(A, Z)$，可使核外电子质量严格抵消：

$$\Delta m = Z\,m({}^1\text{H}) + (A - Z)\,m_n - M({}^A_Z X)$$

$$B(A, Z) = \Delta m \cdot c^2 = \left[ Z\,m({}^1\text{H}) + N\,m_n - M({}^A_Z X) \right] c^2$$

**中子分离能（中子结合能）** $S_n$ 是理解为何 $^{235}\text{U}$ 属于热中子**易裂变核素（fissile）**而 $^{238}\text{U}$ 仅属快中子**可裂变核素（fissionable，阈能约 $1\text{ MeV}$）**的关键：它是原子核 $(A-1, Z)$ 吸收一个零动能中子形成复核 $(A, Z)^*$ 所获得的激发能：

$$S_n(A, Z) = B(A, Z) - B(A - 1, Z) = \left[ M({}^{A-1}_Z X) + m_n - M({}^A_Z X) \right] c^2$$

由于 $^{235}\text{U}$（偶 $Z=92$、奇 $N=143$）俘获中子后形成**偶–偶复核** $^{236}\text{U}^*$，对能项额外贡献结合能，使 $S_n({}^{236}\text{U}) \approx 6.55\text{ MeV} > E_f \approx 5.7\text{ MeV}$（裂变势垒），热中子即可直接诱发裂变；反之，$^{238}\text{U} + n \to {}^{239}\text{U}^*$ 形成偶–奇复核，其 $S_n({}^{239}\text{U}) \approx 4.81\text{ MeV} < E_f \approx 6.2\text{ MeV}$，必须入射动能至少约 $1.4\text{ MeV}$ 的快中子才能越过裂变势垒！

---

## 3. Bethe–Weizsäcker 液滴半经验质量公式（SEMF）

将原子核近似为不可压缩的带电费米液滴，可得五项 Bethe–Weizsäcker 半经验结合能公式：

$$B(A, Z) = \underbrace{a_v A}_{\text{体积能}} - \underbrace{a_s A^{2/3}}_{\text{表面能}} - \underbrace{a_c \frac{Z(Z-1)}{A^{1/3}}}_{\text{库仑能}} - \underbrace{a_a \frac{(A - 2Z)^2}{A}}_{\text{对称能}} + \underbrace{\delta(A, Z)}_{\text{对能}}$$

其中对能项反映同种核子自旋配对带来的额外稳定性：

$$\delta(A, Z) = \begin{cases} +a_p A^{-1/2}, & Z\text{ 偶、}N\text{ 偶（偶–偶核）} \\ 0, & A\text{ 奇（偶–奇或奇–偶核）} \\ -a_p A^{-1/2}, & Z\text{ 奇、}N\text{ 奇（奇–奇核）} \end{cases}$$

### $\beta$ 稳定线（稳定谷）
对于固定质量数 $A$ 的同量异位素链，原子质量 $M(A, Z) = Z m({}^1\text{H}) + (A - Z) m_n - B(A, Z)/c^2$ 是关于 $Z$ 的抛物线。令 $\partial M / \partial Z = 0$ 即可确定最稳定质子数 $Z^*(A)$：

$$Z^*(A) = \frac{A}{2} \cdot \frac{1 + \dfrac{(m_n - m_{\text{H}})c^2 + a_c A^{-1/3}}{4 a_a}}{1 + \dfrac{a_c}{4 a_a} A^{2/3}} \approx \frac{A}{2 + 0.0150\, A^{2/3}}$$

轻核区（$A < 40$）满足 $Z^* \approx A/2$（$N \approx Z$）；重核区（$A = 235$）因库仑排斥增强，稳定谷明显偏向富中子侧（$Z^* \approx 92$，$N/Z \approx 1.55$）。因此，重核裂变产生的中等质量碎片天然处于富中子态，必然经历连续 $\beta^-$ 衰变——这正是反应堆**缓发中子**与**停堆衰变热**的物理起源！

---

## 4. 核反应运动学与反应能 $Q$ 值

对于两体核反应 $a + X \to Y + b$，由相对论总能量守恒定义**核反应 $Q$ 值**：

$$Q = \left[ (M_a + M_X) - (M_Y + M_b) \right] c^2 = (T_Y + T_b) - (T_a + T_X) = \left( B_Y + B_b \right) - \left( B_a + B_X \right)$$

- **$Q > 0$（放能反应）：** 静质量净减少并转化为产物动能（如 $^{235}\text{U}$ 热裂变、D–T 核聚变）。
- **$Q < 0$（吸能反应）：** 为同时满足能量守恒与质心系动量守恒，入射粒子在实验室系中必须达到最低**阈能** $T_{\text{th}}$：

$$T_{\text{th}} = (-Q)\,\frac{M_a + M_X}{M_X} \approx (-Q)\left(1 + \frac{m_a}{M_X}\right)$$

---

## 5. 常用基础核物理常数与参考数据

| 参数 / 核素 | 符号 | 标准参考值 | 物理意义 |
| :--- | :---: | :---: | :--- |
| 原子质量单位能当量 | $1\text{ u}\cdot c^2$ | $931.4941\text{ MeV}$ | 质量–能量换算 |
| 中性 $^{1}\text{H}$ 原子质量 | $m({}^1\text{H})$ | $1.007825\text{ u}$ | 结合能计算基准 |
| 自由中子质量 | $m_n$ | $1.008665\text{ u}$ | 结合能计算基准 |
| 液滴公式体积 / 表面系数 | $a_v,\; a_s$ | $15.75,\; 17.80\text{ MeV}$ | 核力饱和性与表面核子配位亏缺 |
| 液滴公式库仑 / 对称 / 对能系数 | $a_c,\; a_a,\; a_p$ | $0.711,\; 23.70,\; 11.18\text{ MeV}$ | 静电排斥、泡利不相容、核子配对 |
| $^{56}\text{Fe}$ 比结合能 | $B/A$ | $8.7904\text{ MeV}$ | 核稳定曲线峰区 |
| $^{235}\text{U}$ 单次裂变可回收能量 | $E_{\text{rec}}$ | $\approx 200.0\text{ MeV}$ | $3.12 \times 10^{10}\text{ 裂变/J}$（$1\text{ W} \approx 3.12 \times 10^{10}\text{ 裂变/s}$） |

---

## 6. 典型例题解析

### 例题 1.1 · 由比结合能曲线估算裂变能量与华龙一号每日燃耗
**题目：** 已知 $^{235}\text{U}$ 比结合能约为 $7.59\text{ MeV}$，中等质量裂变碎片（$A \approx 117$）比结合能约为 $8.48\text{ MeV}$，估算单次 $^{235}\text{U}$ 裂变总放能；并按单次裂变可回收能量 $200\text{ MeV}$ 计算热功率 $3150\text{ MW}_{\text{th}}$ 的华龙一号机组每日发生裂变的 $^{235}\text{U}$ 质量。

**解：**
1. 总结合能增量：
   $$Q \approx 236 \times (8.48 - 7.59)\text{ MeV} \approx 210\text{ MeV}$$
   扣除反中微子（$\bar{\nu}_e$）带走的约 $10\text{ MeV}$ 不可回收能量，每次裂变堆芯沉积可回收能量 $E_{\text{rec}} \approx 200\text{ MeV} = 3.204 \times 10^{-11}\text{ J}$。
2. 热功率 $P = 3.15 \times 10^9\text{ W}$ 对应的总裂变率：
   $$\dot{F} = \frac{P}{E_{\text{rec}}} = \frac{3.15 \times 10^9\text{ J/s}}{3.204 \times 10^{-11}\text{ J/裂变}} = 9.83 \times 10^{19}\text{ 裂变/s}$$
3. 每日（$86{,}400\text{ s}$）裂变消耗的 $^{235}\text{U}$ 质量：
   $$m_{235} = \frac{\dot{F} \cdot 86400}{N_A} \cdot 235.04\text{ g/mol} = \frac{9.83 \times 10^{19} \times 86400}{6.022 \times 10^{23}} \times 235.04 \approx \mathbf{3.32\text{ kg/天}}$$
   *（若计入辐射俘获比 $\alpha = \sigma_\gamma / \sigma_f \approx 0.169$，$^{235}\text{U}$ 总消耗约为 $3.88\text{ kg/天}$，与工程经验值约 $1.05\text{ g/MWd}$ 裂变消耗高度吻合！）*

### 例题 1.2 · 液滴半经验公式验算 $^{56}_{26}\text{Fe}$ 比结合能
**题目：** 利用上表液滴公式系数计算 $^{56}_{26}\text{Fe}$ 的 $B/A$，并与 AME2020 实验值（$8.790\text{ MeV}$）对比。

**解：**
取 $A = 56$，$Z = 26$，$N = 30$（偶–偶核）：
- 体积项：$15.75 \times 56 = 882.00\text{ MeV}$
- 表面项：$-17.80 \times 56^{2/3} = -17.80 \times 14.637 = -260.54\text{ MeV}$
- 库仑项：$-0.711 \times \frac{26 \times 25}{56^{1/3}} = -0.711 \times \frac{650}{3.8259} = -120.80\text{ MeV}$
- 对称项：$-23.70 \times \frac{(56 - 52)^2}{56} = -23.70 \times \frac{16}{56} = -6.77\text{ MeV}$
- 对能项：$+11.18 / \sqrt{56} = +1.49\text{ MeV}$

求和得 $B = 495.38\text{ MeV}$，故 $B/A = 495.38 / 56 = \mathbf{8.846\text{ MeV/核子}}$（与实验值相对误差仅 $0.63\%$，由 `solvers.semf_binding_energy_per_nucleon(56, 26)` 直接验证）。

### 例题 1.3 · 压水堆一回路冷却剂 $^{16}\text{O}(n, p){}^{16}\text{N}$ 活化阈能
**题目：** 压水堆一回路中，高能快中子通过 $^{16}\text{O}(n, p){}^{16}\text{N}$（$Q = -9.64\text{ MeV}$）将冷却剂氧活化为释放 $6.13\text{ MeV}$ 高能 $\gamma$ 射线的 $^{16}\text{N}$（$T_{1/2} = 7.13\text{ s}$）。求该反应的实验室系中子阈能。

**解：**
$$T_{\text{th}} = (-Q)\left(1 + \frac{m_n}{M_{^{16}\text{O}}}\right) = 9.64 \times \left(1 + \frac{1.00866}{15.9949}\right) = 9.64 \times 1.0631 = \mathbf{10.25\text{ MeV}}$$
仅有 Watt 裂变谱极高能尾部（$E > 10.25\text{ MeV}$）的中子能触发此反应，但其产物却主导了满功率运行时一回路主管道的强 $\gamma$ 辐射剂量！
