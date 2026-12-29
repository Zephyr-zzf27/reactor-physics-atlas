# 核反应堆物理图谱 · Reactor Physics Atlas

**核工程五层计算课程体系 · Tier 02 / 05**  
18 章核反应堆物理推导讲义、经基准验证的 Python/NumPy/SciPy 数值求解库、出版级矢量图集与浏览器交互计算工作台。

[![在线工作台](https://img.shields.io/badge/交互工作台-GitHub_Pages-123B5D?style=flat-square)](https://zephyr-zzf27.github.io/reactor-physics-atlas/)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B_NumPy%2FSciPy-4B5563?style=flat-square)](solvers/)
[![单元测试](https://img.shields.io/badge/数值验证-21%2F21_全部通过-1F6E5C?style=flat-square)](tests/test_solvers.py)
[![开源协议: MIT](https://img.shields.io/badge/开源协议-MIT-6B7280?style=flat-square)](LICENSE)

[打开交互工作台](https://zephyr-zzf27.github.io/reactor-physics-atlas/?lang=zh) · [English README](README.md) · [18 章中文讲义](notes-zh/) · [核心公式速查手册](notes-zh/CHEATSHEET.md) · [中英双语专业词典](notes-zh/GLOSSARY.md)

---

## 学科定位与教材溯源（Tier 02 / 05）

**Reactor Physics Atlas（核反应堆物理图谱）** 位于哈尔滨工程大学核工程与核技术专业（2025 级）五层开源计算课程体系的 **第 02 层（Tier 02）**。本库承接上游 **Tier 01（`01 mathematical-physics-map`）** 的常微分方程、特征值边值问题与数值线性代数基础，建立确定论中子扩散临界、刚性点堆动力学与裂变产物中毒的完整理论及数值实现，并向下游 **Tier 03（`03 neutron-montecarlo-lab`）** 提供 $k_{\text{eff}}$ 与通量分布基准，向 **Tier 04（`04 pwr-thermohydraulics-sim`）** 提供径向/轴向功率峰因子 $F_q, F_{\Delta H}$、多普勒反馈及瞬态功率边界条件。

### 核心对标教材

全库公式推导、宏观截面定义、六组缓发中子常数与例题严格对标以下五部国内外经典教材：

1. **谢仲生**，《核反应堆物理分析》（第四版），西安交通大学出版社，2015
2. **J. R. Lamarsh & A. J. Baratta**，*Introduction to Nuclear Engineering*（第 4 版），Pearson，2018
3. **J. J. Duderstadt & L. J. Hamilton**，*Nuclear Reactor Analysis*，Wiley，1976
4. **W. M. Stacey**，*Nuclear Reactor Physics*（第 3 版），Wiley-VCH，2018
5. **G. R. Keepin**，*Physics of Nuclear Kinetics*，Addison-Wesley，1965

<p align="center">
  <img src="assets/figures/06-curriculum-dag.svg" alt="18章核反应堆物理课程依赖图谱" width="100%" />
</p>

---

## 求解器推导与教材溯源对照表

基础物理常数、AME2020 比结合能实验数据、Bethe–Weizsäcker 液滴公式及 Keepin（1965）六组缓发中子数据统一定义于 [`solvers/nuclear_data.py`](solvers/nuclear_data.py)。五个数值求解器模块的控制方程与上下游依赖如下：

| 求解器模块 | 控制方程与数值算法 | 对应教材章节 | 上游数学先修（`01 mathematical-physics-map`） | 下游依赖仓库 |
| :--- | :--- | :--- | :--- | :--- |
| [`bateman.py`](solvers/bateman.py) | $\frac{d\mathbf{N}}{dt} = \mathbf{A}\mathbf{N}$，$\mathbf{N}(t) = e^{\mathbf{A}t}\mathbf{N}_0$（`scipy.linalg.expm` 矩阵指数 + 2/3 核素解析解与长期/暂时平衡分析） | 谢仲生 第1、7章 · Lamarsh Ch. 2 · Duderstadt Ch. 2, 15 · Stacey Ch. 1, 6 | 线性常微分方程组、矩阵指数、重根退化 Jordan 结构 | 衰变热源项（`04 pwr-thermohydraulics-sim`）、燃耗核素检验 |
| [`buckling.py`](solvers/buckling.py) | $\nabla^2\phi + B_m^2\phi = 0$，$B_g^2 = B_m^2$；$D_c B_c \tan(B_c a) = D_r \kappa_r \coth(\kappa_r T)$（贝塞尔函数 $J_0$、`brentq` 超越方程求根） | 谢仲生 第3、4、5章 · Lamarsh Ch. 5–6 · Duderstadt Ch. 5–6 · Stacey Ch. 3 | 亥姆霍兹方程、Sturm–Liouville 本征函数、贝塞尔函数与求根 | 临界几何与反射层节省基准（`03 neutron-montecarlo-lab`） |
| [`diffusion_2g.py`](solvers/diffusion_2g.py) | $-\nabla\cdot(D_1\nabla\phi_1) + \Sigma_{R1}\phi_1 = \frac{1}{k}(\nu\Sigma_{f1}\phi_1 + \nu\Sigma_{f2}\phi_2)$，$-\nabla\cdot(D_2\nabla\phi_2) + \Sigma_{a2}\phi_2 = \Sigma_{1\to 2}\phi_1$（界面调和平均扩散系数、带状/稀疏 LU 幂迭代） | 谢仲生 第5、8章 · Lamarsh Ch. 6 · Duderstadt Ch. 7, 10 · Stacey Ch. 3 | 椭圆边值问题有限差分、稀疏矩阵分解、Perron–Frobenius 幂迭代 | 一维/二维 $k_{\text{eff}}$ 与通量比对（`03 neutron-montecarlo-lab`）；功率峰因子 $F_q, F_{\Delta H}$（`04 pwr-thermohydraulics-sim`） |
| [`kinetics.py`](solvers/kinetics.py) | $\frac{dn}{dt} = \frac{\rho - \beta}{\Lambda}n + \sum_{i=1}^6 \lambda_i C_i$，$\frac{dC_i}{dt} = \frac{\beta_i}{\Lambda}n - \lambda_i C_i$；$\rho(\omega) = \omega\Lambda + \sum_{i=1}^6 \frac{\omega\beta_i}{\omega+\lambda_i}$（`Radau` 隐式刚性求解 + 精确 7 根倒时数求根） | 谢仲生 第8、9章 · Lamarsh Ch. 7 · Duderstadt Ch. 6 · Stacey Ch. 5 · Keepin Ch. 4, 7 | 刚性微分方程隐式 Runge–Kutta、雅可比矩阵、有理函数极点隔离 | 耦合反应性反馈瞬态功率曲线 $n(t)/n_0$（`04 pwr-thermohydraulics-sim`） |
| [`xenon.py`](solvers/xenon.py) | $\frac{dI}{dt} = \gamma_I\Sigma_f\phi - \lambda_I I$，$\frac{dX}{dt} = \gamma_X\Sigma_f\phi + \lambda_I I - (\lambda_X + \sigma_{aX}\phi)X$，$\rho_{\text{Xe}} = -\frac{\sigma_{aX}X}{\Sigma_a}$（解析停堆 + `Radau` 任意 $\phi(t)$ + 死时间区间求根） | 谢仲生 第7章 · Lamarsh Ch. 7 · Duderstadt Ch. 15 · Stacey Ch. 6 | 耦合一阶线性微分方程、非自治初值问题、区间求根 | 停堆反应性裕度与负荷跟踪氙瞬态边界条件（`04 pwr-thermohydraulics-sim`） |

---

## 数值矢量图集（由 `solvers/` 直接求解生成）

`assets/figures/` 下的全部 6 幅矢量 SVG 图均由 [`scripts/generate_figures.py`](scripts/generate_figures.py) 直接调用求解器以纯 XML 生成（无 matplotlib 依赖）。

<p align="center">
  <img src="assets/figures/03-two-group-flux-profile.svg" alt="一维两群带轻水反射层压水堆通量分布" width="100%" />
</p>

<p align="center">
  <img src="assets/figures/01-semf-binding-energy.svg" alt="核比结合能曲线与液滴半经验公式" width="49%" />
  <img src="assets/figures/05-xenon-dead-time.svg" alt="氙-135停堆中毒碘坑与死时间曲线" width="49%" />
</p>

---

## 交互式浏览器工作台（`docs/`）

通过 `node build.mjs` 编译生成的静态页面，内置离线 KaTeX 与 Marked（位于 `docs/vendor/`），默认采用浅色学术出版配色（支持深色哑光灰切换）与中英双语切换：

- **标签 01 · 二维两群堆芯临界**：$25\times 25$ 两群有限差分红黑 SOR 幂迭代求解器，支持调节 $^{235}\text{U}$ 富集度与可溶硼浓度、二分搜索临界硼浓度（$k_{\text{eff}} = 1.0$）、切换轻水反射层/裸堆真空边界，以及点击任意燃料组件或棒组（A–D）观察控制棒阴影效应与 $y = 0$ 中平面通量剖面。
- **标签 02 · 点堆动力学与碘坑实验室**：基于 Crank–Nicolson 舒尔消元的六组缓发中子实时点堆求解器（支持 Keepin $^{235}\text{U}/^{239}\text{Pu}$ 切换、多普勒燃料温度负反馈 $\alpha_F = -2.5\text{ pcm/K}$ 与紧急停堆 SCRAM）+ 耦合 $^{135}\text{I} \to {}^{135}\text{Xe}$ 停堆、降负荷与冷态启动死时间仿真。
- **标签 03 · 18 章图解知识库**：支持全文检索、离线 KaTeX 公式渲染及课程依赖图展开。
- **标签 04 · 公式速查与换算器**：内置 $k_{\text{eff}}\leftrightarrow\rho$、$T_{1/2}\leftrightarrow\lambda,\tau$ 及中子热能谱换算工具、五部教材对照表、公式速查手册、中英术语词典与 6 幅矢量图集。

---

## 快速运行与验证

```bash
# 1. 运行全部 21 项数值物理单元测试（Python 3.10+、NumPy、SciPy）
python -m unittest discover -s tests -v

# 2. 从 solvers/ 重新生成全部 6 幅矢量 SVG 图
python scripts/generate_figures.py

# 3. 编译网页数据包并启动本地预览（访问 http://localhost:8000）
node build.mjs
python -m http.server 8000 --directory docs
```

---

## 作者与引用

- **作者**：张泽峰（Zefeng Zhang · [@Zephyr-zzf27](https://github.com/Zephyr-zzf27)）
- **单位**：哈尔滨工程大学 · 核科学与技术学院 · 核工程与核技术专业（2025 级）
- **邮箱**：`3526575431@qq.com` · **个人主页**：[`zephyr-zzf27.github.io`](https://zephyr-zzf27.github.io/)
- **开源协议**：[MIT License](LICENSE)（引用元数据见 [`CITATION.cff`](CITATION.cff)）
