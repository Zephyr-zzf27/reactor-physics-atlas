# Chapter 18 · Generation-IV Reactors (HTGR, SFR, MSR) & Fusion–Fission Hybrids
# 第十八章 · 第四代先进核反应堆（高温气冷堆、钠冷快堆、熔盐堆）与聚变–裂变混合堆

> **Tier:** V · Modern & Advanced Systems | **Prerequisites:** Chapters 01, 04, 11, 13, 16  
> **Canonical Sources:** Stacey Ch. 1 & 7; GIF Generation-IV Technology Roadmap; IAEA HTR-PM & TMSR Reports  
> **Atlas Map:** ![18-Chapter Curriculum Architecture](../assets/figures/06-curriculum-dag.svg)

---

## 1. Physical Intuition

Conventional light-water reactors (PWRs/BWRs) utilize $< 1\%$ of mined natural uranium, operate at $\sim 320^\circ\text{C}$ (limiting thermal efficiency to $\sim 35\text{–}37\%$ and excluding high-temperature industrial process heat), and require pressurized vessels and active decay-heat cooling. **Generation-IV reactor systems**—and ultimately **Fusion / Fusion–Fission Hybrids**—overcome these boundaries by escaping water altogether, deploying helium gas, liquid sodium/lead, or molten fluoride salts to unlock **walk-away inherent safety**, **$45\text{–}50\%$ thermal efficiency**, **closed actinide breeding ($60\times$ uranium utilization)**, and **minor actinide transmutation**!

---

## 2. High-Temperature Gas-Cooled Reactors (HTGR — China's HTR-PM!)

In December 2023, China's **HTR-PM** at Shidao Bay (Shandong) became the **world's first commercial Generation-IV nuclear power plant** ($2 \times 250\text{ MW}_{\text{th}}$ pebble-bed modules driving one $210\text{ MW}_{\text{e}}$ steam turbine):
- **TRISO Fuel Particles:** Sub-millimeter $\text{UO}_2$ kernels encased in four ceramic layers (porous buffer carbon, inner PyC, **SiC pressure vessel**, outer PyC) embedded inside $6\text{ cm}$ graphite fuel pebbles—retaining fission products reliably up to **$1620^\circ\text{C}$**!
- **Inherent Walk-Away Safety:** Low core power density ($\sim 3.2\text{ MW/m}^3$, $30\times$ lower than a PWR!), huge graphite heat capacity, and tall slender geometry guarantee that even in a total loss of helium coolant with zero power, passive conduction and thermal radiation limit peak fuel temperature strictly below $1600^\circ\text{C}$—making core meltdown physically impossible!
- **High-Temperature Heat ($750\text{–}950^\circ\text{C}$):** Enables $42\text{–}48\%$ electricity efficiency, green hydrogen production (sulfur-iodine / high-temperature electrolysis), and industrial steam decarbonization.

---

## 3. Sodium-Cooled Fast Reactors (SFR — CFR-600 / BN-800)

Removing the moderator completely shifts the neutron spectrum to $\bar{E} \sim 0.2\text{–}0.5\text{ MeV}$ using liquid sodium ($^{23}\text{Na}$, boiling point $883^\circ\text{C}$ at **atmospheric pressure**!):
- **Breeding & Waste Burning:** As proved in Chapter 13, $\eta({}^{239}\text{Pu}) \approx 2.7$ in a fast spectrum yields **Breeding Ratios of $1.15\text{–}1.30$**—converting depleted $^{238}\text{U}$ tailings into millennia of carbon-free energy while fissioning long-lived minor actinides ($^{237}\text{Np}, {}^{241}\text{Am}, {}^{244}\text{Cm}$), slashing spent-fuel radiotoxicity lifetime from $300{,}000\text{ years}$ down to $\sim 300\text{ years}$!
- **Fast Kinetics & Sodium Void Caution:** Prompt generation time drops to $\Lambda \approx 0.4\,\mu\text{s}$ and $\beta_{\text{eff}} \approx 350\text{ pcm}$ (Pu fuel); sodium boiling can create a **positive void coefficient** in large cores due to spectrum hardening, mitigated by pancake core geometry ($H/D \approx 0.4$) that boosts fast axial leakage!

---

## 4. Molten Salt Reactors (MSR — Thorium TMSR-LF1)

Dissolving fissile/fertile fuel directly into a liquid fluoride salt ($\text{LiF–BeF}_2\text{–ThF}_4\text{–UF}_4$ at atmospheric pressure, $650\text{–}700^\circ\text{C}$, pioneered by ORNL's MSRE and revived by China's **TMSR-LF1** in Wuwei, Gansu):
- **Thermal Thorium Breeding:** $^{232}\text{Th}(n,\gamma){}^{233}\text{Th} \xrightarrow{22\text{ m}} {}^{233}\text{Pa} \xrightarrow{27\text{ d}} {}^{233}\text{U}$ achieves $\eta({}^{233}\text{U}) = 2.29 > 2$ in a thermal graphite-moderated spectrum!
- **Online Xenon Sparging & Freeze-Plug Safety:** Bubbling helium gas continuously strips $^{135}\text{Xe}$ right out of the liquid fuel (virtually eliminating the Xenon pit!), while a passively cooled **freeze plug** melts upon overheating to drain the entire liquid core by gravity into subcritical passively cooled dump tanks!
- **Unique Kinetics Twist:** Because liquid fuel circulates through external heat exchangers, a fraction of delayed neutron precursors decay *outside* the core, reducing effective $\beta_{\text{eff}}$!

---

## 5. Nuclear Fusion & Fusion–Fission Hybrids

While fission splits heavy actinides, **Deuterium–Tritium (D–T) Fusion** merges light isotopes:

$${}^{2}_{1}\text{H} + {}^{3}_{1}\text{H} \longrightarrow {}^{4}_{2}\text{He}\;(3.52\text{ MeV}) + {}^{1}_{0}n\;(14.07\text{ MeV}), \qquad Q = +17.59\text{ MeV}$$

Self-sustaining burning plasma demands exceeding the **Lawson Triple Product Criterion** ($T \approx 15\text{ keV}$):

$$n\, T\, \tau_E \ge 3 \times 10^{21}\text{ keV}\cdot\text{s}\cdot\text{m}^{-3}$$

And tritium ($T_{1/2} = 12.3\text{ y}$) does not exist in nature, requiring a **Lithium Breeding Blanket** with Tritium Breeding Ratio $\text{TBR} > 1.05$:
$${}^{6}\text{Li} + n \to {}^{4}\text{He} + {}^{3}\text{H}\; (+4.78\text{ MeV}), \qquad {}^{7}\text{Li} + n \to {}^{4}\text{He} + {}^{3}\text{H} + n'\; (-2.47\text{ MeV})$$

### Fusion–Fission Hybrid Reactors
Surrounding a subcritical ($k_{\text{eff}} \approx 0.90\text{–}0.95$) actinide fission blanket with a $14.1\text{ MeV}$ D–T fusion neutron source (requiring far lower plasma gain $Q_{\text{plasma}} \approx 1\text{–}2$ than pure fusion!) multiplies each fusion neutron by $M = \frac{1}{1 - k_{\text{eff}}} \approx 10\text{–}20$ and boosts thermal energy gain by **$50\text{–}100\times$**—combining **absolute subcritical criticality safety** with unprecedented minor-actinide transmutation and fissile fuel breeding!

---

## 6. Comparative Generation-IV & Frontier Reactor Matrix

| System | Neutron Spectrum | Coolant / Pressure | Outlet Temp ($^\circ\text{C}$) | Fuel Cycle Role | Reference Demonstrator |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **HTGR** | Thermal (Graphite) | $\text{He}$ ($7\text{ MPa}$) | $750\text{–}950$ | Process heat, $\text{H}_2$, passive decay heat removal | **HTR-PM** (China, commercial) |
| **SFR** | Fast | Liquid $\text{Na}$ ($0.1\text{ MPa}$) | $510\text{–}550$ | U–Pu breeding & MA burning | **CFR-600** (China), BN-800 |
| **MSR** | Thermal / Fast | Molten Fluoride/Chloride ($0.1\text{ MPa}$) | $650\text{–}750$ | Thorium breeding, online Xe removal | **TMSR-LF1** (China) |
| **LFR** | Fast | Liquid $\text{Pb}$ / $\text{Pb–Bi}$ ($0.1\text{ MPa}$) | $480\text{–}570$ | Inert coolant (no $\text{Na–H}_2\text{O}$ reaction) | BREST-OD-300, CLEAR |
| **Fusion–Fission Hybrid** | $14.1\text{ MeV}$ + Fast/Thermal | $\text{He}$ / $\text{LiPb}$ / Salt | $500\text{–}700$ | Subcritical waste burner & fuel factory | CFETR / Hybrid studies |

---

## 7. Worked Problems

### Problem 18.1 · Energy Multiplication in a Subcritical Fusion–Fission Hybrid Blanket
**Statement:** A D–T fusion core produces $P_{\text{fus}} = 100\text{ MW}$ ($80\%$ carried by $14.1\text{ MeV}$ neutrons) surrounded by a subcritical $^{238}\text{U}$/TRU blanket with $k_{\text{eff}} = 0.92$ and $\nu = 2.9$. Estimate the blanket fission thermal power $P_{\text{fis}}$ and total system energy multiplication factor $M_E = (P_{\text{fus}} + P_{\text{fis}}) / P_{\text{fus}}$.

**Solution:**
1. Fusion neutron source rate ($E_{\text{fus}} = 17.59\text{ MeV} = 2.818 \times 10^{-12}\text{ J}$ per D–T reaction):
   $$S_n = \frac{100 \times 10^6\text{ W}}{2.818 \times 10^{-12}\text{ J}} = 3.549 \times 10^{19}\text{ n/s}$$
2. Total fissions per source neutron in a subcritical multiplying medium ($k_{\text{eff}} = 0.92$):
   $$F_{\text{per } n} = \frac{k_{\text{eff}}}{\nu (1 - k_{\text{eff}})} = \frac{0.92}{2.9 \times 0.08} = 3.966\text{ fissions per fusion neutron}$$
3. Blanket fission power ($200\text{ MeV} = 3.204 \times 10^{-11}\text{ J/fiss}$):
   $$P_{\text{fis}} = 3.549 \times 10^{19} \times 3.966 \times 3.204 \times 10^{-11}\text{ W} = \mathbf{4{,}509\text{ MW}_{\text{th}}}$$
   $$M_E = \frac{100 + 4509}{100} = \mathbf{46.1\times}$$
   Even a modest $Q_{\text{plasma}} = 1$ fusion driver turns into a $4.6\text{ GW}_{\text{th}}$ deeply subcritical power & waste-transmutation powerhouse!

### Problem 18.2 · Carnot Efficiency Leap: PWR vs. HTGR
**Statement:** Compare the ideal Carnot thermal efficiency $\eta_C = 1 - T_C / T_H$ of a PWR ($T_H = 325^\circ\text{C}$) against a high-temperature HTGR ($T_H = 850^\circ\text{C}$), both rejecting heat to $T_C = 30^\circ\text{C}$ ($303.15\text{ K}$).

**Solution:**
- **PWR ($T_H = 598.15\text{ K}$):** $\eta_C = 1 - \dfrac{303.15}{598.15} = \mathbf{49.3\%}$ (practical Rankine $\approx 36\text{–}37\%$).
- **HTGR ($T_H = 1123.15\text{ K}$):** $\eta_C = 1 - \dfrac{303.15}{1123.15} = \mathbf{73.0\%}$ (practical Brayton / superheated steam $\approx 45\text{–}50\%$), cutting cooling water rejection by nearly $40\%$ per $\text{MW}_{\text{e}}$ generated!
