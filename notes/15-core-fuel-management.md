# Chapter 15 · Core Fuel Management, Out-In / Low-Leakage Loading & Power Peaking Factors ($F_q, F_{\Delta H}$)
# 第十五章 · 堆芯燃料管理、由外向内/低泄漏装载与功率峰因子

> **Tier:** IV · Core Design & Transport | **Prerequisites:** Chapters 09, 13, 14  
> **Canonical Sources:** Stacey Ch. 7; Duderstadt & Hamilton Ch. 15; Lamarsh & Baratta Ch. 7–8  
> **Solver Reference:** [`solvers/diffusion_2g.py`](../solvers/diffusion_2g.py) (`peaking_factor` $F_{xy}$ calculation)

---

## 1. Physical Intuition

In a bare uniform cylindrical reactor, the center fuel pin burns $3.64\times$ hotter than the average fuel pin (Chapter 07)—forcing you to throttle the entire plant down to less than a third of its thermal potential just to keep the single hottest pin from melting! **In-Core Fuel Management** solves this by orchestrating a 3D nuclear chess game across multi-batch refueling cycles: placing fresh, once-burned, and twice-burned assemblies (plus burnable absorbers) into strategic checkerboard loading patterns that simultaneously **flatten core power** ($F_q \lesssim 2.3$), **minimize fast neutron leakage** onto the Reactor Pressure Vessel (RPV) weld beltline, and **maximize discharge burnup**!

---

## 2. Thermal-Hydraulic Power Peaking Factors ($F_q, F_{\Delta H}, F_z$)

Commercial PWR safety analyses strictly bound three dimensionless peaking factors:

1. **Heat Flux Hot Channel Factor (Total Peaking Factor $F_q$):**
   $$F_q \equiv \frac{q'''_{\max}(r, \theta, z)}{\bar{q}'''} = \frac{q'_{\max}(r, \theta, z)}{\bar{q}'}$$
   Directly governs **peak fuel centerline temperature** ($T_{\text{CL}} < T_{\text{melt}} \approx 2800^\circ\text{C}$ for fresh $\text{UO}_2$) and Peak Cladding Temperature (PCT $< 1204^\circ\text{C}$) during a Loss-of-Coolant Accident (LOCA). Typical PWR limit: **$F_q \le 2.30\text{–}2.60$**.

2. **Nuclear Enthalpy Rise Hot Channel Factor ($F_{\Delta H}^N$):**
   $$F_{\Delta H}^N \equiv \frac{\max_{x,y} \int_0^H q'(x, y, z)\,dz}{\frac{1}{N_{\text{pins}}}\sum \int_0^H q'(x, y, z)\,dz}$$
   Measures the total integrated power of the single hottest fuel rod relative to the core average rod; directly governs **Departure from Nucleate Boiling Ratio (DNBR)** ($> 1.30$). Typical PWR limit: **$F_{\Delta H}^N \le 1.55\text{–}1.65$**.

3. **Separable Factorization:**
   $$F_q \approx F_{xy} \cdot F_z \cdot F_{\text{eng}} = F_{\Delta H}^N \cdot F_z \cdot F_{\text{eng}}$$
   where $F_z$ is the axial peaking factor (typically $1.20\text{–}1.45$, flattened by axial enrichment blankets and burnup!) and $F_{\text{eng}} \approx 1.03$ accounts for manufacturing tolerances in pellet density and enrichment.

---

## 3. Multi-Batch Refueling Economics (Linear Reactivity Model)

Suppose an assembly's infinite multiplication factor declines linearly with burnup $B$: $\rho(B) = \rho_0 - A B$. In a single-batch core ($n = 1$), criticality ends when $\rho(B_1) = 0 \implies B_1 = \rho_0 / A$.

Now split the core into **$n$ equal batches** shuffled each cycle (at EOC, batches sit at burnups $B_c, 2 B_c, \dots, n B_c$). Requiring core-average reactivity $\bar{\rho}_{\text{EOC}} = 0$:

$$\frac{1}{n}\sum_{k=1}^{n} \left(\rho_0 - A k B_c\right) = 0 \implies \rho_0 - A B_c \frac{n + 1}{2} = 0$$

Therefore, the **discharge burnup** $B_d = n B_c$ increases by the famous **Driscoll Multi-Batch Gain Factor**:

$$\boxed{B_d(n) = \left(\frac{2n}{n + 1}\right) B_1}$$

| Number of Batches $n$ | Discharge Burnup Gain $B_d / B_1$ | Cycle Length $B_c / B_1$ | Industrial Practice |
| :---: | :---: | :---: | :--- |
| $1$ (Single batch) | $1.000$ | $1.000$ | Naval / research cores |
| $2$ | $1.333$ | $0.667$ | Older 12-month LWRs |
| **$3$ (Standard PWR)** | **$1.500$** | **$0.500$** | **HPR1000 / AP1000 18-month cycle!** |
| $4$ | $1.600$ | $0.400$ | High-burnup 12-month cycles |
| $\infty$ (Continuous) | $2.000$ | $0$ | CANDU / HTGR pebble-bed online refueling! |

---

## 4. Out-In vs. Low-Leakage Loading Patterns (L3P)

1. **Classical Out-In (Fresh Fuel on Periphery):**
   - Places fresh high-enrichment assemblies on the outer ring and burned assemblies in an interior checkerboard.
   - *Pros:* Automatically achieves ultra-flat radial power ($F_{\Delta H}$ low) with minimal burnable poisons.
   - *Cons:* High radial fast-neutron leakage ($\sim 4\%$ reactivity waste) AND intense fast-neutron fluence ($E > 1\text{ MeV}$) bombarding the RPV steel vessel, accelerating irradiation embrittlement ($\Delta \text{RT}_{\text{NDT}}$)!

2. **Modern Low-Leakage Loading Pattern (L3P / In-Out):**
   - Places **twice-burned** low-reactivity assemblies around the core periphery to act as a **neutron shield**, protecting the RPV for a $60\text{–}80$ year design lifetime!
   - Loads **fresh assemblies** into the interior ring, tamed by $\text{Gd}_2\text{O}_3$ or $\text{ZrB}_2$ burnable absorbers to suppress local power peaks.
   - *Result:* Cuts fast RPV fluence by **$30\text{–}50\%$** AND recovers **$\sim 1.5\text{–}2\%$ fuel cycle cost savings** via reduced neutron leakage!

---

## 5. Worked Problems

### Problem 15.1 · Peak Linear Heat Generation Rate (LHGR) in HPR1000
**Statement:** An HPR1000 core ($P = 3150\text{ MW}_{\text{th}}$) contains $177$ assemblies, each a $17 \times 17$ lattice with $264$ fuel rods of active height $H = 3.658\text{ m}$ (with $97.4\%$ of fission energy deposited inside fuel rods). Calculate the core-average linear heat generation rate $\bar{q}'$ ($\text{kW/m}$) and the maximum allowable peak LHGR $q'_{\max}$ if $F_q = 2.45$.

**Solution:**
1. Total active fuel rod length:
   $$L_{\text{tot}} = 177 \times 264 \times 3.658\text{ m} = 1.7093 \times 10^5\text{ m}$$
2. Core-average LHGR:
   $$\bar{q}' = \frac{0.974 \times 3.150 \times 10^6\text{ kW}}{1.7093 \times 10^5\text{ m}} = \mathbf{17.95\text{ kW/m}} \;(179.5\text{ W/cm})$$
3. Peak LHGR at $F_q = 2.45$:
   $$q'_{\max} = 2.45 \times 17.95 = \mathbf{43.98\text{ kW/m}} \;(440\text{ W/cm})$$
   *(Safely below the $\text{UO}_2$ centerline-melting threshold of $\sim 65\text{–}70\text{ kW/m}$!)*

### Problem 15.2 · 3-Batch vs. 1-Batch Enrichment & Burnup Economics
**Statement:** A single-batch core reaches $B_1 = 36\text{ GWd/tHM}$. What equilibrium discharge burnup and cycle burnup does the identical fuel reach in a 3-batch PWR refueling scheme versus continuous online pebble-bed refueling?

**Solution:**
- **3-Batch PWR:** $B_d(3) = \dfrac{2(3)}{3+1}(36) = 1.5 \times 36 = \mathbf{54.0\text{ GWd/tHM}}$, cycle burnup $B_c = \mathbf{18.0\text{ GWd/tHM}}$.
- **Continuous Online ($n \to \infty$):** $B_d(\infty) = 2.0 \times 36 = \mathbf{72.0\text{ GWd/tHM}}$—doubling energy extracted per kilogram of enriched uranium!
