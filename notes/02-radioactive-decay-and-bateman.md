# Chapter 02 · Radioactive Decay Laws, Bateman Equations & Secular/Transient Equilibrium
# 第二章 · 放射性衰变规律、贝特曼方程与长期/暂时平衡

> **Tier:** I · Microscopic Foundations | **Prerequisites:** Chapter 01, Linear ODEs  
> **Canonical Sources:** Lamarsh & Baratta Ch. 2; Stacey Ch. 1; Duderstadt & Hamilton Ch. 2  
> **Solver Reference:** [`solvers/bateman.py`](../solvers/bateman.py) (`solve_bateman_matrix`, `equilibrium_analysis`)

---

## 1. Physical Intuition

Radioactive decay is a memoryless Poisson quantum tunneling or weak-interaction process: every unstable nucleus has an identical instantaneous probability per unit time $\lambda$ (the **decay constant**, $\text{s}^{-1}$) of decaying, completely independent of its age, chemical state, or reactor temperature. In nuclear reactors, radioactive decay rarely stops after one transition—fission products and actinides cascade through multi-step serial and branched decay chains (such as $^{135}\text{Te} \to {}^{135}\text{I} \to {}^{135}\text{Xe} \to {}^{135}\text{Cs}$ or $^{238}\text{U}(n,\gamma){}^{239}\text{U} \to {}^{239}\text{Np} \to {}^{239}\text{Pu}$), governed by the **Bateman equations**.

![Secular vs Transient Equilibrium](../assets/figures/02-bateman-equilibrium.svg)

---

## 2. Single-Nuclide Decay & Activity Units

For $N(t)$ radioactive nuclei with decay constant $\lambda$:

$$\frac{dN}{dt} = -\lambda N(t) \implies N(t) = N_0 e^{-\lambda t}$$

Key characteristic timescales and activity $A(t) \equiv \lambda N(t)$:
- **Half-life:** $T_{1/2} = \dfrac{\ln 2}{\lambda} \approx \dfrac{0.69315}{\lambda}$
- **Mean lifetime:** $\tau = \dfrac{1}{\lambda} = \dfrac{T_{1/2}}{\ln 2} \approx 1.4427\, T_{1/2}$
- **SI Activity:** $1\text{ Bq} = 1\text{ decay/s}$; historical Curie: $1\text{ Ci} = 3.7 \times 10^{10}\text{ Bq}$

If a nuclide is simultaneously produced at constant rate $R$ (e.g., neutron activation $R = \Sigma_a \phi$):

$$\frac{dN}{dt} = R - \lambda N \implies N(t) = N_0 e^{-\lambda t} + \frac{R}{\lambda}\left(1 - e^{-\lambda t}\right)$$

As $t \gg T_{1/2}$, the activity **saturates** at $A_\infty = \lambda N_\infty = R$.

---

## 3. General Bateman Equations & Matrix Exponential Formulation

For an $n$-nuclide linear decay chain $1 \xrightarrow{\lambda_1} 2 \xrightarrow{\lambda_2} \dots \xrightarrow{\lambda_{n-1}} n$:

$$\frac{dN_1}{dt} = -\lambda_1 N_1, \qquad \frac{dN_k}{dt} = \lambda_{k-1} N_{k-1} - \lambda_k N_k \quad (k = 2, \dots, n)$$

Starting from pure parent $N_1(0) = N_{1,0}$ and $N_k(0) = 0\ (k \ge 2)$ with distinct $\lambda_i$, Harry Bateman (1910) proved:

$$N_n(t) = N_{1,0} \left(\prod_{j=1}^{n-1} \lambda_j\right) \sum_{i=1}^{n} \frac{e^{-\lambda_i t}}{\displaystyle\prod_{\substack{j=1 \\ j \neq i}}^{n} (\lambda_j - \lambda_i)}$$

### Modern Numerical Approach: Matrix Exponential
For long actinide/fission-product chains with branching ratios $b_{i\to j}$ or nearly degenerate eigenvalues ($\lambda_i \approx \lambda_j$), the classical Bateman sum suffers severe floating-point cancellation. Instead, writing $\mathbf{N}(t) = [N_1, \dots, N_K]^T$ yields the linear system:

$$\frac{d\mathbf{N}}{dt} = \mathbf{A}\,\mathbf{N}(t), \qquad A_{ii} = -\lambda_i, \quad A_{ji} = b_{i\to j}\lambda_i \;(j \neq i)$$

whose exact solution for **any** initial vector $\mathbf{N}(0)$ and arbitrary branching topology is the **matrix exponential**:

$$\mathbf{N}(t) = \exp(\mathbf{A} t)\,\mathbf{N}(0)$$

implemented via Padé scaling-and-squaring (`scipy.linalg.expm`) in `solvers/bateman.py`.

---

## 4. Two-Nuclide Chain & Radioactive Equilibrium Regimes

For $1 \to 2$ with $N_2(0) = 0$:

$$N_2(t) = \frac{\lambda_1}{\lambda_2 - \lambda_1} N_{1,0} \left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right), \qquad A_2(t) = \frac{\lambda_2}{\lambda_2 - \lambda_1} A_1(0)\left(e^{-\lambda_1 t} - e^{-\lambda_2 t}\right)$$

Setting $dA_2/dt = 0$ yields the exact **time of maximum daughter activity**:

$$t_{\max} = \frac{\ln(\lambda_2 / \lambda_1)}{\lambda_2 - \lambda_1}$$

Notice an elegant universal identity: since $dN_2/dt = \lambda_1 N_1 - \lambda_2 N_2 = A_1 - A_2 = 0$ at $t = t_{\max}$, **the daughter activity curve crosses the parent activity curve exactly at its own maximum**: $A_2(t_{\max}) = A_1(t_{\max})$!

| Regime | Condition | Asymptotic Ratio $A_2(t)/A_1(t)$ ($t \gg \tau_2$) | Classic Nuclear Example |
| :--- | :---: | :---: | :--- |
| **Secular Equilibrium** | $\lambda_1 \ll \lambda_2$ ($T_{1/2,1} \gg T_{1/2,2}$) | $\dfrac{\lambda_2}{\lambda_2 - \lambda_1} \approx 1.000$ | $^{90}\text{Sr}\ (28.8\text{ y}) \to {}^{90}\text{Y}\ (64.0\text{ h})$ |
| **Transient Equilibrium** | $\lambda_1 < \lambda_2$ ($T_{1/2,1} > T_{1/2,2}$) | $\dfrac{\lambda_2}{\lambda_2 - \lambda_1} > 1$ (constant) | $^{99}\text{Mo}\ (66.0\text{ h}) \to {}^{99m}\text{Tc}\ (6.01\text{ h})$ |
| **No Equilibrium** | $\lambda_1 > \lambda_2$ ($T_{1/2,1} < T_{1/2,2}$) | Diverges; daughter decays at $\lambda_2$ | $^{135}\text{I}\ (6.57\text{ h}) \to {}^{135}\text{Xe}\ (9.14\text{ h})$ |

---

## 5. Canonical Decay Constants in Reactor Physics

| Nuclide | Half-Life $T_{1/2}$ | Decay Constant $\lambda\ (\text{s}^{-1})$ | Engineering Significance |
| :--- | :---: | :---: | :--- |
| $^{16}\text{N}$ | $7.13\text{ s}$ | $9.72 \times 10^{-2}$ | Primary coolant $6.13\text{ MeV}$ $\gamma$-shielding |
| $^{239}\text{Np}$ | $2.356\text{ d}$ | $3.405 \times 10^{-6}$ | Post-shutdown $^{239}\text{Pu}$ reactivity buildup |
| $^{135}\text{I}$ | $6.57\text{ h}$ | $2.93 \times 10^{-5}$ | Parent of $^{135}\text{Xe}$ poison spike |
| $^{135}\text{Xe}$ | $9.14\text{ h}$ | $2.11 \times 10^{-5}$ | Dominant thermal neutron poison ($\sigma_a = 2.65\text{ Mb}$) |
| $^{137}\text{Cs}$ | $30.17\text{ y}$ | $7.28 \times 10^{-10}$ | Intermediate-term spent fuel $\gamma$-dose & burnup monitor |
| $^{239}\text{Pu}$ | $24{,}110\text{ y}$ | $9.11 \times 10^{-13}$ | Bred fissile plutonium; long-term radiotoxicity |

---

## 6. Worked Problems

### Problem 2.1 · Transient Equilibrium Maximum & Ratio ($^{140}\text{Ba} \to {}^{140}\text{La}$)
**Statement:** Freshly separated $^{140}\text{Ba}$ ($T_{1/2,1} = 12.75\text{ d}$) decays to $^{140}\text{La}$ ($T_{1/2,2} = 1.678\text{ d}$). Determine the equilibrium regime, the time $t_{\max}$ at which $^{140}\text{La}$ activity peaks, and the asymptotic activity ratio $A_{\text{La}}/A_{\text{Ba}}$.

**Solution:**
1. Decay constants:
   $$\lambda_1 = \frac{\ln 2}{12.75} = 0.05436\text{ d}^{-1}, \qquad \lambda_2 = \frac{\ln 2}{1.678} = 0.41308\text{ d}^{-1}$$
   Since $\lambda_2 / \lambda_1 = 7.60 \in (1, 100)$, the pair reaches **transient equilibrium**.
2. Time to peak $^{140}\text{La}$ activity:
   $$t_{\max} = \frac{\ln(0.41308 / 0.05436)}{0.41308 - 0.05436} = \frac{2.028}{0.3587} = \mathbf{5.65\text{ days}}$$
3. Asymptotic activity ratio:
   $$\lim_{t \to \infty} \frac{A_2(t)}{A_1(t)} = \frac{\lambda_2}{\lambda_2 - \lambda_1} = \frac{0.41308}{0.35872} = \mathbf{1.152}$$

### Problem 2.2 · Post-Shutdown $^{239}\text{Np} \to {}^{239}\text{Pu}$ Reactivity Buildup
**Statement:** During steady PWR operation, $^{239}\text{Np}$ ($T_{1/2} = 2.356\text{ d}$) sits in saturation at $N_{\text{Np}}(0) = 1.2 \times 10^{18}\text{ atoms/cm}^3$. What fraction of this $^{239}\text{Np}$ has decayed into fissile $^{239}\text{Pu}$ 5 days after shutdown?

**Solution:**
Since $^{239}\text{Pu}$ is effectively stable over 5 days ($\lambda_{\text{Pu}} t \approx 4 \times 10^{-7}$):
$$f_{\text{Pu}}(5\text{ d}) = 1 - e^{-\lambda_{\text{Np}} t} = 1 - 2^{-5 / 2.356} = 1 - 0.2297 = \mathbf{77.03\%}$$
Thus $9.24 \times 10^{17}\text{ atoms/cm}^3$ of fresh $^{239}\text{Pu}$ appear during the 5-day outage, adding positive reactivity that operators must account for in cold-shutdown boron requirements!
