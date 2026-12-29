# 第十二章 · 裂变产物中毒：$^{135}\text{I} \to {}^{135}\text{Xe}$ 与 $^{149}\text{Pm} \to {}^{149}\text{Sm}$ 瞬态及“碘坑”死时间

> **模块：** 第三篇 · 动力学、反馈与燃料循环 | **先修基础：** 第二、五、十章  
> **核心教材：** 谢仲生《核反应堆物理分析》第 7 章；Lamarsh & Baratta Ch. 7；Duderstadt & Hamilton Ch. 15；Stacey Ch. 6  
> **数值求解器：** [`solvers/xenon.py`](../solvers/xenon.py)（`equilibrium_iodine_xenon`, `solve_xenon_shutdown`, `solve_xenon_general`）

---

## 1. 物理直觉

在核燃料中积累的数百种裂变产物里，没有任何一种核素比**氙-135（$^{135}\text{Xe}$）**对反应堆运行物理的影响更为剧烈：其热中子微观吸收截面高达 **$\sigma_{aX} = 2.65 \times 10^6\text{ b}$**——几乎是 $^{235}\text{U}$ 吸收截面的 $4000$ 倍！更棘手的是，$96.5\%$ 的 $^{135}\text{Xe}$ 并非由裂变直接产生，而是由其母核**碘-135（$^{135}\text{I}$，$T_{1/2} = 6.7\text{ h}$）**经 $\beta^-$ 衰变在数小时后延迟生成。一旦高通量反应堆停堆，中子对 $^{135}\text{Xe}$ 的燃耗瞬间归零，而先前积累的大量 $^{135}\text{I}$ 继续以快于 $^{135}\text{Xe}$（$T_{1/2} = 9.2\text{ h}$）自身衰变的速率不断转化为 $^{135}\text{Xe}$——形成高耸的停堆后负反应性尖峰，工程上俗称**“碘坑”（Iodine Pit）**，可将反应堆锁死在 $15\text{–}40$ 小时内无法重新启动（即**氙死时间**）！

![氙-135停堆中毒瞬态与反应堆死时间曲线](../assets/figures/05-xenon-dead-time.svg)

---

## 2. 耦合 $^{135}\text{I}$–$^{135}\text{Xe}$ 动力学方程

忽略极短半衰期（$19\text{ s}$）的前驱核 $^{135}\text{Te}$（将其裂变产额并入累积产额 $\gamma_I = 0.0639$，直接氙产额 $\gamma_X = 0.00228$），并忽略 $^{135}\text{I}$ 微小的中子俘获（$\sigma_{aI} \approx 7\text{ b}$），写出耦合速率方程：

$$\frac{dI}{dt} = \gamma_I \Sigma_f \phi(t) - \lambda_I I(t)$$

$$\frac{dX}{dt} = \gamma_X \Sigma_f \phi(t) + \lambda_I I(t) - \left(\lambda_X + \sigma_{aX}\phi(t)\right) X(t)$$

### 平衡氙中毒与高通量饱和特性
在恒定热通量 $\phi_0$ 下令 $dI/dt = dX/dt = 0$：

$$I_\infty = \frac{\gamma_I \Sigma_f \phi_0}{\lambda_I}, \qquad X_\infty = \frac{(\gamma_I + \gamma_X)\Sigma_f \phi_0}{\lambda_X + \sigma_{aX}\phi_0} = \frac{(\gamma_I + \gamma_X)\Sigma_f}{\sigma_{aX}} \cdot \frac{\phi_0}{\phi_0 + \phi_X}$$

式中**特征氙通量**定义为 $\phi_X \equiv \dfrac{\lambda_X}{\sigma_{aX}} = \dfrac{2.09\times 10^{-5}}{2.65\times 10^{-18}} \approx \mathbf{7.89 \times 10^{12}\text{ n}\cdot\text{cm}^{-2}\cdot\text{s}^{-1}}$。

氙中毒引入的负反应性价值为：

$$\rho_{\text{Xe}}(t) = -\frac{\sigma_{aX} X(t)}{\Sigma_{a,\text{core}}} \implies -\rho_{\text{Xe},\infty}(\phi_0) = (\gamma_I + \gamma_X)\frac{\Sigma_f}{\Sigma_a} \cdot \frac{\phi_0}{\phi_0 + \phi_X}$$

*关键物理特征：* 平衡碘浓度 $I_\infty$ 随通量 $\phi_0$ **无限线性增长**，而平衡氙浓度 $X_\infty$ 在 $\phi_0 \gg \phi_X$ 时趋于**饱和上限** $\approx \mathbf{3185\text{ pcm}}$（约 $-3.2\%\,\Delta k/k$）！

---

## 3. 停堆后氙峰值与死时间分析

自平衡态 $(I_0, X_0)$ 瞬时停堆（$t > 0$ 时 $\phi(t) = 0$），解析解为：

$$I(t) = I_0 e^{-\lambda_I t}$$

$$X(t) = X_0 e^{-\lambda_X t} + \frac{\lambda_I}{\lambda_I - \lambda_X} I_0 \left(e^{-\lambda_X t} - e^{-\lambda_I t}\right)$$

停堆碘坑随停堆前通量 $\phi_0$ 急剧恶化的根源在于：$I_0 \propto \phi_0$ 无上限增长，而 $X_0$ 已饱和！令 $dX/dt = 0$ 得严格的**停堆氙达峰时间**：

$$t_{\text{peak}} = \frac{1}{\lambda_I - \lambda_X} \ln\!\left[\frac{\lambda_I}{\lambda_X}\left(1 - \frac{\lambda_I - \lambda_X}{\lambda_I}\frac{X_0}{I_0}\right)\right]$$

当 $\phi_0 \to \infty$（$X_0 / I_0 \to 0$）时，$t_{\text{peak}}$ 趋近于普适渐近极限 $\dfrac{\ln(\lambda_I/\lambda_X)}{\lambda_I - \lambda_X} = \mathbf{11.3\text{ 小时}}$！

### 求解器基准数据（`solvers/xenon.py`，可用后备反应性裕度 $\rho_{\text{excess}} = 10{,}000\text{ pcm}$）

| 停堆前热通量 $\phi_0$ ($\text{n/cm}^2\text{s}$) | 平衡氙价值 (pcm) | 停堆峰值中毒 (pcm) | 达峰时间 $t_{\text{peak}}$ (h) | 死时间窗口时长 (h) |
| :---: | :---: | :---: | :---: | :---: |
| $1 \times 10^{13}$ | $1{,}781$ | $2{,}157$ | $4.64$ | $0.00$（无死锁） |
| $5 \times 10^{13}$ | $2{,}752$ | $7{,}334$ | $9.37$ | $0.00$（无死锁） |
| $1 \times 10^{14}$ | $2{,}954$ | $13{,}456$ | $10.27$ | $17.80$ |
| $2 \times 10^{14}$ | $3{,}066$ | $25{,}626$ | $10.77$ | $32.94$ |

*舰船核动力特色（哈工程“三海一核”）：* 核潜艇与核动力破冰船在紧急停堆后必须具备随时立即重启机动能力——其堆芯设计必须配置充足的初始后备反应性（更高 $^{235}\text{U}$ 装量），专门用于**强行克服氙中毒峰值**以消除死时间！

---

## 4. 钐-149 中毒与空间氙振荡

### 钐-149 中毒（$^{149}\text{Nd} \xrightarrow{1.7\text{ h}} {}^{149}\text{Pm} \xrightarrow{53.1\text{ h}} {}^{149}\text{Sm}$ 稳定核素！）
由于 $^{149}\text{Sm}$（$\gamma_{\text{Pm}} = 0.0108$，$\sigma_{a,\text{Sm}} = 41{,}000\text{ b}$）为**稳定核素**（$\lambda_{\text{Sm}} = 0$）：
1. 平衡钐中毒价值**完全与中子通量水平无关**：
   $$S_\infty = \frac{\gamma_{\text{Pm}}\Sigma_f}{\sigma_{a,\text{Sm}}} \implies -\rho_{\text{Sm},\infty} = \gamma_{\text{Pm}}\frac{\Sigma_f}{\Sigma_a} \approx \mathbf{520\text{–}700\text{ pcm}}$$
2. 停堆后，$^{149}\text{Pm}$ 不可逆地衰变为 $^{149}\text{Sm}$ 且**永不自行衰变消失**——直到反应堆重新启动并依靠中子吸收将其烧除！

### 轴向与周向空间氙振荡
在高长比大型商用压水堆堆芯（$H \gtrsim 3.5\text{ m}$）中，若功率分布略微向上半堆芯偏移，上半堆芯 $^{135}\text{Xe}$ 烧耗加快而 $^{135}\text{I}$ 同步积累——先放大功率偏移；数小时后积累的 $^{135}\text{I}$ 衰变为新 $^{135}\text{Xe}$，反过来强烈压低上半堆芯通量并将功率推向下半堆芯！若不加以阻尼控制，将形成周期约 $24\text{–}30\text{ h}$ 的**轴向氙振荡**，商用压水堆通过灰棒组（G 棒）与**轴向功率偏移（AO）**监测带加以抑制。

---

## 5. 典型例题解析

### 例题 12.1 · 压水堆平衡氙中毒价值计算
**题目：** 采用 `DEFAULT_XENON_PARAMS`（$\gamma_I = 0.0639, \gamma_X = 0.00228, \lambda_X = 2.09\times 10^{-5}\text{ s}^{-1}, \sigma_{aX} = 2.65\times 10^{-18}\text{ cm}^2, \Sigma_f = 0.052\text{ cm}^{-1}, \Sigma_a = 0.108\text{ cm}^{-1}$），求热通量 $\phi_0 = 5.0 \times 10^{13}\text{ n/cm}^2\text{s}$ 下的平衡氙中毒价值与无限通量饱和上限。

**解：**
1. 无限通量饱和上限：
   $$|\rho_{\text{Xe},\max,\text{eq}}| = (0.0639 + 0.00228)\times \frac{0.052}{0.108} \times 10^5 = 0.06618 \times 0.48148 \times 10^5 = \mathbf{3186\text{ pcm}}$$
2. 在 $\phi_0 = 5.0 \times 10^{13}$ 下（$\phi_X = 7.887 \times 10^{12}$）：
   $$|\rho_{\text{Xe},\text{eq}}| = 3186 \times \frac{50.0}{50.0 + 7.887} = 3186 \times 0.86375 = \mathbf{2752\text{ pcm}}$$

### 例题 12.2 · 负荷跟踪降功率过程的反直觉氙瞬态
**题目：** 从物理机理上解释：为何当压水堆从 $100\%$ 满功率骤降至 $50\%$ 功率运行时，堆芯反应性在最初约 $6\text{ 小时}$ 内反而是**下降**的，迫使操纵员在降功率后反而必须提棒或稀释硼酸？

**解：**
当热通量减半时，中子燃耗项 $\sigma_{aX}\phi X$ 立即减半，但按照 $100\%$ 满功率库存积累的母核 $^{135}\text{I}$ 仍以原有的高满功率速率衰变生成 $^{135}\text{Xe}$。因此 $X(t)$ 会先向上冲高超过平衡值并引入额外负反应性，直至约 $20\text{–}30$ 小时后 $^{135}\text{I}$ 衰减至新的 $50\%$ 功率平衡水平！读者可在**交互工作台标签 02（动力学与氙中毒）**中切换“降功率跟踪（100% → 50%）”实时仿真验证。
