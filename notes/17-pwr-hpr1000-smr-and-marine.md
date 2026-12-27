# Chapter 17 · Pressurized Water Reactors (HPR1000 / 华龙一号), SMRs & Marine Nuclear Propulsion
# 第十七章 · 压水堆（华龙一号 HPR1000）、小型模块化堆（SMR）与舰船核动力

> **Tier:** V · Modern & Advanced Systems | **Prerequisites:** Chapters 05–15  
> **Canonical Sources:** Lamarsh & Baratta Ch. 4 & 8; Stacey Ch. 1–7; IAEA ARIS HPR1000 & ACP100 Design Documents  
> **Academic Context:** Harbin Engineering University ("三海一核" — Marine & Nuclear Engineering Synthesis)

---

## 1. Physical Intuition

The neutronic and kinetic principles derived in Chapters 01–16—from $^{238}\text{U}$ Doppler broadening and water-reflector thermal peaking to soluble boron MTC ceilings, xenon axial offset control, and 3-batch low-leakage loading—govern the core design of **Generation-III+ Pressurized Water Reactors (PWRs)** such as **HPR1000 (华龙一号)**, integral **Small Modular Reactors (SMRs)** such as **ACP100 (玲龙一号)**, and **marine nuclear propulsion plants** powering nuclear icebreakers and naval vessels.

---

## 2. HPR1000 (华龙一号) Core Neutronics & Defense-in-Depth Architecture

Developed independently by CNNC/CGN, **HPR1000** exemplifies Gen-III+ PWR engineering:

| Design Parameter | HPR1000 (华龙一号) Specification | Underlying Reactor Physics Rationale |
| :--- | :--- | :--- |
| **Thermal / Net Electric Power** | $3150\text{ MW}_{\text{th}}$ / $1170\text{ MW}_{\text{e}}$ ($\eta_{\text{th}} \approx 37.1\%$) | Balanced thermal efficiency & core safety margin |
| **Core Assembly Loading** | **$177$ CF3 fuel assemblies** ($17\times 17$, $264$ pins/asm) | Lower average linear power ($17.95\text{ kW/m}$) vs. 157-asm designs $\implies$ larger LOCA & DNBR margin! |
| **Operating Pressure / Coolant $T$** | $15.5\text{ MPa}$ / $T_{\text{in}} = 291.5^\circ\text{C}$, $T_{\text{out}} = 327.7^\circ\text{C}$ | Subcooled liquid prevents bulk boiling ($T_{\text{sat}} = 344.8^\circ\text{C}$) |
| **Fuel & Cycle Length** | $\text{UO}_2$ ($2.2\text{–}4.45\text{ wt\%}$) + $\text{Gd}_2\text{O}_3$, **18-month cycle** | Low-leakage 3-batch loading; $\text{Gd}_2\text{O}_3$ caps BOC boron so $\alpha_M < 0$ |
| **Control & Safety Philosophy** | **Active + Passive Safety** (3 redundant active trains + passive containment heat removal + core catcher / IVR) | Core Damage Frequency $\text{CDF} < 10^{-6}/\text{reactor-year}$; double containment withstands large aircraft impact |

### Primary Loop Two-Circuit Isolation
Pressurized primary water absorbs fission heat in the RPV, transfers heat across U-tube **Steam Generators (SG)** to a clean secondary loop that drives the turbine, and maintains pressure via a **Pressurizer** (electric heaters + spray nozzles). Keeping radioactive primary water (containing $^{16}\text{N}$ and trace tritium/corrosion products) strictly sealed inside containment simplifies turbine maintenance compared to direct-cycle BWRs.

---

## 3. Small Modular Reactors (SMRs): Integral PWRs (ACP100 / 玲龙一号)

**Integral PWR SMRs** (such as CNNC's **ACP100 / 玲龙一号**, $385\text{ MW}_{\text{th}} / 125\text{ MW}_{\text{e}}$, under construction in Changjiang, Hainan) revolutionize LWR safety by placing the **entire primary system—core, once-through steam generators, pressurizer, and control rod drives—inside ONE single compact pressure vessel**:
- **Eliminates Large-Break LOCA by design:** There are *no* large primary coolant hot-leg or cold-leg pipes capable of double-ended guillotine rupture!
- **Higher surface-to-volume ratio:** Enables natural-circulation passive decay heat removal for $> 72$ hours with zero AC power or operator intervention.
- **Neutronics trade-off:** Compact cores ($H \approx 2.15\text{ m}$) experience higher neutron leakage ($B_g^2$ larger), requiring slightly higher $^{235}\text{U}$ enrichment ($\le 4.95\%$) and heavy stainless-steel/water neutron reflectors.

---

## 4. Marine Nuclear Propulsion & Harbin Engineering University ("三海一核")

Marine reactors powering nuclear icebreakers (e.g., RITM-200) and naval propulsion vessels operate under **radically more demanding physics constraints** than baseload grid PWRs:

1. **Soluble-Boron-Free Operation:** Marine cores generally avoid soluble boric acid (eliminating bulky chemical volume control systems and guaranteeing a strongly negative $\alpha_M$ at all times!), relying instead on dense burnable poisons and high-worth control rod arrays.
2. **Rapid Load-Following & Xenon Override Capability:** A ship shifting abruptly from $100\%$ full ahead to $10\%$ harbor standby (or recovering immediately after an emergency trip!) experiences a fierce $^{135}\text{Xe}$ buildup (Chapter 12). Marine cores therefore load higher fuel enrichment to maintain **zero xenon dead-time** throughout core life!
3. **Ship Motion & Coupled Thermal-Hydraulics (Rolling, Pitching, Heaving):** Ocean waves impose time-varying body forces $\mathbf{g}_{\text{eff}}(t)$ on natural-circulation loops and two-phase subcooled boiling—modifying void distribution and reactivity feedback dynamically, a signature research frontier at **Harbin Engineering University (哈尔滨工程大学)**!
4. **Compact Shielding & Core Longevity:** Multi-layer steel-water-polyethylene-lead biological shields minimize hull displacement while protecting crew quarters; long-life cores stretch refueling intervals to $7\text{–}30+$ years.

---

## 5. Worked Problems

### Problem 17.1 · Primary Coolant Mass Flow Rate in HPR1000
**Statement:** HPR1000 generates $P_{\text{th}} = 3150\text{ MW}_{\text{th}}$ with coolant entering at $291.5^\circ\text{C}$ and exiting at $327.7^\circ\text{C}$ ($15.5\text{ MPa}$, average specific heat $c_p \approx 5.60\text{ kJ}\cdot\text{kg}^{-1}\cdot\text{K}^{-1}$). Calculate the total primary coolant mass flow rate $\dot{m}$ ($\text{kg/s}$) and flow per loop across its 3 primary coolant loops.

**Solution:**
1. Core temperature rise: $\Delta T = 327.7 - 291.5 = 36.2\text{ K}$.
2. Total mass flow rate:
   $$\dot{m} = \frac{P_{\text{th}}}{c_p\,\Delta T} = \frac{3.150 \times 10^6\text{ kW}}{5.60\text{ kJ/(kg}\cdot\text{K)} \times 36.2\text{ K}} = \mathbf{15{,}539\text{ kg/s}} \;\left(\approx 55{,}940\text{ t/h}\right)$$
3. Flow per primary loop (3 loops): $\dot{m}_{\text{loop}} = \mathbf{5{,}180\text{ kg/s}}$.

### Problem 17.2 · Subcooling Margin & Pressurizer Design
**Statement:** At $15.5\text{ MPa}$, water saturation temperature is $T_{\text{sat}} = 344.8^\circ\text{C}$. What is the bulk exit subcooling margin in HPR1000 ($T_{\text{out}} = 327.7^\circ\text{C}$), and why does a PWR not operate at $20\text{ MPa}$ instead?

**Solution:**
1. Exit subcooling margin: $\Delta T_{\text{sub}} = 344.8 - 327.7 = \mathbf{17.1\text{ K}}$.
2. Although higher pressure raises $T_{\text{sat}}$ and Carnot efficiency, RPV wall thickness scales linearly with pressure ($\delta_{\text{wall}} \propto P R / \sigma_{\text{yield}}$, already $\sim 220\text{ mm}$ at $15.5\text{ MPa}$), and near water's critical point ($22.06\text{ MPa}, 374^\circ\text{C}$) latent heat of vaporization vanishes. Thus $15.5\text{ MPa}$ represents the classic global engineering optimum for PWRs!
