# 第八章 · 带反射层反应堆、反射层节省 $\delta$ 与反照率边界条件

> **模块：** 第二篇 · 扩散与临界理论 | **先修基础：** 第七章  
> **核心教材：** 谢仲生《核反应堆物理分析》第 4 章；Lamarsh & Baratta Ch. 6；Duderstadt & Hamilton Ch. 6；Stacey Ch. 3  
> **数值求解器：** [`solvers/buckling.py`](../solvers/buckling.py)（`solve_reflected_slab_1g`）

---

## 1. 物理直觉

在核反应堆活性区外围包覆一层非裂变、低吸收、强散射介质——如压水堆的高压轻水、高温气冷堆的石墨、重水或金属铍——可同时获得两项重大工程收益：
1. **显著降低临界质量（反射层节省 $\delta$）：** 外泄中子经散射被反射回堆芯，降低中子泄漏率，使临界堆芯尺寸缩小 $\delta$。
2. **展平堆芯功率分布：** 返流中子抬升堆芯外围通量水平，降低最大与平均功率比 $F_q$，使反应堆在不突破燃料芯块中心熔化温度或偏离泡核沸腾（DNB）限值的前提下输出更高总热功率！

---

## 2. 单群带反射层平板堆严格临界方程

考虑占据 $|x| \le a_c$ 的对称平板堆芯（参数 $D_c, \Sigma_{ac}, \nu\Sigma_{fc}$，$B_c = \sqrt{B_m^2}$），两侧包覆外推厚度为 $\tilde{b}$ 的反射层（参数 $D_r, \Sigma_{ar}$，反扩散长度 $\kappa_r = 1/L_r = \sqrt{\Sigma_{ar}/D_r}$）：

- **堆芯区内**（$0 \le x \le a_c$）：
  $$\frac{d^2\phi_c}{dx^2} + B_c^2 \phi_c = 0 \implies \phi_c(x) = A\cos(B_c x)$$
- **反射层区内**（$a_c \le x \le a_c + \tilde{b}$）：
  $$\frac{d^2\phi_r}{dx^2} - \kappa_r^2 \phi_r = 0 \implies \phi_r(x) = C\sinh\!\left[\kappa_r(a_c + \tilde{b} - x)\right]$$
  *（当反射层为无限厚 $\tilde{b} \to \infty$ 时，退化为 $\phi_r(x) = C' e^{-\kappa_r(x - a_c)}$。）*

在堆芯–反射层界面 $x = a_c$ 处施加**通量连续** $\phi_c(a_c) = \phi_r(a_c)$ 与**斐克中子流连续** $-D_c \phi_c'(a_c) = -D_r \phi_r'(a_c)$，两式相除消去待定常数 $A$ 与 $C$，即得严格的**单群带反射层平板临界超越方程**：

$$\boxed{D_c B_c \tan(B_c a_c) = D_r \kappa_r \coth(\kappa_r \tilde{b})}$$

---

## 3. 反射层节省 $\delta$ 与饱和厚度

将带反射层临界半厚 $a_c$ 与同等燃料裸堆临界半厚 $a_0 = \dfrac{\pi}{2 B_c}$ 相比，定义**反射层节省**：

$$\delta \equiv a_0 - a_c = \frac{\pi}{2 B_c} - a_c$$

利用 $\tan(B_c a_c) = \tan\!\left(\frac{\pi}{2} - B_c \delta\right) = \cot(B_c \delta)$，临界方程可改写为：

$$\tan(B_c \delta) = \frac{D_c B_c}{D_r \kappa_r}\tanh(\kappa_r \tilde{b})$$

对于大尺寸动力堆（$B_c \delta \ll 1$，$\tan(B_c\delta) \approx B_c\delta$），简化为经典的工程估算式：

$$\delta \approx \frac{D_c}{D_r} L_r \tanh\!\left(\frac{\tilde{b}}{L_r}\right)$$

**重要工程规律：** 由于 $\tanh(2) = 0.964$、$\tanh(3) = 0.995$，反射层厚度超过 **$\sim 2\text{–}3\, L_r$** 后继续加厚几乎不再带来额外的反射层节省！对压水堆轻水而言（运行温度下 $L_r \approx 3\text{–}4\text{ cm}$，徙动长度 $M_r \approx 7\text{–}8\text{ cm}$），厚度约 $20\text{–}25\text{ cm}$ 的水层加围板已等效于**无限厚反射层**。

---

## 4. 反照率边界条件

在三维全堆芯节块计算程序中，显式划分厚反射层网格会耗费大量计算资源。工程上常将整个反射层等效为堆芯边界上的**反照率边界条件**。定义**反照率（Albedo）** $\beta$ 为反射层返流分中子流与入射分中子流之比：

$$\beta \equiv \frac{J_-(a_c)}{J_+(a_c)} = \frac{\frac{1}{4}\phi + \frac{1}{2}D\phi'}{\frac{1}{4}\phi - \frac{1}{2}D\phi'} = \frac{1 - 2 D_r \kappa_r \coth(\kappa_r \tilde{b})}{1 + 2 D_r \kappa_r \coth(\kappa_r \tilde{b})}$$

由此施加在堆芯外表面上的等效罗宾边界条件为：

$$\left.\frac{J_c}{\phi_c}\right|_{a_c} = -\left.\frac{D_c}{\phi_c}\frac{d\phi_c}{dx}\right|_{a_c} = \frac{1}{2}\left(\frac{1 - \beta}{1 + \beta}\right)$$

- $\beta = 0$：纯真空边界（Marshak 条件 $J/\phi = 1/2$）。
- $\beta \to 1$：理想镜面反射（$J = 0$，$\phi' = 0$）。

---

## 5. 典型无限厚热中子反射层性能对照

| 反射层材料 | $D_r$ (cm) | $L_r$ (cm) | 无限厚反照率 $\beta_\infty$ | 工程有效饱和厚度 |
| :--- | :---: | :---: | :---: | :---: |
| 轻水（$\text{H}_2\text{O}$，$20^\circ\text{C}$） | $0.16$ | $2.85$ | $0.80$ | $\sim 15\text{–}20\text{ cm}$ |
| 重水（$\text{D}_2\text{O}$） | $0.87$ | $173$ | $0.98$ | $\sim 80\text{–}100\text{ cm}$ |
| 石墨（$\text{C}$） | $0.84$ | $59$ | $0.94$ | $\sim 60\text{–}100\text{ cm}$ |
| 铍（$\text{Be}$） | $0.50$ | $21$ | $0.91$ | $\sim 30\text{–}45\text{ cm}$ |

---

## 6. 典型例题解析

### 例题 8.1 · 单群带反射层平板堆反射层节省与反照率计算
**题目：** 考虑例题 7.1 的平板堆芯（$D_c = 0.85\text{ cm}$，$\Sigma_{ac} = 0.065\text{ cm}^{-1}$，$\nu\Sigma_{fc} = 0.078\text{ cm}^{-1}$，$B_c = 0.12367\text{ cm}^{-1}$），外围包覆无限厚轻水反射层（$D_r = 0.25\text{ cm}$，$\Sigma_{ar} = 0.015\text{ cm}^{-1}$）。求裸堆临界半厚 $a_0$、带反射层临界半厚 $a_c$、反射层节省 $\delta$ 及反照率 $\beta$。

**解：**
1. 裸堆临界半厚：$a_0 = \dfrac{\pi}{2 \times 0.12367} = \mathbf{12.702\text{ cm}}$。
2. 反射层反扩散长度：$\kappa_r = \sqrt{0.015 / 0.25} = 0.24495\text{ cm}^{-1}$（$L_r = 4.082\text{ cm}$）。
3. 代入无限厚反射层临界超越方程：
   $$D_c B_c \tan(B_c a_c) = D_r \kappa_r \implies \tan(0.12367\,a_c) = \frac{0.25 \times 0.24495}{0.85 \times 0.12367} = 0.5825$$
   $$0.12367\,a_c = \arctan(0.5825) = 0.5274\text{ rad} \implies a_c = \mathbf{4.265\text{ cm}}$$
4. 反射层节省：$\delta = 12.702 - 4.265 = \mathbf{8.437\text{ cm}}$（平板活性区厚度缩减达 $66\%$！）。
5. 反射层反照率：
   $$D_r \kappa_r = 0.06124 \implies \beta = \frac{1 - 2(0.06124)}{1 + 2(0.06124)} = \frac{0.8775}{1.1225} = \mathbf{0.7818}$$
   *（以上数值已由 `solvers.solve_reflected_slab_1g` 严格验证！）*

### 例题 8.2 · 为何单群扩散理论无法预测反射层内的热中子通量峰？
**题目：** 在上述单群带反射层平板解中，反射层通量 $\phi_r(x) = \phi(a_c)e^{-\kappa_r(x-a_c)}$ 严格单调衰减。为何真实的轻水反射层压水堆却在反射层内出现明显的**热中子通量峰（反射层鼓包）**？

**解：**
单群理论将快中子与热中子合并为单一能群并设反射层内源项 $S_r = 0$。而在真实压水堆中，堆芯泄漏出的大量**快中子**进入轻水反射层后，由于水具有极大的慢化下散射截面 $\Sigma_{1\to 2}$，快中子在反射层内迅速热化并形成强劲的体积**热中子源** $S_2(x) = \Sigma_{1\to 2}\phi_1(x)$；同时轻水的热吸收截面远低于燃料（$\Sigma_{a2,\text{水}} \ll \Sigma_{a2,\text{燃料}}$），热中子在界面外侧积聚从而形成标志性的热通量峰。定量刻画这一现象必须采用**两群扩散理论**——这正是第九章的核心内容！
