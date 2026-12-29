# 第十章 · 点堆动力学、六组缓发中子与倒时数方程

> **模块：** 第三篇 · 动力学、反馈与燃料循环 | **先修基础：** 第二、九章、刚性常微分方程  
> **核心教材：** 谢仲生《核反应堆物理分析》第 8 章；Lamarsh & Baratta Ch. 7；Duderstadt & Hamilton Ch. 6；Stacey Ch. 5；Keepin (1965)  
> **数值求解器：** [`solvers/kinetics.py`](../solvers/kinetics.py)（`solve_point_kinetics`, `solve_inhour_roots`, `inhour_reactivity`）

---

## 1. 物理直觉

若全部裂变中子都在裂变瞬间发射（“瞬发中子”，压水堆中子代时间 $\Lambda \approx 5 \times 10^{-5}\text{ s}$），那么哪怕引入微小的 $+0.1\%$ 反应性（$\rho = +100\text{ pcm}$），堆芯功率在**短短 1 秒内**就会暴增 $e^{20} \approx 4.8 \times 10^8$ 倍——机械控制棒将完全来不及响应！使核反应堆能够安全平稳可控运行的关键，在于核物理中仅占 $0.65\%$ 却至关重要的**缓发中子**：它们由富中子裂变产物先驱核（如 $T_{1/2} = 55.6\text{ s}$ 的 $^{87}\text{Br}$ 与 $T_{1/2} = 24.5\text{ s}$ 的 $^{137}\text{I}$）在 $\beta^-$ 衰变后延迟数秒至近一分钟发射。正是这 $0.65\%$ 的缓发中子将有效中子平均寿命从 $50\,\mu\text{s}$ 拉长至 **$\approx 0.085\text{ s}$**——将反应堆功率瞬态响应放慢了 $1700$ 倍以上！

![六组缓发中子点堆动力学与倒时数色散关系](../assets/figures/04-inhour-and-kinetics.svg)

---

## 2. 六组缓发中子点堆动力学方程

将中子通量分离为固定空间形状函数 $\psi(\mathbf{r})$ 与随时间演化的幅值函数 $n(t)$，并将缓发中子先驱核归并为 Keepin 经典的 $6$ 组（$i = 1, \dots, 6$），即得**点堆动力学方程组（PRKE）**：

$$\frac{dn(t)}{dt} = \frac{\rho(t) - \beta_{\text{eff}}}{\Lambda}\, n(t) + \sum_{i=1}^{6} \lambda_i C_i(t) + S(t)$$

$$\frac{dC_i(t)}{dt} = \frac{\beta_i}{\Lambda}\, n(t) - \lambda_i C_i(t), \qquad i = 1, \dots, 6$$

核心物理量定义：
- **反应性：** $\rho \equiv \dfrac{k_{\text{eff}} - 1}{k_{\text{eff}}}$。常用工程单位：
  - **$1\text{ pcm}$**（皮西姆，十万分之一）$= 10^{-5}\,\Delta k/k$
  - **$1\text{ 美元（\$）}$** $= \beta_{\text{eff}}$（新装 $^{235}\text{U}$ 压水堆约 $650\text{ pcm}$；至寿期末因 $^{239}\text{Pu}$ 积累而降至约 $500\text{ pcm}$，因为 $\beta({}^{239}\text{Pu}) = 210\text{ pcm}$！）
- **中子代时间：** $\Lambda = \dfrac{\ell}{k_{\text{eff}}} \approx 5\times 10^{-5}\text{ s}$（热中子压水堆）或 $\sim 5\times 10^{-7}\text{ s}$（钠冷快堆）。
- **临界稳态初始条件**（$\rho = 0, S = 0$）：$C_i(0) = \dfrac{\beta_i}{\Lambda \lambda_i}\, n(0)$。

由于 $\beta_{\text{eff}}/\Lambda \approx 130\text{ s}^{-1}$ 而 $\lambda_1 = 0.0124\text{ s}^{-1}$（刚性比超过 $10^4$），显式格式（如 RK4）若步长大于 $\sim 10^{-3}\text{ s}$ 便会数值发散。本仓库求解器（`solvers/kinetics.py`）结合解析雅可比矩阵采用**隐式 Radau IIA** 刚性积分器求解！

---

## 3. 倒时数方程及其七个实根

对阶跃反应性 $\rho = \text{const}$（无外源 $S = 0$），代入指数模式 $n(t) = \sum_{k=0}^6 A_k e^{\omega_k t}$ 与 $C_i(t) = \sum_{k=0}^6 B_{ik} e^{\omega_k t}$，即得**倒时数（Inhour / Nordheim）方程**：

$$\boxed{\rho(\omega) = \omega \Lambda + \sum_{i=1}^{6} \frac{\omega\,\beta_i}{\omega + \lambda_i}}$$

对任意给定反应性 $\rho$，该七次有理方程恒有**七个互异实根**，与六个先驱核衰变极点严格交错排列：
$$\omega_0 > -\lambda_1 > \omega_1 > -\lambda_2 > \omega_2 > \dots > -\lambda_6 > \omega_6$$

过渡项衰减后，反应堆功率按主根对应的**渐近反应堆周期** $T = 1/\omega_0$ 指数演化：
1. **小反应性极限（$|\rho| \ll \beta_{\text{eff}}$）：** $|\omega_0| \ll \lambda_i$，故
   $$\rho \approx \omega_0\!\left(\Lambda + \sum_{i=1}^6 \frac{\beta_i}{\lambda_i}\right) = \omega_0\,\ell_{\text{eff}}, \qquad \ell_{\text{eff}} \approx \Lambda + \frac{\beta_{\text{eff}}}{\bar{\lambda}} \approx 0.085\text{ s}$$
2. **瞬发跳变近似（$\rho < \beta_{\text{eff}}$）：** 阶跃引入瞬间先驱核浓度来不及变化（$C_i(0^+) = C_i(0^-)$），瞬发中子在 $\sim 0.05\text{ s}$ 内迅速跃变至：
   $$\frac{n(0^+)}{n(0^-)} = \frac{\beta_{\text{eff}}}{\beta_{\text{eff}} - \rho} = \frac{1}{1 - \rho_\$}$$
3. **紧急停堆（SCRAM）负周期极限（$\rho \ll -\beta_{\text{eff}}$）：** 无论控制棒插入多深的负反应性（如 $-\$5$ 或 $-\$20$），主根始终严格大于 $-\lambda_1 = -0.0124\text{ s}^{-1}$！因此，功率在瞬发跌落至 $\frac{1}{1 + |\rho_\$|}$ 之后，其最终衰减周期绝不可能短于 **$T_{\min} = -1/\lambda_1 \approx -80.6\text{ s}$**（受限于最长寿的第 1 组先驱核 $^{87}\text{Br}$ 衰变！）。
4. **瞬发临界（$\rho \ge \beta_{\text{eff}}$，即 $\ge +\$1.00$）：** 链式反应仅靠瞬发中子即可自持增殖，逆周期激增为 $\omega_0 \approx (\rho - \beta_{\text{eff}})/\Lambda$——这是核反应堆正常运行中严格禁止逾越的安全红线！

---

## 4. Keepin (1965) 六组缓发中子常数（$^{235}\text{U}$ 热裂变）

| 组别 $i$ | 代表性先驱核 | 半衰期 $T_{1/2,i}$ (s) | 衰变常量 $\lambda_i$ ($\text{s}^{-1}$) | 相对份额 $a_i$ | 缓发份额 $\beta_i$（$\beta_{\text{eff}} = 0.00650$） |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1** | $^{87}\text{Br}$ | $55.72$ | $0.0124$ | $0.033$ | $0.000215$ |
| **2** | $^{137}\text{I}, {}^{88}\text{Br}$ | $22.72$ | $0.0305$ | $0.219$ | $0.001424$ |
| **3** | $^{89}\text{Br}, {}^{138}\text{I}$ | $6.22$ | $0.111$ | $0.196$ | $0.001274$ |
| **4** | $^{139}\text{I}, {}^{93}\text{Rb}$ | $2.30$ | $0.301$ | $0.395$ | $0.002568$ |
| **5** | $^{140}\text{I}, {}^{94}\text{Rb}$ | $0.61$ | $1.14$ | $0.115$ | $0.000748$ |
| **6** | $^{90}\text{Br}, {}^{95}\text{Rb}$ | $0.23$ | $3.01$ | $0.042$ | $0.000271$ |

---

## 5. 典型例题解析

### 例题 10.1 · $+\$0.50$ 阶跃反应性引入的瞬发跳变与渐近周期
**题目：** 处于临界稳态的 $^{235}\text{U}$ 压水堆（$\beta_{\text{eff}} = 0.00650$，$\Lambda = 50\,\mu\text{s}$）突然引入 $+\$0.50$（$+325\text{ pcm}$）阶跃反应性。求瞬发跳变比与严格六组倒时数方程给出的渐近周期，并与等效单组近似（$\bar{\lambda} = 0.0767\text{ s}^{-1}$）对比。

**解：**
1. 瞬发跳变比：
   $$\frac{n(0^+)}{n(0^-)} = \frac{1}{1 - 0.50} = \mathbf{2.000}$$
   功率在 $\sim 0.05\text{ s}$ 内即翻倍！
2. 等效单组近似：
   $$\omega_0 \approx \frac{\bar{\lambda}\,\rho}{\beta_{\text{eff}} - \rho} = \frac{0.0767 \times 0.50}{0.50} = 0.0767\text{ s}^{-1} \implies T_{\text{1g}} \approx 13.0\text{ s}$$
3. 严格六组倒时数主根（由 `solvers.solve_inhour_roots(0.5 * beta)` 求得）：
   $$\omega_0 = \mathbf{0.17351\text{ s}^{-1}} \implies T = \mathbf{5.76\text{ s}}$$
   *工程启示：* 在 $+\$0.50$ 较强正阶跃下，单组近似将功率增长率低估了一倍以上，因为较短寿命的第 3–5 组先驱核主导了中等反应性引入后的上升速率！

### 例题 10.2 · 紧急停堆瞬态（$-\$5.00$ 落棒）
**题目：** 满功率运行的压水堆触发紧急停堆（SCRAM），控制棒快速落入引入 $-\$5.00$（$-3250\text{ pcm}$）负反应性。估算停堆后 $0.5\text{ s}$ 与 $120\text{ s}$ 时的相对中子通量水平。

**解：**
1. 落棒后的瞬发跌落：
   $$\frac{n(0^+)}{n_0} = \frac{1}{1 - (-5.0)} = \frac{1}{6} = \mathbf{0.1667} \quad (\text{初始通量的 }16.7\%)$$
2. $-\$5.00$ 对应的严格六组倒时数主根为 $\omega_0 = -0.01232\text{ s}^{-1}$（$T = -81.20\text{ s}$）。
   停堆 $120\text{ s}$ 后，短寿命缓发组已基本衰减殆尽，由第 1 组先驱核主导的尾部给出 $n(120\text{ s})/n_0 \approx \mathbf{0.01\text{–}0.02}$（中子裂变功率已降至 $2\%$ 以下，但裂变产物放射性**衰变热**仍维持满功率的 $\sim 3\text{–}4\%$，决定停堆后的余热排出需求！）。
