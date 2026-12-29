# 第二章 · 放射性衰变规律、贝特曼方程与长期/暂时平衡

> **模块：** 第一篇 · 微观核物理基础 | **先修基础：** 第一章、线性常微分方程  
> **核心教材：** 谢仲生《核反应堆物理分析》第 1、7 章；Lamarsh & Baratta Ch. 2；Stacey Ch. 1；Duderstadt & Hamilton Ch. 2  
> **数值求解器：** [`solvers/bateman.py`](../solvers/bateman.py)（`solve_bateman_matrix`, `equilibrium_analysis`）

---

## 1. 物理直觉

放射性衰变是一种无记忆的泊松量子隧穿或弱相互作用过程：每一个不稳定原子核在单位时间内的瞬时衰变概率 $\lambda$（**衰变常量**，$\text{s}^{-1}$）完全相同，与核素的已存在年龄、化学结合态以及反应堆温度均无关。在核反应堆中，衰变很少止步于单一跃迁——裂变产物与超铀锕系核素往往沿着多级串联及分支衰变链级联演化（如 $^{135}\text{Te} \to {}^{135}\text{I} \to {}^{135}\text{Xe} \to {}^{135}\text{Cs}$ 或 $^{238}\text{U}(n,\gamma){}^{239}\text{U} \to {}^{239}\text{Np} \to {}^{239}\text{Pu}$），其严格动力学规律由**贝特曼（Bateman）方程**描述。

![长期平衡与暂时放射性衰变平衡演化曲线](../assets/figures/02-bateman-equilibrium.svg)

---

## 2. 单核素指数衰变与放射性活度单位

对于衰变常量为 $\lambda$ 的 $N(t)$ 个放射性核素：

$$\frac{dN}{dt} = -\lambda N(t) \implies N(t) = N_0 e^{-\lambda t}$$

核心时间尺度与放射性活度 $A(t) \equiv \lambda N(t)$：
- **半衰期：** $T_{1/2} = \dfrac{\ln 2}{\lambda} \approx \dfrac{0.69315}{\lambda}$
- **平均寿命：** $\tau = \dfrac{1}{\lambda} = \dfrac{T_{1/2}}{\ln 2} \approx 1.4427\, T_{1/2}$
- **国际单位制活度：** $1\text{ Bq} = 1\text{ 次衰变/s}$；传统居里单位：$1\text{ Ci} = 3.7 \times 10^{10}\text{ Bq}$

若该核素同时以恒定速率 $R$ 产生（例如中子活化 $R = \Sigma_a \phi$）：

$$\frac{dN}{dt} = R - \lambda N \implies N(t) = N_0 e^{-\lambda t} + \frac{R}{\lambda}\left(1 - e^{-\lambda t}\right)$$

当辐照时间 $t \gg T_{1/2}$ 时，活度趋于**饱和值** $A_\infty = \lambda N_\infty = R$。

---

## 3. 一般贝特曼方程与矩阵指数求解法

对于 $n$ 级线性衰变链 $1 \xrightarrow{\lambda_1} 2 \xrightarrow{\lambda_2} \dots \xrightarrow{\lambda_{n-1}} n$：

$$\frac{dN_1}{dt} = -\lambda_1 N_1, \qquad \frac{dN_k}{dt} = \lambda_{k-1} N_{k-1} - \lambda_k N_k \quad (k = 2, \dots, n)$$

从纯母核初始条件 $N_1(0) = N_{1,0}$、$N_k(0) = 0\ (k \ge 2)$ 且各 $\lambda_i$ 互异出发，Harry Bateman（1910）导出解析解：

$$N_n(t) = N_{1,0} \left(\prod_{j=1}^{n-1} \lambda_j\right) \sum_{i=1}^{n} \frac{e^{-\lambda_i t}}{\displaystyle\prod_{\substack{j=1 \\ j \neq i}}^{n} (\lambda_j - \lambda_i)}$$

### 现代数值方法：矩阵指数法
对于含分支比 $b_{i\to j}$ 或存在近似重根（$\lambda_i \approx \lambda_j$）的复杂锕系与裂变产物燃耗链，经典贝特曼求和公式极易出现严重的浮点大数相消误差。将核素数密度排成列向量 $\mathbf{N}(t) = [N_1, \dots, N_K]^T$，方程化为线性常微分方程组：

$$\frac{d\mathbf{N}}{dt} = \mathbf{A}\,\mathbf{N}(t), \qquad A_{ii} = -\lambda_i, \quad A_{ji} = b_{i\to j}\lambda_i \;(j \neq i)$$

对于**任意**初始向量 $\mathbf{N}(0)$ 与任意分支拓扑，其严格解均可统一写为**矩阵指数**：

$$\mathbf{N}(t) = \exp(\mathbf{A} t)\,\mathbf{N}(0)$$

`solvers/bateman.py` 通过 Padé 缩放平方法（`scipy.linalg.expm`）实现高精度、无奇点求解。

---

## 4. 两核素级联与三种放射性平衡机制

对于 $1 \to 2$ 且 $N_2(0) = 0$ 的两级衰变：

$$N_2(t) = \frac{\lambda_1}{\lambda_2 - \lambda_1} N_{1,0} \left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right), \qquad A_2(t) = \frac{\lambda_2}{\lambda_2 - \lambda_1} A_1(0)\left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right)$$

令 $dA_2/dt = 0$，即得**子核活度达到极大值的精确时刻**：

$$t_{\max} = \frac{\ln(\lambda_2 / \lambda_1)}{\lambda_2 - \lambda_1}$$

这里蕴含一条优美的普适几何恒等式：在 $t = t_{\max}$ 处满足 $dN_2/dt = \lambda_1 N_1 - \lambda_2 N_2 = A_1 - A_2 = 0$，因此**子核活度曲线必然在其峰值处精确穿过母核活度曲线**：$A_2(t_{\max}) = A_1(t_{\max})$！

| 平衡类型 | 判据条件 | 渐近活度比 $A_2(t)/A_1(t)$（$t \gg \tau_2$） | 经典核工程实例 |
| :--- | :---: | :---: | :--- |
| **长期平衡（Secular）** | $\lambda_1 \ll \lambda_2$（$T_{1/2,1} \gg T_{1/2,2}$） | $\dfrac{\lambda_2}{\lambda_2 - \lambda_1} \approx 1.000$ | $^{90}\text{Sr}\ (28.8\text{ y}) \to {}^{90}\text{Y}\ (64.0\text{ h})$ |
| **暂时平衡（Transient）** | $\lambda_1 < \lambda_2$（$T_{1/2,1} > T_{1/2,2}$） | $\dfrac{\lambda_2}{\lambda_2 - \lambda_1} > 1$（常数） | $^{99}\text{Mo}\ (66.0\text{ h}) \to {}^{99m}\text{Tc}\ (6.01\text{ h})$ |
| **无平衡** | $\lambda_1 > \lambda_2$（$T_{1/2,1} < T_{1/2,2}$） | 发散；后期由子核按 $\lambda_2$ 独立衰变 | $^{135}\text{I}\ (6.57\text{ h}) \to {}^{135}\text{Xe}\ (9.14\text{ h})$ |

---

## 5. 反应堆物理核心核素衰变常量参考表

| 核素 | 半衰期 $T_{1/2}$ | 衰变常量 $\lambda\ (\text{s}^{-1})$ | 工程物理意义 |
| :--- | :---: | :---: | :--- |
| $^{16}\text{N}$ | $7.13\text{ s}$ | $9.72 \times 10^{-2}$ | 一回路 $6.13\text{ MeV}$ 强 $\gamma$ 辐射屏蔽源项 |
| $^{239}\text{Np}$ | $2.356\text{ d}$ | $3.405 \times 10^{-6}$ | 停堆后衰变为 $^{239}\text{Pu}$ 引起的正反应性回升 |
| $^{135}\text{I}$ | $6.57\text{ h}$ | $2.93 \times 10^{-5}$ | 停堆 $^{135}\text{Xe}$ 碘坑峰值的直接母核 |
| $^{135}\text{Xe}$ | $9.14\text{ h}$ | $2.11 \times 10^{-5}$ | 热堆最主要裂变产物毒物（$\sigma_a = 2.65\text{ Mb}$） |
| $^{137}\text{Cs}$ | $30.17\text{ y}$ | $7.28 \times 10^{-10}$ | 乏燃料中期 $\gamma$ 剂量与燃耗监测基准核素 |
| $^{239}\text{Pu}$ | $24{,}110\text{ y}$ | $9.11 \times 10^{-13}$ | 转换增殖的易裂变核素与长期放射性毒性来源 |

---

## 6. 典型例题解析

### 例题 2.1 · $^{140}\text{Ba} \to {}^{140}\text{La}$ 暂时平衡峰值时间与渐近活度比
**题目：** 新分离的纯 $^{140}\text{Ba}$（$T_{1/2,1} = 12.75\text{ d}$）衰变为 $^{140}\text{La}$（$T_{1/2,2} = 1.678\text{ d}$）。判定其放射性平衡类型，并计算 $^{140}\text{La}$ 活度达峰时间 $t_{\max}$ 及渐近活度比 $A_{\text{La}}/A_{\text{Ba}}$。

**解：**
1. 计算衰变常量：
   $$\lambda_1 = \frac{\ln 2}{12.75} = 0.05436\text{ d}^{-1}, \qquad \lambda_2 = \frac{\ln 2}{1.678} = 0.41308\text{ d}^{-1}$$
   由于 $\lambda_2 / \lambda_1 = 7.60 \in (1, 100)$，该核素对达到**暂时平衡**。
2. $^{140}\text{La}$ 活度极大值时刻：
   $$t_{\max} = \frac{\ln(0.41308 / 0.05436)}{0.41308 - 0.05436} = \frac{2.028}{0.3587} = \mathbf{5.65\text{ 天}}$$
3. 渐近活度比：
   $$\lim_{t \to \infty} \frac{A_2(t)}{A_1(t)} = \frac{\lambda_2}{\lambda_2 - \lambda_1} = \frac{0.41308}{0.35872} = \mathbf{1.152}$$

### 例题 2.2 · 停堆后 $^{239}\text{Np} \to {}^{239}\text{Pu}$ 的反应性增量评估
**题目：** 压水堆稳态运行时，$^{239}\text{Np}$（$T_{1/2} = 2.356\text{ d}$）处于饱和平衡浓度 $N_{\text{Np}}(0) = 1.2 \times 10^{18}\text{ atoms/cm}^3$。求停堆 5 天后已衰变为易裂变 $^{239}\text{Pu}$ 的比例。

**解：**
由于 $^{239}\text{Pu}$ 在 5 天内几乎不衰变（$\lambda_{\text{Pu}} t \approx 4 \times 10^{-7}$）：
$$f_{\text{Pu}}(5\text{ d}) = 1 - e^{-\lambda_{\text{Np}} t} = 1 - 2^{-5 / 2.356} = 1 - 0.2297 = \mathbf{77.03\%}$$
即停堆 5 天内将净增 $9.24 \times 10^{17}\text{ atoms/cm}^3$ 的 $^{239}\text{Pu}$，引入不可忽视的正反应性，冷停堆硼酸浓度设计必须对此留足停堆深度裕度！
