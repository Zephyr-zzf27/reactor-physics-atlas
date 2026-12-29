# 第十一章 · 反应性反馈：燃料多普勒效应与慢化剂温度/空泡系数

> **模块：** 第三篇 · 动力学、反馈与燃料循环 | **先修基础：** 第三、五、十章  
> **核心教材：** 谢仲生《核反应堆物理分析》第 9 章；Lamarsh & Baratta Ch. 7；Duderstadt & Hamilton Ch. 14；Stacey Ch. 5–6  
> **数值求解器：** [`solvers/kinetics.py`](../solvers/kinetics.py)（含时反应性反馈 $\rho(t)$ 接口）

---

## 1. 物理直觉

任何机械控制棒系统的动作速度都不足以独立遏制突发的弹棒事故——核反应堆的固有安全首先依赖于**自动抑制功率跃升的物理规律**。当堆芯功率升高时，燃料温度在毫秒量级瞬时攀升，冷却剂温度与空泡份额随后在秒级上升。在合理设计的轻水堆中，这两类物理效应均自动引入强烈的**负反应性**（$\alpha_F < 0$ 且 $\alpha_M < 0$），构成天然的自稳恒温机制：若汽轮机负荷增大抽取更多蒸汽，一回路冷却剂略微降温，堆芯便自动引入正反应性并平稳提高裂变功率以跟随外部负荷！

---

## 2. 温度、空泡与功率反应性系数

反应性关于状态变量 $x$（燃料温度 $T_F$、慢化剂温度 $T_M$、蒸汽空泡份额 $\alpha_v$ 或堆芯功率 $P$）的**反应性系数**定义为：

$$\alpha_x \equiv \frac{\partial \rho}{\partial x} = \frac{1}{k^2}\frac{\partial k}{\partial x} \approx \frac{1}{k}\frac{\partial k}{\partial x} \quad (\text{常用单位：}\text{pcm/K}\text{ 或 }\text{pcm/\% 空泡})$$

对六因子公式 $k_{\text{eff}} = \epsilon p f \eta P_{\text{FNL}} P_{\text{TNL}}$ 取对数偏导，即可将任意温度系数清晰分解为各物理通道的贡献：

$$\alpha_T = \frac{1}{\epsilon}\frac{\partial\epsilon}{\partial T} + \frac{1}{p}\frac{\partial p}{\partial T} + \frac{1}{f}\frac{\partial f}{\partial T} + \frac{1}{\eta}\frac{\partial\eta}{\partial T} + \frac{1}{P_{\text{NL}}}\frac{\partial P_{\text{NL}}}{\partial T}$$

---

## 3. 瞬发燃料温度系数（多普勒系数 $\alpha_F$）

由于裂变能量直接沉积在 $\text{UO}_2$ 燃料芯块内部，燃料温度 $T_F$ 具有**瞬发响应**特性（时间常数 $\tau \sim 10^{-3}\text{ s}$）。$^{238}\text{U}$ 升温引发共振俘获峰的**多普勒展宽**（第三章），使有效共振积分按经验关系增大：

$$I_{\text{eff}}(T_F) = I_{\text{eff}}(T_0)\left[1 + \beta_D\left(\sqrt{T_F} - \sqrt{T_0}\right)\right]$$

由逃脱共振俘获几率 $p = \exp\!\left(-\frac{N_F I_{\text{eff}}}{\bar{\xi}\Sigma_s}\right)$，对 $T_F$ 求对数导数即得著名的 $T_F^{-1/2}$ **多普勒温度系数公式**：

$$\boxed{\alpha_F = \frac{1}{p}\frac{\partial p}{\partial T_F} = -\frac{\beta_D \ln(1/p)}{2\sqrt{T_F}} \propto -\frac{1}{\sqrt{T_F}} < 0}$$

- 压水堆典型数值：**$\alpha_F \approx -2.0\text{ 至 }-3.5\text{ pcm/K}$**（低温时绝对值更大，在含 $^{238}\text{U}$ 的堆芯中恒严格为负！）。
- **Nordheim–Fuchs 瞬发功率脉冲自熄灭模型：** 即使在无散热的假设性超瞬发临界阶跃 $\rho_0 > \beta_{\text{eff}}$ 事故下，燃料绝热温升 $dT_F/dt = P(t)/C_F$ 也会推动 $\rho(t) = \rho_0 - |\alpha_F|(T_F - T_0)$ 迅速跌破瞬发临界并使功率脉冲对称熄灭，总释放脉冲能量为：
  $$E_{\text{pulse}} = \frac{2 C_F (\rho_0 - \beta_{\text{eff}})}{|\alpha_F|}$$

---

## 4. 慢化剂温度系数（$\alpha_M$）与可溶硼浓度上限

当 $15.5\text{ MPa}$ 定压轻水升温时，热膨胀导致水密度 $\rho_{\text{H}_2\text{O}}(T_M)$ 显著下降（$580\text{ K}$ 下 $\frac{1}{\rho}\frac{\partial\rho}{\partial T} \approx -0.0025\text{ K}^{-1}$），诱发三个相互竞争的通道：
1. **逃脱共振俘获几率 $p$ 下降（负效应）：** 欠慢化栅格中单位体积氢核数减少，慢化减弱 $\implies {}^{238}\text{U}$ 共振吸收增强。
2. **中子泄漏增大（$P_{\text{NL}}$ 下降，负效应）：** 水密度降低使 $L_1$ 与 $L_2$ 变长，边界泄漏增加。
3. **热中子利用系数 $f$ 上升（高硼浓度时呈正效应！）：** 水体热膨胀排出水的同时也将**溶解在其中的硼酸（$^{10}\text{B}$）**一并排出堆芯！

**关键运行安全限值：** 在循环寿期初（BOC），若一回路可溶硼浓度超过 $\sim 1400\text{–}1800\text{ ppm}$，排硼正效应可能压倒欠慢化负效应，导致 $\alpha_M > 0$！这正是现代压水堆（如华龙一号 HPR1000 / AP1000）必须在新鲜燃料组件内掺入固体**可燃毒物**（$\text{Gd}_2\text{O}_3$ 或 $\text{ZrB}_2$ 涂层 IFBA）的根本物理原因——将寿期初临界硼浓度压低至 $\sim 1200\text{ ppm}$ 以下，确保全 18 个月循环满功率工况下恒满足 **$\alpha_M \le 0$**！

---

## 5. 功率系数、功率亏损与典型堆型固有安全性对比

综合燃料与慢化剂温度反馈，定义总**功率反应性系数** $\alpha_P = \dfrac{\partial\rho}{\partial P}$ 与**功率亏损**（从热态零功率升至 $100\%$ 满功率所需补偿的负反应性）：

$$\Delta\rho_{\text{power defect}} = \int_{0}^{P_{\text{full}}} \alpha_P\,dP \approx \alpha_F\,\Delta\bar{T}_F + \alpha_M\,\Delta\bar{T}_M$$

| 反应堆堆型 | 燃料多普勒 $\alpha_F$ (pcm/K) | 慢化剂/冷却剂 $\alpha_M$ (pcm/K) | 空泡系数 $\alpha_V$ (pcm/% 空泡) | 固有稳定性特征 |
| :--- | :---: | :---: | :---: | :--- |
| **压水堆（HPR1000，BOC→EOC）** | $-3.2 \to -2.2$ | $-5 \to -65$ | $-100 \to -300$ | 强烈自稳负反馈 |
| **沸水堆（BWR）** | $-2.5$ | $-15$ | $-120\text{ 至 }-250$ | 可通过再循环流量调节空泡实现负荷跟踪 |
| **高温气冷堆（球床石墨 HTGR）** | $-4.0$ | $-2.0$ | $0$（氦气无相变） | 固有非能动余热排出，无堆芯熔化风险 |
| **石墨沸水堆 RBMK（切尔诺贝利，1986）** | $-1.2$ | $+2.0$ | **$+45\text{ 至 }+50$（正空泡系数！）** | 过慢化石墨 + 轻水作寄生吸收体！ |

*历史教训（1986 年切尔诺贝利事故）：* RBMK 采用**石墨**作为主慢化剂，而冷却管内的**轻水**主要充当*热中子吸收体*；一旦轻水沸腾汽化，中子寄生吸收骤减而石墨慢化并未丧失，从而造成灾难性的**正空泡反应性系数**！

---

## 6. 典型例题解析

### 例题 11.1 · 压水堆功率亏损与所需稀释硼量（HZP $\to$ HFP）
**题目：** 某压水堆由热态零功率（$T_F = T_M = 565\text{ K}$）升功率至 $100\%$ 热态满功率（$\bar{T}_F = 980\text{ K}$，$\bar{T}_M = 585\text{ K}$）。已知平均 $\alpha_F = -2.6\text{ pcm/K}$、$\alpha_M = -32\text{ pcm/K}$，硼微分价值为 $-10.5\text{ pcm/ppm}$。计算总功率亏损以及维持临界所需的可溶硼稀释量。

**解：**
1. 燃料多普勒亏损：
   $$\Delta\rho_F = (-2.6)\times (980 - 565) = -2.6 \times 415 = -1079\text{ pcm}$$
2. 慢化剂温度亏损：
   $$\Delta\rho_M = (-32)\times (585 - 565) = -32 \times 20 = -640\text{ pcm}$$
3. 总功率亏损：
   $$\Delta\rho_{\text{PD}} = -1079 - 640 = \mathbf{-1719\text{ pcm}} \quad (-2.64\,\$)$$
4. 补偿 $+1719\text{ pcm}$ 所需硼稀释浓度：
   $$\Delta C_B = -\frac{1719}{10.5} = \mathbf{-163.7\text{ ppm}}$$
   *（反之，当反应堆从满功率紧急停堆降至热态零功率时，$+1719\text{ pcm}$ 正反应性将立即释放回来——因此停堆裕度 SDM 校核时必须从可用控制棒总价值中扣除全部功率亏损！）*

### 例题 11.2 · 无控制棒干预时的稳态自平衡功率漂移
**题目：** 所有控制棒保持不动，在维持平均冷却剂温度恒定（$\Delta T_M = 0$）的压水堆中意外引入 $+150\text{ pcm}$ 正反应性。已知 $\alpha_F = -2.5\text{ pcm/K}$，且燃料与冷却剂平均温差与功率成正比（$100\%$ 功率下 $\bar{T}_F - \bar{T}_M = 400\text{ K}$）。求堆芯自动建立的新稳态燃料温度增量与功率水平。

**解：**
达到新的临界平衡时，多普勒负反馈恰好抵消 $+150\text{ pcm}$ 的外部反应性：
$$\Delta\rho_{\text{net}} = +150 + (-2.5)\Delta\bar{T}_F = 0 \implies \Delta\bar{T}_F = \mathbf{+60\text{ K}}$$
此时 $\bar{T}_F - \bar{T}_M$ 由 $400\text{ K}$ 升至 $460\text{ K}$，稳态功率自动收敛于：
$$\frac{P_{\text{new}}}{P_0} = \frac{460}{400} = \mathbf{115\%\text{ 额定功率}}$$
反应堆依靠负反馈平稳自稳，不会发生功率失控！
