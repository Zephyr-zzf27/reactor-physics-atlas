# Chapter 13 · Fuel Burnup, Depletion, Conversion Ratio & Plutonium Breeding
# 第十三章 · 燃料燃耗、核素嬗变、转换比与钚增殖

> **Tier:** III · Kinetics, Feedback & Fuel Cycle | **Prerequisites:** Chapters 02, 05, 12  
> **Canonical Sources:** Lamarsh & Baratta Ch. 4 & 7; Duderstadt & Hamilton Ch. 15; Stacey Ch. 6–7  
> **Solver Reference:** [`solvers/bateman.py`](../solvers/bateman.py) (Transmutation-augmented Bateman matrix)

---

## 1. Physical Intuition

Over an 18-month commercial PWR operating cycle, nuclear fuel is anything but static: $^{235}\text{U}$ depletes, stable and radioactive fission products accumulate as absorbing "ash", burnable poisons ($\text{Gd}_2\text{O}_3$) burn away smoothly, and—most remarkably—neutron capture in fertile $^{238}\text{U}$ continuously transmutes into brand-new fissile **Plutonium-239 ($^{239}\text{Pu}$)** and **$^{241}\text{Pu}$**! By the end of a PWR fuel cycle, **over $40\text{–}50\%$ of all fissions come from bred $^{239}\text{Pu}$** rather than the original $^{235}\text{U}$—and in fast-spectrum breeder reactors, the core actually creates *more* fissile fuel than it consumes!

---

## 2. Burnup Units & Transmutation Bateman Equations

**Fuel Burnup** $B$ measures the cumulative thermal energy extracted per metric ton of initial heavy metal ($\text{tHM}$, i.e., metric tons of initial uranium/actinides):

$$B = \frac{1}{M_{\text{HM},0}} \int_0^T P_{\text{th}}(t)\,dt \qquad \left[\text{MWd/tHM or GWd/tHM}\right]$$

Useful rule of thumb: since $1\text{ g}$ of fissioned $^{235}\text{U}$ releases $\approx 0.95\text{ MWd}$ of thermal energy, **$10\text{ GWd/tHM} \approx 1.05\%$ of initial heavy metal atoms fissioned (FIMA)**! Modern PWRs achieve discharge burnups of **$45\text{–}55\text{ GWd/tHM}$** ($\sim 5\%$ FIMA).

### Coupled Depletion System (Generalized Bateman Matrix)
Adding neutron absorption and transmutation rates $\sigma_{x,i}\phi$ to the radioactive decay matrix of Chapter 02 gives the **depletion equation**:

$$\frac{d\mathbf{N}}{dt} = \left[\mathbf{A}_{\text{decay}} + \phi(t)\,\mathbf{T}_{\text{xs}}\right]\mathbf{N}(t)$$

For the principal uranium–plutonium chain:
$${}^{238}\text{U} \xrightarrow{(n,\gamma)} {}^{239}\text{U} \xrightarrow[\beta^-]{23.5\text{ m}} {}^{239}\text{Np} \xrightarrow[\beta^-]{2.36\text{ d}} {}^{239}\text{Pu} \xrightarrow{(n,\gamma)} {}^{240}\text{Pu} \xrightarrow{(n,\gamma)} {}^{241}\text{Pu} \xrightarrow{(n,\gamma)} {}^{242}\text{Pu}$$

Ignoring the short intermediate decays, $^{239}\text{Pu}$ concentration evolves in flux $\phi$ as:

$$\frac{dN_{49}}{dt} = \sigma_{c,28} N_{28} \phi - \sigma_{a,49} N_{49} \phi \implies N_{49}(\Phi) \approx \frac{\sigma_{c,28}}{\sigma_{a,49}} N_{28}\left(1 - e^{-\sigma_{a,49}\Phi}\right)$$

where $\Phi = \int \phi\,dt$ is the **neutron fluence** ($\text{n/cm}^2$). Notice that $^{239}\text{Pu}$ approaches an equilibrium plateau $N_{49,\text{eq}} \approx \frac{\sigma_{c,28}}{\sigma_{a,49}} N_{28}$ where breeding balances destruction!

---

## 3. Conversion Ratio ($C$), Breeding Ratio ($\text{BR}$) & Doubling Time

The instantaneous **Conversion Ratio** (called **Breeding Ratio** when $\ge 1$) is the ratio of fissile nuclei created to fissile nuclei destroyed:

$$C \equiv \frac{\text{Rate of fissile production}}{\text{Rate of fissile destruction}} = \frac{\Sigma_{c,\text{fertile}}}{\Sigma_{a,\text{fissile}}}$$

What is the fundamental physical criterion for **breeding ($C > 1$)**? Out of the $\eta$ fission neutrons born per neutron absorbed in fissile fuel:
- $1$ neutron is mandatory to sustain the chain reaction ($k_{\text{eff}} = 1$).
- $L_{\text{par}}$ neutrons are lost to parasitic absorption in coolant, structure, fission products, and core leakage.
- The remaining $\eta - 1 - L_{\text{par}}$ neutrons can be captured in fertile $^{238}\text{U}$ or $^{232}\text{Th}$ to breed new fissile atoms!

Therefore, net breeding requires:

$$\boxed{\text{BR} = \eta - 1 - L_{\text{par}} > 1 \quad \Longleftrightarrow \quad \eta > 2 + L_{\text{par}}}$$

### Why Plutonium Breeding Requires a FAST Spectrum, While Thorium Breeds in a THERMAL Spectrum!

| Fissile Nuclide | Thermal $\eta$ ($0.0253\text{ eV}$) | Fast $\eta$ ($\sim 0.5\text{ MeV}$) | Breeding Potential |
| :--- | :---: | :---: | :--- |
| $^{233}\text{U}$ (from $^{232}\text{Th}$) | **$2.29$** | $2.35$ | **Thermal & Fast Breeder!** (MSR, LWBR) |
| $^{235}\text{U}$ | $2.08$ | $2.10$ | Marginal (high $\alpha = \sigma_c/\sigma_f$ in epithermal) |
| $^{239}\text{Pu}$ (from $^{238}\text{U}$) | $2.11$ (drops to $1.85$ at $580\text{ K}$!) | **$2.60\text{–}2.90$** | **Superior Fast Breeder!** (SFR, LFR) |

Because $^{239}\text{Pu}$ has a large capture-to-fission ratio $\alpha = \sigma_\gamma/\sigma_f \approx 0.36$ at thermal energies (and a nasty $0.3\text{ eV}$ capture resonance), its thermal $\eta$ falls below $2.0$ in hot LWRs—making a thermal U–Pu breeder impossible. Above $100\text{ keV}$, however, $\alpha({}^{239}\text{Pu})$ plunges below $0.10$ and $\eta$ skyrockets past **$2.7$**, giving Sodium-Cooled Fast Reactors (SFRs) comfortable breeding ratios of $1.15\text{–}1.30$ and **compound doubling times** of $12\text{–}25\text{ years}$!

---

## 4. Burnable Absorbers & Reactivity Swing Compensation

To run an 18-month PWR cycle without exceeding the BOC soluble boron limit (Chapter 11), designers mix **burnable poisons** into selected fuel rods:
- **Gadolinia ($\text{UO}_2\text{–Gd}_2\text{O}_3$, $4\text{–}10\text{ wt\%}$):** $^{155}\text{Gd}$ ($61{,}000\text{ b}$) and $^{157}\text{Gd}$ ($254{,}000\text{ b}$) burn out smoothly like an onion layer from the pellet exterior inward!
- **IFBA ($\text{ZrB}_2$ coating on $\text{UO}_2$ pellets):** Thin $^{10}\text{B}$ layer burns away cleanly by mid-cycle with minimal residual end-of-cycle reactivity penalty.

---

## 5. Worked Problems

### Problem 13.1 · PWR Core Heavy-Metal Inventory & Discharge Burnup
**Statement:** An HPR1000 PWR operates at $3150\text{ MW}_{\text{th}}$ with $177$ fuel assemblies holding a total initial heavy metal mass of $88.5\text{ tHM}$. Fuel stays in the core for three $18$-month cycles (capacity factor $92\%$, $503$ effective full-power days per cycle). Compute the average specific power ($\text{kW/kgHM}$) and average discharge burnup ($\text{GWd/tHM}$).

**Solution:**
1. Specific power:
   $$p_{\text{sp}} = \frac{3150 \times 10^3\text{ kW}}{88{,}500\text{ kgHM}} = \mathbf{35.59\text{ kW/kgHM}}$$
2. Total effective full-power days across 3 cycles: $T_{\text{EFPD}} = 3 \times 503 = 1509\text{ d}$.
3. Discharge burnup:
   $$B = p_{\text{sp}} \cdot T_{\text{EFPD}} = 35.59 \times 1509 \text{ MWd/tHM} = 53{,}710\text{ MWd/tHM} = \mathbf{53.7\text{ GWd/tHM}}$$

### Problem 13.2 · Conversion Ratio & Fuel Utilization Enhancement
**Statement:** A thermal PWR has an average conversion ratio $C = 0.60$. If $1\text{ kg}$ of $^{235}\text{U}$ is consumed, how much total fissile material is effectively burned across recursive conversions (ignoring fission-product reactivity limits), and what happens as $C \to 1$?

**Solution:**
Each atom burned creates $C$ new fissile atoms, which upon burning create $C^2$ more, forming a geometric series:
$$\text{Total fissile burned per unit initial fissile} = 1 + C + C^2 + \dots = \frac{1}{1 - C}$$
At $C = 0.60$: $\dfrac{1}{1 - 0.60} = \mathbf{2.5\times}$ initial fissile utilization (though once-through LWRs use only $\sim 0.6\%$ of mined natural uranium). When $C \ge 1$ in a closed-cycle fast breeder, the series diverges—unlocking **$> 60\times$** more energy from the *same* mined uranium by converting virtually all $^{238}\text{U}$ into fuel!
