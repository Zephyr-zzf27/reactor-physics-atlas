/* ============================================================================
   Reactor Physics Atlas — Neutronics & Kinetics Workbench Engine
   Zero external CDN dependencies · Real-time numerical solvers in Vanilla JS
   ============================================================================ */

(function () {
  "use strict";

  // --------------------------------------------------------------------------
  // 1. Bilingual UI Dictionary (EN / 中文)
  // --------------------------------------------------------------------------
  const I18N = {
    en: {
      pageTitle: "Reactor Physics Atlas · Neutronics & Kinetics Workbench",
      portalLink: "Zephyr-zzf27",
      portalBackTitle: "Back to Zephyr-zzf27 Portal",
      brandTitle: "Reactor Physics Atlas",
      langTitle: "Switch to Chinese (中文)",
      themeTitle: "Toggle Light / Matte Dark Theme",
      themeDark: "☾ Dark",
      themeLight: "☀ Light",
      tabCore: "2D Core Criticality",
      tabKinetics: "Kinetics & Xenon",
      tabAtlas: "18-Chapter Atlas",
      tabRef: "Reference & Calc",
      kpiKeff: "Effective Multiplication k_eff",
      kpiRho: "Core Reactivity ρ",
      kpiPeaking: "Radial Peaking Factor F_xy",
      kpiSolver: "25×25 Two-Group FD Solver",
      coreParamsTitle: "Core Parameters",
      pillPwr2g: "PWR 2G",
      lblEnrichment: "²³⁵U Enrichment (wt%)",
      lblBoron: "Soluble Boron (ppm)",
      lblReflector: "Boundary",
      optReflWater: "H₂O Reflected",
      optReflBare: "Bare Core",
      lblField: "Field",
      fieldPhi2: "φ₂ Thermal",
      fieldPhi1: "φ₁ Fast",
      fieldPower: "Power",
      rodBanksTitle: "Control Rod Banks (Ag–In–Cd)",
      bankA: "Bank A",
      bankB: "Bank B",
      bankC: "Bank C",
      bankD: "Bank D",
      presetsTitle: "Scenarios",
      btnFindCrit: "Critical Boron (k = 1)",
      btnPresetARO: "All Rods Out (ARO)",
      btnPresetTilt: "Stuck Rod Tilt",
      btnPresetAllIn: "All Rods In (ARI)",
      heatmapTitle: "2D Thermal Neutron Flux φ₂(x, y)",
      heatmapSub: "250 × 250 cm (Δx = 10 cm) · Click fuel cell to toggle rod",
      hoverHint: "Hover over grid for cell coordinates and flux",
      sliceTitle: "1D Centerline Profile (y = 0)",
      sliceSub: "Normalized φ₁(x), φ₂(x), and fission power across core–reflector interface",
      legPhi1: "φ₁ Fast",
      legPhi2: "φ₂ Thermal",
      legPower: "Power",
      pkTitle: "Six-Group Point Reactor Kinetics",
      pkSub: "Crank–Nicolson Schur-eliminated solver · Keepin (1965) delayed groups",
      pkPower: "Relative Power n/n₀",
      pkRho: "Net Reactivity ρ",
      pkPeriod: "Inhour Period T",
      pkTime: "Elapsed Time t",
      btnScram: "SCRAM (-$5)",
      btnPkReset: "Reset",
      lblPkExtRho: "External Reactivity (pcm)",
      chkDoppler: "Doppler Fuel Feedback (α_F = -2.5 pcm/K)",
      btnLogScale: "Log Y",
      btnPause: "Running",
      btnPaused: "Paused",
      xeTitle: "¹³⁵I → ¹³⁵Xe Poisoning & Dead-Time",
      xeSub: "T₁/₂ = 6.7 h → 9.2 h · σ_aX = 2.65 Mb",
      xeEq: "Equilibrium |ρ_Xe|",
      xePeak: "Peak Poison |ρ_max|",
      xeTpeak: "Time to Peak",
      xeDead: "Dead-Time Window",
      lblXeFlux: "Pre-Shutdown Thermal Flux φ₀ (×10¹³ n/cm²s)",
      lblXeExcess: "Excess Reactivity Margin (pcm)",
      optXeShutdown: "Shutdown (100% → 0%)",
      optXeLoad: "Load Follow (100% → 50%)",
      optXeStartup: "Startup (0% → 100%)",
      btnToggleDag: "Curriculum Map",
      calcTitle: "Unit & State Converter",
      pillUnits: "SI / CGS",
      textbookTitle: "Primary Textbook Crosswalk",
      pillRefs: "5 References",
      cw1: "Ch. 01–16 · Core Chinese Curriculum",
      cw2: "Ch. 01–08, 10–12, 14, 17",
      cw3: "Ch. 03–16 · Diffusion, Transport, Perturbation, Burnup",
      cw4: "Ch. 09–18 · Multi-Group, Delayed Neutrons, Fuel Cycle & Gen-IV",
      refCheatsheet: "Formula Cheatsheet",
      refGlossary: "Bilingual Glossary (EN / 中文)",
      refGallery: "Vector Figures (6)",
      searchAtlas: "Search 18 chapters, equations, topics...",
      btnPrevCh: "← Prev",
      btnNextCh: "Next →",
      btnPrevFull: "← Previous Chapter",
      btnNextFull: "Next Chapter →",
      calcKeff: "Multiplication Factor k_eff",
      calcThalf: "Half-Life T₁/₂ (hours)",
      calcTemp: "Moderator Temperature T (K)",
      footerName: "Zefeng Zhang (张泽峰 · Zephyr-zzf27)",
      footerAffil: "College of Nuclear Science & Technology, Harbin Engineering University",
      footerTech: "Offline KaTeX & Marked · MIT License",
    },
    zh: {
      pageTitle: "核反应堆物理图谱 · 中子物理与动力学交互工作台",
      portalLink: "Zephyr-zzf27 主页",
      portalBackTitle: "返回 Zephyr-zzf27 学术主页",
      brandTitle: "核反应堆物理图谱",
      langTitle: "切换至英文 (English)",
      themeTitle: "切换浅色纸面 / 哑光深色主题",
      themeDark: "☾ 深色",
      themeLight: "☀ 浅色",
      tabCore: "二维两群堆芯临界",
      tabKinetics: "动力学与氙中毒",
      tabAtlas: "18章图解知识库",
      tabRef: "公式速查与术语",
      kpiKeff: "有效增殖因数 k_eff",
      kpiRho: "堆芯反应性 ρ",
      kpiPeaking: "径向功率峰因子 F_xy",
      kpiSolver: "25×25 两群有限差分求解器",
      coreParamsTitle: "堆芯中子参数",
      pillPwr2g: "压水堆两群",
      lblEnrichment: "²³⁵U 富集度 (wt%)",
      lblBoron: "可溶硼浓度 (ppm)",
      lblReflector: "边界条件",
      optReflWater: "轻水反射层",
      optReflBare: "裸堆",
      lblField: "物理场",
      fieldPhi2: "φ₂ 热群",
      fieldPhi1: "φ₁ 快群",
      fieldPower: "相对功率",
      rodBanksTitle: "控制棒组 (Ag–In–Cd)",
      bankA: "A 棒组",
      bankB: "B 棒组",
      bankC: "C 棒组",
      bankD: "D 棒组",
      presetsTitle: "典型工况",
      btnFindCrit: "临界硼搜索 (k = 1)",
      btnPresetARO: "全棒提出 (ARO)",
      btnPresetTilt: "非对称卡棒倾斜",
      btnPresetAllIn: "全棒插入 (ARI)",
      heatmapTitle: "二维热中子通量分布 φ₂(x, y)",
      heatmapSub: "250 × 250 cm (Δx = 10 cm) · 点击燃料栅格插拔控制棒",
      hoverHint: "悬停网格查看栅元坐标与中子通量",
      sliceTitle: "一维中心线剖面 (y = 0)",
      sliceSub: "堆芯–反射层界面归一化快群 φ₁(x)、热群 φ₂(x) 与裂变功率",
      legPhi1: "φ₁ 快群",
      legPhi2: "φ₂ 热群",
      legPower: "裂变功率",
      pkTitle: "六组缓发中子点堆动力学",
      pkSub: "Crank–Nicolson 舒尔消元隐式求解器 · Keepin (1965) 缓发中子组",
      pkPower: "相对功率 n/n₀",
      pkRho: "净反应性 ρ",
      pkPeriod: "倒时数周期 T",
      pkTime: "模拟时间 t",
      btnScram: "紧急停堆 (-$5)",
      btnPkReset: "重置临界",
      lblPkExtRho: "外部反应性 (pcm)",
      chkDoppler: "燃料多普勒负反馈 (α_F = -2.5 pcm/K)",
      btnLogScale: "对数纵轴",
      btnPause: "运行中",
      btnPaused: "已暂停",
      xeTitle: "¹³⁵I → ¹³⁵Xe 停堆氙中毒与死时间",
      xeSub: "T₁/₂ = 6.7 h → 9.2 h · σ_aX = 2.65 Mb",
      xeEq: "平衡氙价值 |ρ_Xe|",
      xePeak: "峰值中毒 |ρ_max|",
      xeTpeak: "达峰时间",
      xeDead: "死时间窗口",
      lblXeFlux: "停堆前热中子通量 φ₀ (×10¹³ n/cm²s)",
      lblXeExcess: "可用后备反应性裕度 (pcm)",
      optXeShutdown: "满功率停堆 (100% → 0%)",
      optXeLoad: "降功率跟踪 (100% → 50%)",
      optXeStartup: "冷态启动 (0% → 100%)",
      btnToggleDag: "课程依赖图",
      calcTitle: "单位与状态换算器",
      pillUnits: "SI / CGS",
      textbookTitle: "教材与课程映射",
      pillRefs: "5 部经典教材",
      cw1: "第 01–16 章 · 国内核工程核心主干教材",
      cw2: "第 01–08、10–12、14、17 章 · 核工程导论",
      cw3: "第 03–16 章 · 扩散、输运、微扰理论与燃耗分析",
      cw4: "第 09–18 章 · 多群扩散、缓发中子、燃料循环与四代堆",
      refCheatsheet: "核心公式速查",
      refGlossary: "中英双语术语表",
      refGallery: "矢量物理图集 (6)",
      searchAtlas: "检索 18 章专论、方程与术语...",
      btnPrevCh: "← 上一章",
      btnNextCh: "下一章 →",
      btnPrevFull: "← 上一章",
      btnNextFull: "下一章 →",
      calcKeff: "有效增殖因数 k_eff",
      calcThalf: "半衰期 T₁/₂ (小时)",
      calcTemp: "慢化剂温度 T (K)",
      footerName: "张泽峰（Zefeng Zhang · Zephyr-zzf27）",
      footerAffil: "哈尔滨工程大学核科学与技术学院",
      footerTech: "离线 KaTeX 与 Marked 渲染 · MIT 开源协议",
    },
  };

  const _rpaUrlLang = new URLSearchParams(window.location.search).get("lang");
  let currentLang = (_rpaUrlLang === "zh" || _rpaUrlLang === "en") ? _rpaUrlLang : (localStorage.getItem("rpa_lang") || "en");
  let currentTheme = document.documentElement.dataset.theme === "dark" ? "dark" : "light";
  let currentTab = "core";

  // --------------------------------------------------------------------------
  // 2. Archival Publication Canvas Theme & Utilities
  // --------------------------------------------------------------------------
  function getPlotTheme() {
    if (currentTheme === "dark") {
      return {
        bg: "#151820",
        plotBg: "#171A21",
        voidCell: "#111317",
        grid: "#262B35",
        axis: "#495162",
        border: "#2E3440",
        ink: "#ECEEF2",
        secondary: "#B6BDC9",
        muted: "#848D9C",
        prussian: "#7DA6D6",
        prussianFillTop: "rgba(125, 166, 214, 0.20)",
        prussianFillBot: "rgba(125, 166, 214, 0.01)",
        terracotta: "#D98A54",
        terracottaDash: "rgba(217, 138, 84, 0.78)",
        pine: "#4EA88F",
        violet: "#A594D1",
        crimson: "#E06C6C",
        crimsonFill: "rgba(224, 108, 108, 0.24)",
        reflTint: "rgba(125, 166, 214, 0.09)",
        reflEdge: "rgba(125, 166, 214, 0.50)",
        meshStroke: "rgba(255, 255, 255, 0.07)",
        fuelBoundary: "rgba(236, 238, 242, 0.75)",
        sliceDash: "rgba(217, 138, 84, 0.78)",
        rodColor: "#E06C6C",
        rodInnerStroke: "#151820",
        peakFill: "#151820",
        refOneLine: "rgba(78, 168, 143, 0.55)",
      };
    }
    return {
      bg: "#FFFFFF",
      plotBg: "#FAF9F6",
      voidCell: "#F1EFE9",
      grid: "#E2DFD7",
      axis: "#1F2937",
      border: "#CBC6BA",
      ink: "#16181D",
      secondary: "#4B5563",
      muted: "#6B7280",
      prussian: "#123B5D",
      prussianFillTop: "rgba(18, 59, 93, 0.13)",
      prussianFillBot: "rgba(18, 59, 93, 0.01)",
      terracotta: "#9A3412",
      terracottaDash: "rgba(154, 52, 18, 0.78)",
      pine: "#1F6E5C",
      violet: "#5B4B8A",
      crimson: "#B91C1C",
      crimsonFill: "rgba(185, 28, 28, 0.14)",
      reflTint: "rgba(18, 59, 93, 0.055)",
      reflEdge: "rgba(18, 59, 93, 0.45)",
      meshStroke: "rgba(22, 24, 29, 0.10)",
      fuelBoundary: "#16181D",
      sliceDash: "rgba(154, 52, 18, 0.72)",
      rodColor: "#B91C1C",
      rodInnerStroke: "#FFFFFF",
      peakFill: "#FFFFFF",
      refOneLine: "rgba(31, 110, 92, 0.55)",
    };
  }

  // Sequential publication colormaps (aligned with 1D profile: Prussian φ₂, Terracotta φ₁, Pine Power)
  const COLORMAPS = {
    light: {
      phi2: [
        [0.0, [246, 244, 238]],
        [0.22, [213, 224, 234]],
        [0.48, [137, 168, 196]],
        [0.74, [54, 102, 142]],
        [0.9, [18, 59, 93]],
        [1.0, [10, 34, 58]],
      ],
      phi1: [
        [0.0, [248, 245, 240]],
        [0.25, [238, 217, 198]],
        [0.52, [212, 149, 106]],
        [0.78, [154, 52, 18]],
        [1.0, [92, 26, 10]],
      ],
      power: [
        [0.0, [246, 244, 238]],
        [0.24, [205, 224, 217]],
        [0.52, [106, 163, 146]],
        [0.78, [31, 110, 92]],
        [1.0, [15, 61, 51]],
      ],
    },
    dark: {
      phi2: [
        [0.0, [21, 24, 32]],
        [0.25, [30, 48, 72]],
        [0.55, [58, 95, 134]],
        [0.8, [125, 166, 214]],
        [1.0, [216, 230, 245]],
      ],
      phi1: [
        [0.0, [21, 24, 32]],
        [0.25, [62, 34, 24]],
        [0.55, [138, 69, 36]],
        [0.82, [217, 138, 84]],
        [1.0, [242, 216, 190]],
      ],
      power: [
        [0.0, [21, 24, 32]],
        [0.25, [22, 54, 47]],
        [0.55, [42, 108, 92]],
        [0.82, [78, 168, 143]],
        [1.0, [210, 237, 229]],
      ],
    },
  };

  function setupCanvas(canvas) {
    const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
    const rect = canvas.getBoundingClientRect();
    const w = Math.max(10, Math.round(rect.width));
    const h = Math.max(10, Math.round(rect.height));
    if (canvas.width !== Math.round(w * dpr) || canvas.height !== Math.round(h * dpr)) {
      canvas.width = Math.round(w * dpr);
      canvas.height = Math.round(h * dpr);
    }
    const ctx = canvas.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx, w, h };
  }

  function renderMarkdownWithMath(container, rawMd) {
    // Protect display math $$...$$ and inline math $...$ before Marked parses underscores/backslashes
    const mathTokens = [];
    const protect = (text) => {
      // Display math first (ignore escaped \$)
      let out = text.replace(/(?<!\\)\$\$([\s\S]+?)(?<!\\)\$\$/g, (m) => {
        const id = mathTokens.length;
        mathTokens.push(m);
        return `@@MATHBLOCK_${id}@@`;
      });
      // Inline math (avoid currency like $100 or +$0.50 by checking non-space boundary & not purely numeric)
      out = out.replace(/(?<!\\)\$([^\$\n]+?)(?<!\\)\$/g, (m, inner) => {
        if (/^\s*\d+(\.\d+)?\s*$/.test(inner)) return m;
        const id = mathTokens.length;
        mathTokens.push(m);
        return `@@MATHINLINE_${id}@@`;
      });
      return out;
    };

    const protectedMd = protect(rawMd);
    let html = window.marked ? window.marked.parse(protectedMd) : protectedMd;
    html = html.replace(/@@MATH(?:BLOCK|INLINE)_(\d+)@@/g, (_m, idx) => mathTokens[Number(idx)]);
    container.innerHTML = html;

    if (window.renderMathInElement) {
      window.renderMathInElement(container, {
        delimiters: [
          { left: "$$", right: "$$", display: true },
          { left: "$", right: "$", display: false },
        ],
        throwOnError: false,
        strict: false,
      });
    }
  }

  function lerpStops(stops, val) {
    const x = Math.max(0, Math.min(1, val));
    for (let i = 0; i < stops.length - 1; i++) {
      const [t0, c0] = stops[i];
      const [t1, c1] = stops[i + 1];
      if (x >= t0 && x <= t1) {
        const f = (x - t0) / (t1 - t0 || 1);
        return [
          Math.round(c0[0] + f * (c1[0] - c0[0])),
          Math.round(c0[1] + f * (c1[1] - c0[1])),
          Math.round(c0[2] + f * (c1[2] - c0[2])),
        ];
      }
    }
    return stops[stops.length - 1][1];
  }

  function stopsToCssGradient(stops) {
    return `linear-gradient(90deg, ${stops
      .map(([t, [r, g, b]]) => `rgb(${r}, ${g}, ${b}) ${Math.round(t * 100)}%`)
      .join(", ")})`;
  }

  function getActiveColormapStops() {
    const set = COLORMAPS[currentTheme] || COLORMAPS.light;
    return set[coreState.fieldView] || set.phi2;
  }

  // --------------------------------------------------------------------------
  // 3. TAB 1: 2D TWO-GROUP CORE CRITICALITY ENGINE (25x25 Finite Difference)
  // --------------------------------------------------------------------------
  const GRID_N = 25;
  const DX_CM = 10.0; // 250 cm x 250 cm domain
  const CENTER_IDX = 12;

  const ROD_BANKS = {
    A: [[12, 12]],
    B: [[9, 12], [15, 12], [12, 9], [12, 15]],
    C: [[9, 9], [9, 15], [15, 9], [15, 15]],
    D: [[6, 12], [18, 12], [12, 6], [12, 18]],
  };

  function isFuelCell(j, i) {
    const dy = j - CENTER_IDX;
    const dx = i - CENTER_IDX;
    // Octagonal / near-cylindrical PWR core silhouette inside water reflector
    return dx * dx + dy * dy <= 76 && Math.abs(dx) <= 8 && Math.abs(dy) <= 8;
  }

  const BZ_SQ = Math.pow(Math.PI / 366.0, 2); // 3D HPR1000 axial buckling leakage (H = 366 cm)
  const SA2_HFP_XE_BP = 0.0115;             // Equilibrium Xe-135 + Sm-149 + Gd2O3 burnable poison holddown

  function pwrFuel2G(enrichmentWt, boronPpm, rodInserted) {
    const eDelta = (enrichmentWt - 3.2) / 3.2;
    const dSa2Boron = 1.05e-5 * boronPpm;
    const dSa2Rod = rodInserted ? 0.0260 : 0.0;
    const dSa1Rod = rodInserted ? 0.0028 : 0.0;
    const nuSf2 = 0.1280 * (1.0 + 0.55 * eDelta);
    const sa2Base = 0.0800 * (1.0 + 0.34 * eDelta) + SA2_HFP_XE_BP;
    const D1 = 1.430;
    const D2 = 0.390;
    const sa1 = 0.0095 + dSa1Rod + D1 * BZ_SQ;
    const s12 = 0.0175;
    return {
      D1,
      D2,
      sr1: sa1 + s12,
      s12,
      sa2: sa2Base + dSa2Boron + dSa2Rod + D2 * BZ_SQ,
      nusf1: 0.0068 * (1.0 + 0.18 * eDelta),
      nusf2: nuSf2,
    };
  }

  function waterReflector2G() {
    const D1 = 1.550;
    const D2 = 0.260;
    return {
      D1,
      D2,
      sr1: 0.0005 + 0.0320 + D1 * BZ_SQ,
      s12: 0.0320,
      sa2: 0.0185 + D2 * BZ_SQ,
      nusf1: 0.0,
      nusf2: 0.0,
    };
  }

  const coreState = {
    enrichment: 3.2,
    boron: 1200,
    reflMode: "water", // 'water' | 'bare'
    fieldView: "phi2", // 'phi2' | 'phi1' | 'power'
    roddedSet: new Set(), // "j,i" keys
    result: null,
  };

  function solve2G2D(enrichment, boron, reflMode, roddedSet) {
    const t0 = performance.now();
    const N = GRID_N;
    const total = N * N;
    const invDx2 = 1.0 / (DX_CM * DX_CM);

    const fuelMat = pwrFuel2G(enrichment, boron, false);
    const rodMat = pwrFuel2G(enrichment, boron, true);
    const reflMat = waterReflector2G();

    const active = new Uint8Array(total);
    const matType = new Uint8Array(total); // 0=refl/void, 1=fuel, 2=rodded fuel
    const D1 = new Float64Array(total);
    const D2 = new Float64Array(total);
    const sr1 = new Float64Array(total);
    const s12 = new Float64Array(total);
    const sa2 = new Float64Array(total);
    const nusf1 = new Float64Array(total);
    const nusf2 = new Float64Array(total);

    for (let j = 0; j < N; j++) {
      for (let i = 0; i < N; i++) {
        const idx = j * N + i;
        const fuel = isFuelCell(j, i);
        if (fuel) {
          const isRod = roddedSet.has(`${j},${i}`);
          const m = isRod ? rodMat : fuelMat;
          active[idx] = 1;
          matType[idx] = isRod ? 2 : 1;
          D1[idx] = m.D1; D2[idx] = m.D2; sr1[idx] = m.sr1; s12[idx] = m.s12;
          sa2[idx] = m.sa2; nusf1[idx] = m.nusf1; nusf2[idx] = m.nusf2;
        } else if (reflMode === "water") {
          active[idx] = 1;
          matType[idx] = 0;
          D1[idx] = reflMat.D1; D2[idx] = reflMat.D2; sr1[idx] = reflMat.sr1; s12[idx] = reflMat.s12;
          sa2[idx] = reflMat.sa2; nusf1[idx] = 0; nusf2[idx] = 0;
        } else {
          active[idx] = 0;
          matType[idx] = 0;
        }
      }
    }

    // Precompute 5-point stencil coefficients for Group 1 and Group 2
    const c1W = new Float64Array(total), c1E = new Float64Array(total), c1S = new Float64Array(total), c1N = new Float64Array(total), d1Inv = new Float64Array(total);
    const c2W = new Float64Array(total), c2E = new Float64Array(total), c2S = new Float64Array(total), c2N = new Float64Array(total), d2Inv = new Float64Array(total);

    for (let j = 0; j < N; j++) {
      for (let i = 0; i < N; i++) {
        const idx = j * N + i;
        if (!active[idx]) continue;
        let diag1 = sr1[idx];
        let diag2 = sa2[idx];

        // West
        if (i > 0 && active[idx - 1]) {
          const w1 = (2 * D1[idx] * D1[idx - 1] / (D1[idx] + D1[idx - 1])) * invDx2;
          const w2 = (2 * D2[idx] * D2[idx - 1] / (D2[idx] + D2[idx - 1])) * invDx2;
          c1W[idx] = w1; c2W[idx] = w2; diag1 += w1; diag2 += w2;
        } else {
          diag1 += 2 * D1[idx] * invDx2; diag2 += 2 * D2[idx] * invDx2;
        }
        // East
        if (i < N - 1 && active[idx + 1]) {
          const e1 = (2 * D1[idx] * D1[idx + 1] / (D1[idx] + D1[idx + 1])) * invDx2;
          const e2 = (2 * D2[idx] * D2[idx + 1] / (D2[idx] + D2[idx + 1])) * invDx2;
          c1E[idx] = e1; c2E[idx] = e2; diag1 += e1; diag2 += e2;
        } else {
          diag1 += 2 * D1[idx] * invDx2; diag2 += 2 * D2[idx] * invDx2;
        }
        // South
        if (j > 0 && active[idx - N]) {
          const s1 = (2 * D1[idx] * D1[idx - N] / (D1[idx] + D1[idx - N])) * invDx2;
          const s2 = (2 * D2[idx] * D2[idx - N] / (D2[idx] + D2[idx - N])) * invDx2;
          c1S[idx] = s1; c2S[idx] = s2; diag1 += s1; diag2 += s2;
        } else {
          diag1 += 2 * D1[idx] * invDx2; diag2 += 2 * D2[idx] * invDx2;
        }
        // North
        if (j < N - 1 && active[idx + N]) {
          const n1 = (2 * D1[idx] * D1[idx + N] / (D1[idx] + D1[idx + N])) * invDx2;
          const n2 = (2 * D2[idx] * D2[idx + N] / (D2[idx] + D2[idx + N])) * invDx2;
          c1N[idx] = n1; c2N[idx] = n2; diag1 += n1; diag2 += n2;
        } else {
          diag1 += 2 * D1[idx] * invDx2; diag2 += 2 * D2[idx] * invDx2;
        }
        d1Inv[idx] = 1.0 / diag1;
        d2Inv[idx] = 1.0 / diag2;
      }
    }

    const phi1 = new Float64Array(total);
    const phi2 = new Float64Array(total);
    const fiss = new Float64Array(total);
    for (let idx = 0; idx < total; idx++) {
      if (active[idx]) {
        phi1[idx] = 1.0;
        phi2[idx] = 0.25;
        fiss[idx] = nusf1[idx] * phi1[idx] + nusf2[idx] * phi2[idx];
      }
    }

    let kEff = 1.0;
    const omega = 1.58;
    let iters = 0;
    let residual = 1.0;

    for (let outer = 1; outer <= 260; outer++) {
      iters = outer;
      const invK = 1.0 / kEff;

      // Red-Black SOR inner sweeps for Group 1 (fast)
      for (let sw = 0; sw < 14; sw++) {
        for (let color = 0; color < 2; color++) {
          for (let j = 0; j < N; j++) {
            const iStart = (j + color) & 1;
            for (let i = iStart; i < N; i += 2) {
              const idx = j * N + i;
              if (!active[idx]) continue;
              let rhs = fiss[idx] * invK;
              if (c1W[idx]) rhs += c1W[idx] * phi1[idx - 1];
              if (c1E[idx]) rhs += c1E[idx] * phi1[idx + 1];
              if (c1S[idx]) rhs += c1S[idx] * phi1[idx - N];
              if (c1N[idx]) rhs += c1N[idx] * phi1[idx + N];
              phi1[idx] += omega * (rhs * d1Inv[idx] - phi1[idx]);
            }
          }
        }
      }

      // Red-Black SOR inner sweeps for Group 2 (thermal)
      for (let sw = 0; sw < 14; sw++) {
        for (let color = 0; color < 2; color++) {
          for (let j = 0; j < N; j++) {
            const iStart = (j + color) & 1;
            for (let i = iStart; i < N; i += 2) {
              const idx = j * N + i;
              if (!active[idx]) continue;
              let rhs = s12[idx] * phi1[idx];
              if (c2W[idx]) rhs += c2W[idx] * phi2[idx - 1];
              if (c2E[idx]) rhs += c2E[idx] * phi2[idx + 1];
              if (c2S[idx]) rhs += c2S[idx] * phi2[idx - N];
              if (c2N[idx]) rhs += c2N[idx] * phi2[idx + N];
              phi2[idx] += omega * (rhs * d2Inv[idx] - phi2[idx]);
            }
          }
        }
      }

      // Compute new fission source & k_eff
      let sumOld = 0.0, sumNew = 0.0, maxPhi1 = 0.0;
      for (let idx = 0; idx < total; idx++) {
        if (!active[idx]) continue;
        sumOld += fiss[idx];
        const fn = nusf1[idx] * phi1[idx] + nusf2[idx] * phi2[idx];
        sumNew += fn;
        if (phi1[idx] > maxPhi1) maxPhi1 = phi1[idx];
      }
      const kNew = kEff * (sumNew / (sumOld || 1e-15));
      const invNorm = 1.0 / (maxPhi1 || 1.0);
      let maxDiff = 0.0;
      for (let idx = 0; idx < total; idx++) {
        if (!active[idx]) continue;
        phi1[idx] *= invNorm;
        phi2[idx] *= invNorm;
        const fn = nusf1[idx] * phi1[idx] + nusf2[idx] * phi2[idx];
        const diff = Math.abs(fn - fiss[idx] * invNorm);
        if (diff > maxDiff) maxDiff = diff;
        fiss[idx] = fn;
      }

      const dk = Math.abs(kNew - kEff) / Math.max(Math.abs(kNew), 1e-12);
      kEff = kNew;
      residual = Math.max(dk, maxDiff);
      if (residual < 1e-6 && outer >= 12) break;
    }

    // Power normalization & peaking factor F_xy
    const power = new Float64Array(total);
    let sumP = 0.0, fuelCount = 0, maxP = 0.0;
    let maxPhi2 = 0.0;
    for (let idx = 0; idx < total; idx++) {
      if (phi2[idx] > maxPhi2) maxPhi2 = phi2[idx];
      if (matType[idx] >= 1) {
        const p = nusf1[idx] * phi1[idx] + nusf2[idx] * phi2[idx];
        power[idx] = p;
        sumP += p;
        fuelCount++;
        if (p > maxP) maxP = p;
      }
    }
    const meanP = sumP / (fuelCount || 1);
    const peaking = maxP / (meanP || 1);
    for (let idx = 0; idx < total; idx++) {
      if (matType[idx] >= 1) power[idx] /= meanP;
    }

    const cIdx = CENTER_IDX * N + CENTER_IDX;
    const centerRatio = phi2[cIdx] > 1e-9 ? phi1[cIdx] / phi2[cIdx] : 0;

    return {
      kEff,
      rhoPcm: ((kEff - 1.0) / kEff) * 1e5,
      peaking,
      centerRatio,
      phi1,
      phi2,
      maxPhi2,
      power,
      maxPowerNorm: peaking,
      matType,
      active,
      iters,
      residual,
      solveMs: performance.now() - t0,
    };
  }

  function updateCoreColorbar() {
    const cb = document.getElementById("core-colorbar");
    const hTitle = document.getElementById("heatmap-title");
    if (cb) cb.style.background = stopsToCssGradient(getActiveColormapStops());
    if (!hTitle) return;
    if (coreState.fieldView === "phi2") {
      hTitle.textContent =
        currentLang === "zh" ? "二维热中子通量分布 φ₂(x, y)" : "2D Thermal Neutron Flux φ₂(x, y)";
    } else if (coreState.fieldView === "phi1") {
      hTitle.textContent =
        currentLang === "zh" ? "二维快中子通量分布 φ₁(x, y)" : "2D Fast Neutron Flux φ₁(x, y)";
    } else {
      hTitle.textContent =
        currentLang === "zh" ? "二维相对裂变功率密度 P(x, y)" : "2D Relative Fission Power P(x, y)";
    }
  }

  function runCoreSolveAndRender() {
    const res = solve2G2D(coreState.enrichment, coreState.boron, coreState.reflMode, coreState.roddedSet);
    coreState.result = res;

    // Update KPI cards
    document.getElementById("kpi-keff").textContent = res.kEff.toFixed(5);
    const sign = res.rhoPcm >= 0 ? "+" : "";
    document.getElementById("kpi-rho").textContent = `${sign}${res.rhoPcm.toFixed(1)} pcm`;
    document.getElementById("kpi-rho-dollars").textContent = `${sign}${(res.rhoPcm / 650).toFixed(2)} $ (β = 650 pcm)`;
    document.getElementById("kpi-peaking").textContent = res.peaking.toFixed(3);
    document.getElementById("kpi-flux-ratio").textContent =
      currentLang === "zh"
        ? `中心通量比 φ₁/φ₂ = ${res.centerRatio.toFixed(2)}`
        : `φ₁/φ₂ center = ${res.centerRatio.toFixed(2)}`;
    document.getElementById("kpi-iters").textContent =
      currentLang === "zh" ? `${res.iters} 次迭代` : `${res.iters} iters`;
    document.getElementById("kpi-time").textContent =
      currentLang === "zh"
        ? `耗时 ${res.solveMs.toFixed(1)} ms · 残差 1e-6`
        : `Solve: ${res.solveMs.toFixed(1)} ms · tol 1e-6`;

    const badge = document.getElementById("kpi-state");
    badge.className = "kpi-badge";
    if (Math.abs(res.rhoPcm) < 35) {
      badge.textContent = currentLang === "zh" ? "临界" : "CRITICAL";
    } else if (res.rhoPcm > 650) {
      badge.textContent = currentLang === "zh" ? "瞬发超临界" : "PROMPT SUPER";
      badge.classList.add("scram");
    } else if (res.rhoPcm > 0) {
      badge.textContent = currentLang === "zh" ? "超临界" : "SUPERCRITICAL";
      badge.classList.add("super");
    } else {
      badge.textContent = currentLang === "zh" ? "次临界" : "SUBCRITICAL";
      badge.classList.add("sub");
    }

    updateCoreColorbar();
    drawCoreHeatmap();
    drawCoreSlice();
  }

  function getHeatmapLayout(w, h) {
    const padTop = 22;
    const padBottom = 38;
    const padSide = 20;
    const boardSize = Math.max(40, Math.min(w - padSide * 2, h - padTop - padBottom));
    const ox = (w - boardSize) / 2;
    const oy = padTop + (h - padTop - padBottom - boardSize) / 2;
    const cell = boardSize / GRID_N;
    return { boardSize, ox, oy, cell };
  }

  function drawCoreHeatmap() {
    const res = coreState.result;
    const canvas = document.getElementById("canvas-core-2d");
    if (!res || !canvas) return;
    const { ctx, w, h } = setupCanvas(canvas);
    const pt = getPlotTheme();

    ctx.fillStyle = pt.bg;
    ctx.fillRect(0, 0, w, h);

    const { boardSize, ox, oy, cell } = getHeatmapLayout(w, h);
    const stops = getActiveColormapStops();

    const field =
      coreState.fieldView === "phi2" ? res.phi2 : coreState.fieldView === "phi1" ? res.phi1 : res.power;
    const vmax =
      coreState.fieldView === "phi2" ? res.maxPhi2 : coreState.fieldView === "phi1" ? 1.0 : res.maxPowerNorm;

    for (let j = 0; j < GRID_N; j++) {
      for (let i = 0; i < GRID_N; i++) {
        const idx = j * GRID_N + i;
        const x = ox + i * cell;
        const y = oy + j * cell;
        if (!res.active[idx]) {
          ctx.fillStyle = pt.voidCell;
        } else {
          const norm = vmax > 0 ? field[idx] / vmax : 0;
          const [r, g, b] = lerpStops(stops, norm);
          ctx.fillStyle = `rgb(${r},${g},${b})`;
        }
        ctx.fillRect(x, y, cell + 0.5, cell + 0.5);

        // Crisp finite-difference mesh lines
        ctx.strokeStyle = pt.meshStroke;
        ctx.lineWidth = 0.6;
        ctx.strokeRect(x, y, cell, cell);

        // Control rod marker (Ag-In-Cd inserted cell)
        if (res.matType[idx] === 2) {
          ctx.strokeStyle = pt.rodColor;
          ctx.lineWidth = 1.6;
          ctx.strokeRect(x + 1.2, y + 1.2, cell - 2.4, cell - 2.4);
          ctx.beginPath();
          ctx.arc(x + cell / 2, y + cell / 2, cell * 0.23, 0, Math.PI * 2);
          ctx.fillStyle = pt.rodColor;
          ctx.fill();
          ctx.strokeStyle = pt.rodInnerStroke;
          ctx.lineWidth = 1.2;
          ctx.stroke();
        }
      }
    }

    // Outer domain frame
    ctx.strokeStyle = pt.border;
    ctx.lineWidth = 1;
    ctx.strokeRect(ox, oy, boardSize, boardSize);

    // Highlight fuel-to-reflector octagonal boundary
    ctx.strokeStyle = pt.fuelBoundary;
    ctx.lineWidth = 1.6;
    for (let j = 0; j < GRID_N; j++) {
      for (let i = 0; i < GRID_N; i++) {
        if (!isFuelCell(j, i)) continue;
        const x = ox + i * cell;
        const y = oy + j * cell;
        if (i === 0 || !isFuelCell(j, i - 1)) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + cell); ctx.stroke(); }
        if (i === GRID_N - 1 || !isFuelCell(j, i + 1)) { ctx.beginPath(); ctx.moveTo(x + cell, y); ctx.lineTo(x + cell, y + cell); ctx.stroke(); }
        if (j === 0 || !isFuelCell(j - 1, i)) { ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x + cell, y); ctx.stroke(); }
        if (j === GRID_N - 1 || !isFuelCell(j + 1, i)) { ctx.beginPath(); ctx.moveTo(x, y + cell); ctx.lineTo(x + cell, y + cell); ctx.stroke(); }
      }
    }

    // y = 0 centerline slice dashed indicator
    const midY = oy + (CENTER_IDX + 0.5) * cell;
    ctx.save();
    ctx.setLineDash([4, 4]);
    ctx.strokeStyle = pt.sliceDash;
    ctx.lineWidth = 1.25;
    ctx.beginPath();
    ctx.moveTo(ox, midY);
    ctx.lineTo(ox + boardSize, midY);
    ctx.stroke();
    ctx.restore();

    // Header annotations above grid
    ctx.fillStyle = pt.secondary;
    ctx.font = "600 10px 'JetBrains Mono', 'Inter', sans-serif";
    ctx.textAlign = "left";
    const bcLabel =
      coreState.reflMode === "water"
        ? currentLang === "zh"
          ? "轻水反射层 (H₂O)"
          : "H₂O REFLECTOR"
        : currentLang === "zh"
        ? "真空外推边界"
        : "VACUUM BC";
    ctx.fillText(bcLabel, ox, oy - 7);
    ctx.textAlign = "right";
    ctx.fillText("250 × 250 cm", ox + boardSize, oy - 7);
    ctx.textAlign = "left";
  }

  function drawCoreSlice() {
    const res = coreState.result;
    const canvas = document.getElementById("canvas-core-slice");
    if (!res || !canvas) return;
    const { ctx, w, h } = setupCanvas(canvas);
    const pt = getPlotTheme();

    ctx.fillStyle = pt.bg;
    ctx.fillRect(0, 0, w, h);

    const ml = 48, mr = 18, mt = 20, mb = 38;
    const pw = w - ml - mr;
    const ph = h - mt - mb;

    // Subtle archival plot frame surface
    ctx.fillStyle = pt.plotBg;
    ctx.fillRect(ml, mt, pw, ph);

    // Extract midplane row j = CENTER_IDX
    const xs = [], p1 = [], p2 = [], pwr = [];
    let maxP1 = 0, maxP2 = 0, maxPw = 0;
    for (let i = 0; i < GRID_N; i++) {
      const idx = CENTER_IDX * GRID_N + i;
      xs.push((i - CENTER_IDX) * DX_CM);
      p1.push(res.phi1[idx]);
      p2.push(res.phi2[idx]);
      pwr.push(res.power[idx]);
      if (res.phi1[idx] > maxP1) maxP1 = res.phi1[idx];
      if (res.phi2[idx] > maxP2) maxP2 = res.phi2[idx];
      if (res.power[idx] > maxPw) maxPw = res.power[idx];
    }

    const sx = (xCm) => ml + ((xCm + 125) / 250) * pw;
    const sy = (val) => mt + ph - (val / 1.15) * ph;

    // Reflector shaded zones (fuel spans i = 4..20 -> x in [-85, +85] cm)
    if (coreState.reflMode === "water") {
      ctx.fillStyle = pt.reflTint;
      ctx.fillRect(ml, mt, sx(-85) - ml, ph);
      ctx.fillRect(sx(85), mt, ml + pw - sx(85), ph);

      ctx.fillStyle = pt.muted;
      ctx.font = "600 9.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "center";
      ctx.fillText("H₂O", (ml + sx(-85)) / 2, mt + 14);
      ctx.fillText("H₂O", (sx(85) + ml + pw) / 2, mt + 14);
    }

    // Gridlines & ticks
    ctx.strokeStyle = pt.grid;
    ctx.lineWidth = 1;
    for (let yTick = 0; yTick <= 1.01; yTick += 0.25) {
      const yy = sy(yTick);
      ctx.beginPath(); ctx.moveTo(ml, yy); ctx.lineTo(ml + pw, yy); ctx.stroke();
      ctx.fillStyle = pt.secondary;
      ctx.font = "10.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "right";
      ctx.fillText(yTick.toFixed(2), ml - 7, yy + 3.5);
    }
    for (let xTick = -100; xTick <= 100; xTick += 50) {
      const xx = sx(xTick);
      ctx.beginPath(); ctx.moveTo(xx, mt); ctx.lineTo(xx, mt + ph); ctx.stroke();
      ctx.fillStyle = pt.secondary;
      ctx.textAlign = "center";
      ctx.fillText(`${xTick > 0 ? "+" : ""}${xTick}`, xx, mt + ph + 16);
    }

    // Core boundary vertical dashed lines
    ctx.save();
    ctx.setLineDash([4, 4]);
    ctx.strokeStyle = pt.reflEdge;
    ctx.lineWidth = 1.1;
    ctx.beginPath();
    ctx.moveTo(sx(-85), mt); ctx.lineTo(sx(-85), mt + ph);
    ctx.moveTo(sx(85), mt); ctx.lineTo(sx(85), mt + ph);
    ctx.stroke();
    ctx.restore();

    const plotCurve = (arr, normMax, color, width, fillArea) => {
      if (normMax <= 0) return;
      ctx.beginPath();
      for (let i = 0; i < GRID_N; i++) {
        const px = sx(xs[i]);
        const py = sy(arr[i] / normMax);
        if (i === 0) ctx.moveTo(px, py);
        else ctx.lineTo(px, py);
      }
      if (fillArea) {
        ctx.save();
        ctx.lineTo(sx(xs[GRID_N - 1]), mt + ph);
        ctx.lineTo(sx(xs[0]), mt + ph);
        ctx.closePath();
        const grad = ctx.createLinearGradient(0, mt, 0, mt + ph);
        grad.addColorStop(0, pt.prussianFillTop);
        grad.addColorStop(1, pt.prussianFillBot);
        ctx.fillStyle = grad;
        ctx.fill();
        ctx.restore();
        ctx.beginPath();
        for (let i = 0; i < GRID_N; i++) {
          const px = sx(xs[i]);
          const py = sy(arr[i] / normMax);
          if (i === 0) ctx.moveTo(px, py);
          else ctx.lineTo(px, py);
        }
      }
      ctx.strokeStyle = color;
      ctx.lineWidth = width;
      ctx.lineJoin = "round";
      ctx.stroke();
    };

    plotCurve(pwr, maxPw, pt.pine, 1.8, false);
    plotCurve(p1, maxP1, pt.terracotta, 2.2, false);
    plotCurve(p2, maxP2, pt.prussian, 2.5, true);

    // Crisp archival plot box & axes
    ctx.strokeStyle = pt.border;
    ctx.lineWidth = 1;
    ctx.strokeRect(ml, mt, pw, ph);
    ctx.strokeStyle = pt.axis;
    ctx.lineWidth = 1.1;
    ctx.beginPath();
    ctx.moveTo(ml, mt);
    ctx.lineTo(ml, mt + ph);
    ctx.lineTo(ml + pw, mt + ph);
    ctx.stroke();

    // Axis label
    ctx.fillStyle = pt.ink;
    ctx.font = "500 11px 'Inter', sans-serif";
    ctx.textAlign = "center";
    ctx.fillText(
      currentLang === "zh" ? "中平面径向位置 x (cm)" : "Position x along Midplane (cm)",
      ml + pw / 2,
      h - 6
    );
  }

  function searchCriticalBoron() {
    let lo = 0, hi = 3200;
    const kLo = solve2G2D(coreState.enrichment, lo, coreState.reflMode, coreState.roddedSet).kEff;
    const kHi = solve2G2D(coreState.enrichment, hi, coreState.reflMode, coreState.roddedSet).kEff;
    let best = coreState.boron;
    if (kLo <= 1.0) {
      best = 0;
    } else if (kHi >= 1.0) {
      best = 2800;
    } else {
      for (let it = 0; it < 14; it++) {
        const mid = 0.5 * (lo + hi);
        const kMid = solve2G2D(coreState.enrichment, mid, coreState.reflMode, coreState.roddedSet).kEff;
        if (kMid > 1.0) lo = mid;
        else hi = mid;
        best = mid;
      }
    }
    coreState.boron = Math.round(Math.min(2800, Math.max(0, best)));
    document.getElementById("slider-boron").value = coreState.boron;
    document.getElementById("val-boron").textContent = `${coreState.boron} ppm`;
    runCoreSolveAndRender();
  }

  function syncRodBankButtons() {
    for (const [bank, cells] of Object.entries(ROD_BANKS)) {
      const btn = document.getElementById(`btn-bank-${bank}`);
      if (!btn) continue;
      const allIn = cells.every(([j, i]) => coreState.roddedSet.has(`${j},${i}`));
      btn.classList.toggle("inserted", allIn);
    }
  }

  function bindCoreEvents() {
    const slEnr = document.getElementById("slider-enrichment");
    const slBor = document.getElementById("slider-boron");

    slEnr.addEventListener("input", () => {
      coreState.enrichment = parseFloat(slEnr.value);
      document.getElementById("val-enrichment").textContent = `${coreState.enrichment.toFixed(2)}%`;
      runCoreSolveAndRender();
    });

    slBor.addEventListener("input", () => {
      coreState.boron = parseFloat(slBor.value);
      document.getElementById("val-boron").textContent = `${coreState.boron.toFixed(0)} ppm`;
      runCoreSolveAndRender();
    });

    document.querySelectorAll("[data-refl]").forEach((btn) => {
      btn.addEventListener("click", () => {
        coreState.reflMode = btn.dataset.refl;
        document.querySelectorAll("[data-refl]").forEach((b) => b.classList.toggle("active", b === btn));
        runCoreSolveAndRender();
      });
    });

    document.querySelectorAll("[data-field]").forEach((btn) => {
      btn.addEventListener("click", () => {
        coreState.fieldView = btn.dataset.field;
        document.querySelectorAll("[data-field]").forEach((b) => b.classList.toggle("active", b === btn));
        runCoreSolveAndRender();
      });
    });

    document.querySelectorAll("[data-bank]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const cells = ROD_BANKS[btn.dataset.bank];
        const allIn = cells.every(([j, i]) => coreState.roddedSet.has(`${j},${i}`));
        for (const [j, i] of cells) {
          if (allIn) coreState.roddedSet.delete(`${j},${i}`);
          else coreState.roddedSet.add(`${j},${i}`);
        }
        syncRodBankButtons();
        runCoreSolveAndRender();
      });
    });

    document.getElementById("btn-find-crit").addEventListener("click", searchCriticalBoron);
    document.getElementById("btn-preset-aro").addEventListener("click", () => {
      coreState.roddedSet.clear();
      syncRodBankButtons();
      runCoreSolveAndRender();
    });
    document.getElementById("btn-preset-allin").addEventListener("click", () => {
      coreState.roddedSet.clear();
      for (const cells of Object.values(ROD_BANKS)) {
        for (const [j, i] of cells) coreState.roddedSet.add(`${j},${i}`);
      }
      syncRodBankButtons();
      runCoreSolveAndRender();
    });
    document.getElementById("btn-preset-tilt").addEventListener("click", () => {
      coreState.roddedSet.clear();
      // Insert 3 quadrants of banks B+C, leave lower-right quadrant withdrawn (asymmetric flux tilt)
      [[9, 12], [12, 9], [9, 9], [9, 15], [15, 9], [12, 12]].forEach(([j, i]) =>
        coreState.roddedSet.add(`${j},${i}`)
      );
      syncRodBankButtons();
      runCoreSolveAndRender();
    });

    // Interactive canvas click & hover
    const canvas = document.getElementById("canvas-core-2d");
    const getCellFromEvent = (ev) => {
      const rect = canvas.getBoundingClientRect();
      const { ox, oy, cell } = getHeatmapLayout(rect.width, rect.height);
      const i = Math.floor((ev.clientX - rect.left - ox) / cell);
      const j = Math.floor((ev.clientY - rect.top - oy) / cell);
      if (i < 0 || i >= GRID_N || j < 0 || j >= GRID_N) return null;
      return { j, i };
    };

    canvas.addEventListener("click", (ev) => {
      const pos = getCellFromEvent(ev);
      if (!pos || !isFuelCell(pos.j, pos.i)) return;
      const key = `${pos.j},${pos.i}`;
      if (coreState.roddedSet.has(key)) coreState.roddedSet.delete(key);
      else coreState.roddedSet.add(key);
      syncRodBankButtons();
      runCoreSolveAndRender();
    });

    canvas.addEventListener("mousemove", (ev) => {
      const pos = getCellFromEvent(ev);
      const out = document.getElementById("core-hover-info");
      if (!pos || !coreState.result || !out) return;
      const idx = pos.j * GRID_N + pos.i;
      const xCm = (pos.i - CENTER_IDX) * DX_CM;
      const yCm = (CENTER_IDX - pos.j) * DX_CM;
      const mt = coreState.result.matType[idx];
      const label =
        mt === 2
          ? currentLang === "zh"
            ? "插棒燃料"
            : "RODDED FUEL"
          : mt === 1
          ? currentLang === "zh"
            ? "UO₂ 燃料"
            : "UO₂ FUEL"
          : coreState.reflMode === "water"
          ? currentLang === "zh"
            ? "轻水反射层"
            : "H₂O REFLECTOR"
          : currentLang === "zh"
          ? "真空边界"
          : "VACUUM";
      out.textContent = `(${xCm >= 0 ? "+" : ""}${xCm}, ${yCm >= 0 ? "+" : ""}${yCm}) cm · ${label} · φ₁=${coreState.result.phi1[idx].toFixed(3)} · φ₂=${coreState.result.phi2[idx].toFixed(3)} · P=${coreState.result.power[idx].toFixed(2)}`;
    });
  }

  // --------------------------------------------------------------------------
  // 4. TAB 2A: REAL-TIME 6-GROUP IMPLICIT POINT KINETICS ENGINE
  // --------------------------------------------------------------------------
  const FUEL_KINETICS = {
    u235: {
      beta: [0.000215, 0.001424, 0.001274, 0.002568, 0.000748, 0.000271],
      lambda: [0.0124, 0.0305, 0.111, 0.301, 1.14, 3.01],
      betaEff: 0.00650,
      Lambda: 5.0e-5,
    },
    pu239: {
      beta: [0.000073, 0.000626, 0.000443, 0.000685, 0.000181, 0.000092],
      lambda: [0.0128, 0.0301, 0.124, 0.325, 1.12, 2.69],
      betaEff: 0.00210,
      Lambda: 4.0e-5,
    },
  };

  const pkState = {
    fuelKey: "u235",
    running: true,
    logScale: false,
    dopplerOn: false,
    t: 0.0,
    n: 1.0,
    C: [0, 0, 0, 0, 0, 0],
    dTf: 0.0,
    rhoExt: 0.0, // dk/k
    rhoNet: 0.0,
    history: [], // {t, n, rhoPcm}
  };

  function resetPointKinetics() {
    const f = FUEL_KINETICS[pkState.fuelKey];
    pkState.t = 0.0;
    pkState.n = 1.0;
    pkState.dTf = 0.0;
    pkState.rhoExt = 0.0;
    pkState.rhoNet = 0.0;
    for (let i = 0; i < 6; i++) {
      pkState.C[i] = (f.beta[i] / (f.Lambda * f.lambda[i])) * pkState.n;
    }
    pkState.history = [{ t: 0, n: 1.0, rhoPcm: 0 }];
    document.getElementById("slider-pk-rho").value = 0;
    document.getElementById("val-pk-rho").textContent = "0 pcm";
    updatePkReadouts();
    drawPkCanvas();
  }

  function solveInhourDominant(rho, f) {
    if (Math.abs(rho) < 1e-10) return 0.0;
    const evalF = (w) => {
      let s = w * f.Lambda;
      for (let i = 0; i < 6; i++) s += (w * f.beta[i]) / (w + f.lambda[i]);
      return s - rho;
    };
    let lo, hi;
    if (rho > 0) {
      lo = 0.0;
      hi = Math.max(1.0, (rho - f.betaEff) / f.Lambda + 5.0);
      while (evalF(hi) < 0 && hi < 1e6) hi *= 2.0;
    } else {
      lo = -f.lambda[0] * (1.0 - 1e-8);
      hi = 0.0;
    }
    for (let it = 0; it < 48; it++) {
      const mid = 0.5 * (lo + hi);
      if (evalF(mid) > 0) hi = mid;
      else lo = mid;
    }
    return 0.5 * (lo + hi);
  }

  function stepPointKinetics(dtTotal) {
    const f = FUEL_KINETICS[pkState.fuelKey];
    const substeps = 10;
    const dt = dtTotal / substeps;
    const h = 0.5 * dt;
    const alphaF = -2.5e-5; // -2.5 pcm/K
    const tauF = 4.0;       // Fuel thermal time constant (s)
    const dTNom = 380.0;    // Full-power fuel-to-coolant delta T (K)

    for (let s = 0; s < substeps; s++) {
      const rho = pkState.dopplerOn ? pkState.rhoExt + alphaF * pkState.dTf : pkState.rhoExt;
      pkState.rhoNet = rho;

      // Exact Crank-Nicolson with closed-form Schur elimination of 6 precursor equations
      let lhsCoeff = 1.0 - h * ((rho - f.betaEff) / f.Lambda);
      let rhs = pkState.n * (1.0 + h * ((rho - f.betaEff) / f.Lambda));

      for (let i = 0; i < 6; i++) {
        const lam = f.lambda[i];
        const bOverL = f.beta[i] / f.Lambda;
        const denom = 1.0 + h * lam;
        const aC = (1.0 - h * lam) / denom;
        const bN = (h * bOverL) / denom;
        // C_i^{k+1} = aC * C_i^k + bN * n^k + bN * n^{k+1}
        lhsCoeff -= h * lam * bN;
        rhs += h * lam * ((1.0 + aC) * pkState.C[i] + bN * pkState.n);
      }

      let nNext = rhs / Math.max(lhsCoeff, 1e-12);
      nNext = Math.max(1e-5, Math.min(1e4, nNext));

      for (let i = 0; i < 6; i++) {
        const lam = f.lambda[i];
        const bOverL = f.beta[i] / f.Lambda;
        const denom = 1.0 + h * lam;
        pkState.C[i] = ((1.0 - h * lam) * pkState.C[i] + h * bOverL * (pkState.n + nNext)) / denom;
      }

      if (pkState.dopplerOn) {
        const dTInf = (0.5 * (pkState.n + nNext) - 1.0) * dTNom;
        pkState.dTf += (dt / tauF) * (dTInf - pkState.dTf);
      } else {
        pkState.dTf *= Math.exp(-dt / tauF);
      }

      pkState.n = nNext;
      pkState.t += dt;
    }

    pkState.history.push({ t: pkState.t, n: pkState.n, rhoPcm: pkState.rhoNet * 1e5 });
    // Retain trailing 40 seconds window
    const tCut = pkState.t - 40.0;
    while (pkState.history.length > 2 && pkState.history[0].t < tCut) {
      pkState.history.shift();
    }
  }

  function updatePkReadouts() {
    const f = FUEL_KINETICS[pkState.fuelKey];
    const rhoPcm = pkState.rhoNet * 1e5;
    const rhoDol = pkState.rhoNet / f.betaEff;
    const w0 = solveInhourDominant(pkState.rhoNet, f);
    const period = Math.abs(w0) < 1e-6 ? "∞ s" : `${(1.0 / w0).toFixed(1)} s`;

    document.getElementById("pk-kpi-power").textContent = pkState.n < 100 ? pkState.n.toFixed(3) : pkState.n.toExponential(2);
    const sg = rhoPcm >= 0 ? "+" : "";
    document.getElementById("pk-kpi-rho").textContent = `${sg}${rhoPcm.toFixed(1)} pcm (${sg}${rhoDol.toFixed(2)}$)`;
    document.getElementById("pk-kpi-period").textContent = period;
    document.getElementById("pk-kpi-time").textContent = `${pkState.t.toFixed(1)} s`;

    const badge = document.getElementById("pk-status-badge");
    if (!badge) return;
    if (rhoDol >= 0.99) {
      badge.textContent = currentLang === "zh" ? "瞬发临界警告" : "PROMPT CRITICAL";
      badge.style.background = "var(--crimson-soft)";
      badge.style.color = "var(--crimson)";
      badge.style.borderColor = "var(--crimson-border)";
    } else if (rhoDol <= -2.0) {
      badge.textContent =
        currentLang === "zh" ? `紧急停堆 · ${pkState.n.toFixed(3)}×` : `SCRAM · ${pkState.n.toFixed(3)}×`;
      badge.style.background = "var(--crimson-soft)";
      badge.style.color = "var(--crimson)";
      badge.style.borderColor = "var(--crimson-border)";
    } else if (Math.abs(rhoPcm) < 3) {
      badge.textContent =
        currentLang === "zh" ? `稳态临界 · ${pkState.n.toFixed(3)}×` : `STEADY · ${pkState.n.toFixed(3)}×`;
      badge.style.background = "var(--pine-soft)";
      badge.style.color = "var(--pine)";
      badge.style.borderColor = "var(--pine-border)";
    } else if (rhoPcm > 0) {
      badge.textContent =
        currentLang === "zh" ? `功率上升 · ${pkState.n.toFixed(3)}×` : `RISING · ${pkState.n.toFixed(3)}×`;
      badge.style.background = "var(--terracotta-soft)";
      badge.style.color = "var(--terracotta)";
      badge.style.borderColor = "var(--terracotta-border)";
    } else {
      badge.textContent =
        currentLang === "zh" ? `功率衰减 · ${pkState.n.toFixed(3)}×` : `DECAYING · ${pkState.n.toFixed(3)}×`;
      badge.style.background = "var(--accent-soft)";
      badge.style.color = "var(--accent)";
      badge.style.borderColor = "var(--accent-border)";
    }
  }

  function drawPkCanvas() {
    const canvas = document.getElementById("canvas-pk");
    if (!canvas) return;
    const { ctx, w, h } = setupCanvas(canvas);
    const pt = getPlotTheme();

    ctx.fillStyle = pt.bg;
    ctx.fillRect(0, 0, w, h);

    const ml = 50, mr = 18, mt = 18, mb = 32;
    const pw = w - ml - mr;
    const ph = h - mt - mb;
    const hist = pkState.history;
    if (hist.length < 1) return;

    // Archival plot area background
    ctx.fillStyle = pt.plotBg;
    ctx.fillRect(ml, mt, pw, ph);

    const tMax = Math.max(15.0, hist[hist.length - 1].t);
    const tMin = Math.max(0.0, tMax - 40.0);

    let yMin, yMax;
    if (pkState.logScale) {
      yMin = -2.2;
      yMax = Math.max(1.5, Math.ceil(Math.log10(Math.max(...hist.map((d) => d.n)) * 1.4)));
    } else {
      yMin = 0.0;
      const peak = Math.max(2.2, ...hist.map((d) => d.n));
      yMax = peak * 1.15;
    }

    const sx = (t) => ml + ((t - tMin) / (tMax - tMin || 1)) * pw;
    const sy = (nVal) => {
      const v = pkState.logScale ? Math.log10(Math.max(1e-4, nVal)) : nVal;
      const clamped = Math.max(yMin, Math.min(yMax, v));
      return mt + ph - ((clamped - yMin) / (yMax - yMin || 1)) * ph;
    };

    // Gridlines & Y ticks
    ctx.strokeStyle = pt.grid;
    ctx.lineWidth = 1;
    const nTicks = 4;
    for (let k = 0; k <= nTicks; k++) {
      const frac = k / nTicks;
      const yy = mt + ph - frac * ph;
      const val = yMin + frac * (yMax - yMin);
      ctx.beginPath(); ctx.moveTo(ml, yy); ctx.lineTo(ml + pw, yy); ctx.stroke();
      ctx.fillStyle = pt.secondary;
      ctx.font = "10px 'JetBrains Mono', monospace";
      ctx.textAlign = "right";
      ctx.fillText(pkState.logScale ? `10^${val.toFixed(1)}` : val.toFixed(val >= 10 ? 0 : 2), ml - 6, yy + 3.5);
    }

    // X-axis vertical gridlines & time ticks
    for (let k = 0; k <= 4; k++) {
      const tv = tMin + (k / 4) * (tMax - tMin);
      const xx = sx(tv);
      ctx.strokeStyle = pt.grid;
      ctx.beginPath(); ctx.moveTo(xx, mt); ctx.lineTo(xx, mt + ph); ctx.stroke();
      ctx.fillStyle = pt.secondary;
      ctx.font = "10px 'JetBrains Mono', monospace";
      ctx.textAlign = "center";
      ctx.fillText(`${tv.toFixed(0)}s`, xx, mt + ph + 16);
    }

    // Nominal n/n0 = 1.0 reference line
    const yOne = sy(1.0);
    if (yOne >= mt && yOne <= mt + ph) {
      ctx.save();
      ctx.setLineDash([4, 4]);
      ctx.strokeStyle = pt.refOneLine;
      ctx.lineWidth = 1.1;
      ctx.beginPath(); ctx.moveTo(ml, yOne); ctx.lineTo(ml + pw, yOne); ctx.stroke();
      ctx.restore();
      ctx.fillStyle = pt.pine;
      ctx.font = "600 9.5px 'JetBrains Mono', monospace";
      ctx.textAlign = "right";
      ctx.fillText("n/n₀ = 1", ml + pw - 5, yOne - 4);
    }

    const f = FUEL_KINETICS[pkState.fuelKey];
    const isPrompt = pkState.rhoNet / f.betaEff >= 0.99;
    const strokeCol = isPrompt ? pt.crimson : pt.prussian;
    const last = hist[hist.length - 1];

    // Power area + curve
    if (hist.length >= 2) {
      ctx.beginPath();
      hist.forEach((d, idx) => {
        const x = sx(d.t), y = sy(d.n);
        if (idx === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      });
      ctx.save();
      ctx.lineTo(sx(last.t), mt + ph);
      ctx.lineTo(sx(hist[0].t), mt + ph);
      ctx.closePath();
      const grad = ctx.createLinearGradient(0, mt, 0, mt + ph);
      grad.addColorStop(0, isPrompt ? pt.crimsonFill : pt.prussianFillTop);
      grad.addColorStop(1, pt.prussianFillBot);
      ctx.fillStyle = grad;
      ctx.fill();
      ctx.restore();

      ctx.beginPath();
      hist.forEach((d, idx) => {
        const x = sx(d.t), y = sy(d.n);
        if (idx === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      });
      ctx.strokeStyle = strokeCol;
      ctx.lineWidth = 2.2;
      ctx.lineJoin = "round";
      ctx.stroke();
    }

    // Crisp current state point marker
    ctx.beginPath();
    ctx.arc(sx(last.t), sy(last.n), 4.0, 0, Math.PI * 2);
    ctx.fillStyle = strokeCol;
    ctx.fill();
    ctx.strokeStyle = pt.bg;
    ctx.lineWidth = 1.5;
    ctx.stroke();

    // Crisp archival plot box & axes
    ctx.strokeStyle = pt.border;
    ctx.lineWidth = 1;
    ctx.strokeRect(ml, mt, pw, ph);
    ctx.strokeStyle = pt.axis;
    ctx.lineWidth = 1.1;
    ctx.beginPath();
    ctx.moveTo(ml, mt);
    ctx.lineTo(ml, mt + ph);
    ctx.lineTo(ml + pw, mt + ph);
    ctx.stroke();
  }

  // --------------------------------------------------------------------------
  // 5. TAB 2B: COUPLED I-135 -> Xe-135 POISONING & DEAD-TIME SIMULATOR
  // --------------------------------------------------------------------------
  const XE_PARAMS = {
    gammaI: 0.0639,
    gammaX: 0.00228,
    lambdaI: 2.87e-5,
    lambdaX: 2.09e-5,
    sigmaAX: 2.65e-18,
    sigmaF: 0.0520,
    sigmaA: 0.1080,
  };

  const xeState = {
    flux13: 10.0,       // in units of 1e13 n/cm^2/s
    excessPcm: 10000,   // available excess reactivity margin (pcm)
    mode: "shutdown",   // 'shutdown' | 'loadfollow' | 'startup'
  };

  function computeXenonSeries() {
    const p = XE_PARAMS;
    const phi0 = xeState.flux13 * 1e13;
    const Ieq = (p.gammaI * p.sigmaF * phi0) / p.lambdaI;
    const Xeq = ((p.gammaI + p.gammaX) * p.sigmaF * phi0) / (p.lambdaX + p.sigmaAX * phi0);
    const eqWorthPcm = 1e5 * ((p.sigmaAX * Xeq) / p.sigmaA);

    const nPts = 360;
    const tMaxH = 55.0;
    const dtH = tMaxH / nPts;
    const dtS = dtH * 3600.0;

    let I = xeState.mode === "startup" ? 0.0 : Ieq;
    let X = xeState.mode === "startup" ? 0.0 : Xeq;
    const phiAfter =
      xeState.mode === "shutdown" ? 0.0 : xeState.mode === "loadfollow" ? 0.5 * phi0 : phi0;

    const times = [];
    const worths = [];
    const iodines = [];
    let peakWorth = 0.0;
    let peakTimeH = 0.0;

    for (let k = 0; k <= nPts; k++) {
      const th = k * dtH;
      const wp = 1e5 * ((p.sigmaAX * X) / p.sigmaA);
      times.push(th);
      worths.push(wp);
      iodines.push(I);
      if (wp > peakWorth) {
        peakWorth = wp;
        peakTimeH = th;
      }
      if (k < nPts) {
        if (xeState.mode === "shutdown") {
          const ts = (k + 1) * dtS;
          I = Ieq * Math.exp(-p.lambdaI * ts);
          X =
            Xeq * Math.exp(-p.lambdaX * ts) +
            (p.lambdaI / (p.lambdaI - p.lambdaX)) *
              Ieq *
              (Math.exp(-p.lambdaX * ts) - Math.exp(-p.lambdaI * ts));
        } else {
          // Exact 2x2 semi-implicit midpoint step for constant post-maneuver flux
          const sub = 6;
          const h = dtS / sub;
          for (let m = 0; m < sub; m++) {
            const I_next = (I + h * p.gammaI * p.sigmaF * phiAfter) / (1.0 + h * p.lambdaI);
            const I_mid = 0.5 * (I + I_next);
            const X_next =
              (X + h * (p.gammaX * p.sigmaF * phiAfter + p.lambdaI * I_mid)) /
              (1.0 + h * (p.lambdaX + p.sigmaAX * phiAfter));
            I = I_next;
            X = X_next;
          }
        }
      }
    }

    // Dead-time window where worth > excessPcm
    let deadStart = null, deadEnd = null;
    for (let k = 0; k <= nPts; k++) {
      if (worths[k] > xeState.excessPcm) {
        if (deadStart === null) deadStart = times[k];
        deadEnd = times[k];
      }
    }
    const deadDur = deadStart !== null && deadEnd !== null ? deadEnd - deadStart : 0.0;

    return { times, worths, iodines, eqWorthPcm, peakWorth, peakTimeH, deadStart, deadEnd, deadDur };
  }

  function renderXenonLab() {
    const data = computeXenonSeries();

    document.getElementById("xe-kpi-eq").textContent = `${Math.round(data.eqWorthPcm).toLocaleString()} pcm`;
    document.getElementById("xe-kpi-peak").textContent = `${Math.round(data.peakWorth).toLocaleString()} pcm`;
    document.getElementById("xe-kpi-tpeak").textContent = `${data.peakTimeH.toFixed(2)} h`;
    document.getElementById("xe-kpi-dead").textContent =
      data.deadDur > 0.05
        ? `${data.deadDur.toFixed(1)} h (${data.deadStart.toFixed(1)}–${data.deadEnd.toFixed(1)}h)`
        : currentLang === "zh"
        ? "0.0 h（无死锁）"
        : "0.0 h (None)";

    const badge = document.getElementById("xe-lockout-badge");
    if (badge) {
      if (data.deadDur > 0.05) {
        badge.textContent = currentLang === "zh" ? `氙死锁 ${data.deadDur.toFixed(1)} h` : `LOCKOUT ${data.deadDur.toFixed(1)} h`;
        badge.style.background = "var(--crimson-soft)";
        badge.style.color = "var(--crimson)";
        badge.style.borderColor = "var(--crimson-border)";
      } else {
        badge.textContent = currentLang === "zh" ? "可随时重启" : "RESTART OK";
        badge.style.background = "var(--pine-soft)";
        badge.style.color = "var(--pine)";
        badge.style.borderColor = "var(--pine-border)";
      }
    }

    const canvas = document.getElementById("canvas-xenon");
    if (!canvas) return;
    const { ctx, w, h } = setupCanvas(canvas);
    const pt = getPlotTheme();

    ctx.fillStyle = pt.bg;
    ctx.fillRect(0, 0, w, h);

    const ml = 52, mr = 18, mt = 20, mb = 32;
    const pw = w - ml - mr;
    const ph = h - mt - mb;
    const yMax = Math.max(data.peakWorth * 1.18, xeState.excessPcm * 1.2, 6000);
    const tMax = 55.0;

    // Archival plot area background
    ctx.fillStyle = pt.plotBg;
    ctx.fillRect(ml, mt, pw, ph);

    const sx = (t) => ml + (t / tMax) * pw;
    const sy = (pcm) => mt + ph - (pcm / yMax) * ph;

    // Gridlines & ticks
    ctx.strokeStyle = pt.grid;
    ctx.lineWidth = 1;
    for (let k = 0; k <= 4; k++) {
      const val = (k / 4) * yMax;
      const yy = sy(val);
      ctx.beginPath(); ctx.moveTo(ml, yy); ctx.lineTo(ml + pw, yy); ctx.stroke();
      ctx.fillStyle = pt.secondary;
      ctx.font = "10px 'JetBrains Mono', monospace";
      ctx.textAlign = "right";
      ctx.fillText(`${(val / 1000).toFixed(1)}k`, ml - 6, yy + 3.5);
    }
    for (let th = 0; th <= 55; th += 10) {
      const xx = sx(th);
      ctx.beginPath(); ctx.moveTo(xx, mt); ctx.lineTo(xx, mt + ph); ctx.stroke();
      ctx.fillStyle = pt.secondary;
      ctx.textAlign = "center";
      ctx.fillText(`${th}h`, xx, mt + ph + 16);
    }

    // Dead-time shaded lockout region
    const yEx = sy(xeState.excessPcm);
    if (data.deadDur > 0.05) {
      ctx.beginPath();
      let started = false;
      for (let k = 0; k < data.times.length; k++) {
        if (data.worths[k] >= xeState.excessPcm) {
          const x = sx(data.times[k]);
          const y = sy(data.worths[k]);
          if (!started) {
            ctx.moveTo(x, yEx);
            ctx.lineTo(x, y);
            started = true;
          } else {
            ctx.lineTo(x, y);
          }
        }
      }
      ctx.lineTo(sx(data.deadEnd), yEx);
      ctx.closePath();
      ctx.fillStyle = pt.crimsonFill;
      ctx.fill();
    }

    // Excess reactivity horizontal threshold
    ctx.save();
    ctx.setLineDash([6, 4]);
    ctx.strokeStyle = pt.crimson;
    ctx.lineWidth = 1.5;
    ctx.beginPath(); ctx.moveTo(ml, yEx); ctx.lineTo(ml + pw, yEx); ctx.stroke();
    ctx.restore();

    ctx.fillStyle = pt.crimson;
    ctx.font = "600 10px 'JetBrains Mono', 'Inter', sans-serif";
    ctx.textAlign = "right";
    ctx.fillText(
      currentLang === "zh"
        ? `后备反应性裕度 = ${xeState.excessPcm.toLocaleString()} pcm`
        : `Excess Margin = ${xeState.excessPcm.toLocaleString()} pcm`,
      ml + pw - 5,
      yEx - 5
    );

    // Normalized I-135 dashed curve (scaled for phase comparison)
    const maxI = Math.max(...data.iodines, 1e-9);
    ctx.save();
    ctx.setLineDash([4, 3]);
    ctx.strokeStyle = pt.terracottaDash;
    ctx.lineWidth = 1.5;
    ctx.beginPath();
    data.times.forEach((th, idx) => {
      const x = sx(th);
      const y = sy((data.iodines[idx] / maxI) * Math.max(data.eqWorthPcm * 1.4, data.peakWorth * 0.6));
      if (idx === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    });
    ctx.stroke();
    ctx.restore();

    // Xenon-135 worth primary curve (Prussian blue in light, steel blue in matte dark)
    ctx.beginPath();
    data.times.forEach((th, idx) => {
      const x = sx(th), y = sy(data.worths[idx]);
      if (idx === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    });
    ctx.strokeStyle = pt.prussian;
    ctx.lineWidth = 2.4;
    ctx.lineJoin = "round";
    ctx.stroke();

    // Peak point marker + compact annotation
    const px = sx(data.peakTimeH), py = sy(data.peakWorth);
    ctx.beginPath();
    ctx.arc(px, py, 4.4, 0, Math.PI * 2);
    ctx.fillStyle = pt.peakFill;
    ctx.fill();
    ctx.strokeStyle = pt.prussian;
    ctx.lineWidth = 2;
    ctx.stroke();

    if (data.peakTimeH > 0.2) {
      ctx.fillStyle = pt.ink;
      ctx.font = "600 9.5px 'JetBrains Mono', 'Inter', sans-serif";
      const labelRight = px < ml + pw * 0.68;
      ctx.textAlign = labelRight ? "left" : "right";
      ctx.fillText(
        currentLang === "zh"
          ? `峰值 ${Math.round(data.peakWorth).toLocaleString()} pcm @ ${data.peakTimeH.toFixed(1)}h`
          : `Peak ${Math.round(data.peakWorth).toLocaleString()} pcm @ ${data.peakTimeH.toFixed(1)}h`,
        labelRight ? px + 8 : px - 8,
        Math.max(mt + 13, py - 6)
      );
    }

    // Compact legend in top-right corner
    ctx.textAlign = "right";
    ctx.font = "500 9.5px 'JetBrains Mono', 'Inter', sans-serif";
    ctx.fillStyle = pt.prussian;
    ctx.fillText(currentLang === "zh" ? "— ¹³⁵Xe 中毒价值" : "— ¹³⁵Xe worth", ml + pw - 6, mt + 13);
    ctx.fillStyle = pt.terracotta;
    ctx.fillText(currentLang === "zh" ? "-- ¹³⁵I 浓度（归一化）" : "-- ¹³⁵I (scaled)", ml + pw - 6, mt + 25);

    // Crisp archival plot box & axes
    ctx.strokeStyle = pt.border;
    ctx.lineWidth = 1;
    ctx.strokeRect(ml, mt, pw, ph);
    ctx.strokeStyle = pt.axis;
    ctx.lineWidth = 1.1;
    ctx.beginPath();
    ctx.moveTo(ml, mt);
    ctx.lineTo(ml, mt + ph);
    ctx.lineTo(ml + pw, mt + ph);
    ctx.stroke();
  }

  function bindKineticsAndXenonEvents() {
    document.querySelectorAll("[data-step]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const f = FUEL_KINETICS[pkState.fuelKey];
        const stepDollars = parseFloat(btn.dataset.step);
        pkState.rhoExt = stepDollars * f.betaEff;
        const pcm = Math.round(pkState.rhoExt * 1e5);
        const sl = document.getElementById("slider-pk-rho");
        sl.value = Math.max(parseFloat(sl.min), Math.min(parseFloat(sl.max), pcm));
        document.getElementById("val-pk-rho").textContent = `${pcm >= 0 ? "+" : ""}${pcm} pcm`;
      });
    });

    document.getElementById("btn-pk-reset").addEventListener("click", resetPointKinetics);

    const slPk = document.getElementById("slider-pk-rho");
    slPk.addEventListener("input", () => {
      const pcm = parseFloat(slPk.value);
      pkState.rhoExt = pcm * 1e-5;
      document.getElementById("val-pk-rho").textContent = `${pcm >= 0 ? "+" : ""}${pcm} pcm`;
    });

    document.getElementById("chk-doppler").addEventListener("change", (ev) => {
      pkState.dopplerOn = ev.target.checked;
    });

    document.querySelectorAll("[data-fuel]").forEach((btn) => {
      btn.addEventListener("click", () => {
        pkState.fuelKey = btn.dataset.fuel;
        document.querySelectorAll("[data-fuel]").forEach((b) => b.classList.toggle("active", b === btn));
        resetPointKinetics();
      });
    });

    document.getElementById("btn-pk-log").addEventListener("click", (ev) => {
      pkState.logScale = !pkState.logScale;
      ev.currentTarget.classList.toggle("active", pkState.logScale);
      drawPkCanvas();
    });

    document.getElementById("btn-pk-pause").addEventListener("click", (ev) => {
      pkState.running = !pkState.running;
      ev.currentTarget.classList.toggle("active", pkState.running);
      ev.currentTarget.textContent = pkState.running ? I18N[currentLang].btnPause : I18N[currentLang].btnPaused;
    });

    // Xenon controls
    const slFlux = document.getElementById("slider-xe-flux");
    const slEx = document.getElementById("slider-xe-excess");
    slFlux.addEventListener("input", () => {
      xeState.flux13 = parseFloat(slFlux.value);
      document.getElementById("val-xe-flux").textContent = `${xeState.flux13.toFixed(1)} × 10¹³`;
      renderXenonLab();
    });
    slEx.addEventListener("input", () => {
      xeState.excessPcm = parseFloat(slEx.value);
      document.getElementById("val-xe-excess").textContent = `${xeState.excessPcm.toLocaleString()} pcm`;
      renderXenonLab();
    });
    document.querySelectorAll("[data-xe-mode]").forEach((btn) => {
      btn.addEventListener("click", () => {
        xeState.mode = btn.dataset.xeMode;
        document.querySelectorAll("[data-xe-mode]").forEach((b) => b.classList.toggle("active", b === btn));
        renderXenonLab();
      });
    });
  }

  // Real-time Kinetics animation loop
  let lastFrameTs = performance.now();
  function pkLoop(ts) {
    const dtMs = Math.min(80, ts - lastFrameTs);
    lastFrameTs = ts;
    if (currentTab === "kinetics" && pkState.running && dtMs > 5) {
      stepPointKinetics(dtMs * 0.001);
      updatePkReadouts();
      drawPkCanvas();
    }
    requestAnimationFrame(pkLoop);
  }

  // --------------------------------------------------------------------------
  // 6. TAB 3: 18-CHAPTER ILLUSTRATED KNOWLEDGE ATLAS
  // --------------------------------------------------------------------------
  let activeChapterIdx = 0;

  function renderChapterSidebar(query = "") {
    const data = window.ATLAS_DATA;
    if (!data) return;
    const listEl = document.getElementById("chapter-list");
    const q = query.trim().toLowerCase();
    const filtered = data.chapters
      .map((ch, idx) => ({ ch, idx }))
      .filter(({ ch }) => {
        if (!q) return true;
        return (
          ch.num.includes(q) ||
          ch.titleEn.toLowerCase().includes(q) ||
          ch.titleZh.toLowerCase().includes(q) ||
          ch.tier.toLowerCase().includes(q) ||
          (ch.tierZh && ch.tierZh.toLowerCase().includes(q)) ||
          ch.markdown.toLowerCase().includes(q) ||
          (ch.markdownZh && ch.markdownZh.toLowerCase().includes(q))
        );
      });

    document.getElementById("atlas-count").textContent =
      currentLang === "zh" ? `显示 ${filtered.length} / 18 章` : `${filtered.length} / 18 chapters`;

    listEl.innerHTML = "";
    let lastTier = "";
    for (const { ch, idx } of filtered) {
      const tierLabel = currentLang === "zh" ? ch.tierZh || ch.tier : ch.tier;
      if (tierLabel !== lastTier) {
        const th = document.createElement("div");
        th.className = "tier-heading";
        th.textContent = tierLabel;
        listEl.appendChild(th);
        lastTier = tierLabel;
      }
      const btn = document.createElement("button");
      btn.className = `chapter-item${idx === activeChapterIdx ? " active" : ""}`;
      btn.innerHTML = `<span class="ch-num">${ch.num}</span><span class="ch-title">${currentLang === "zh" ? ch.titleZh : ch.titleEn}</span>`;
      btn.addEventListener("click", () => selectChapter(idx));
      listEl.appendChild(btn);
    }

    if (window.renderMathInElement) {
      window.renderMathInElement(listEl, {
        delimiters: [{ left: "$", right: "$", display: false }],
        throwOnError: false,
        strict: false,
      });
    }
  }

  function selectChapter(idx, shouldScroll = true) {
    const data = window.ATLAS_DATA;
    if (!data || !data.chapters[idx]) return;
    activeChapterIdx = idx;
    const ch = data.chapters[idx];
    document.getElementById("reader-tier").textContent =
      currentLang === "zh" ? ch.tierZh || ch.tier : ch.tier;
    document.getElementById("reader-num").textContent =
      currentLang === "zh" ? `第 ${ch.num} 章 / 共 18 章` : `Chapter ${ch.num} / 18`;
    const mdBody = currentLang === "zh" && ch.markdownZh ? ch.markdownZh : ch.markdown;
    renderMarkdownWithMath(document.getElementById("chapter-content"), mdBody);
    renderChapterSidebar(document.getElementById("atlas-search").value);
    if (shouldScroll && currentTab === "atlas") {
      document.getElementById("panel-atlas").scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function bindAtlasEvents() {
    document.getElementById("atlas-search").addEventListener("input", (ev) => {
      renderChapterSidebar(ev.target.value);
    });
    const prev = () => selectChapter(Math.max(0, activeChapterIdx - 1));
    const next = () => selectChapter(Math.min((window.ATLAS_DATA?.chapters.length || 18) - 1, activeChapterIdx + 1));
    document.getElementById("btn-prev-ch").addEventListener("click", prev);
    document.getElementById("btn-next-ch").addEventListener("click", next);
    document.getElementById("btn-prev-ch-bottom").addEventListener("click", prev);
    document.getElementById("btn-next-ch-bottom").addEventListener("click", next);
    document.getElementById("btn-toggle-dag").addEventListener("click", () => {
      document.getElementById("dag-drawer").classList.toggle("hidden");
    });
  }

  // --------------------------------------------------------------------------
  // 7. TAB 4: REFERENCE, CHEATSHEET, GLOSSARY & INSTANT CALCULATOR
  // --------------------------------------------------------------------------
  let currentRefView = "cheatsheet";

  function renderRefView() {
    const data = window.ATLAS_DATA;
    const el = document.getElementById("ref-content");
    if (!data) return;

    if (currentRefView === "cheatsheet") {
      const md = currentLang === "zh" && data.cheatsheetZh ? data.cheatsheetZh : data.cheatsheet;
      renderMarkdownWithMath(el, md);
    } else if (currentRefView === "glossary") {
      const md = currentLang === "zh" && data.glossaryZh ? data.glossaryZh : data.glossary;
      renderMarkdownWithMath(el, md);
    } else {
      const captionsEn = [
        "01 · Bethe–Weizsäcker SEMF Binding Energy per Nucleon",
        "02 · Secular vs. Transient Radioactive Decay Equilibrium",
        "03 · 1D Two-Group Reflected PWR Fast & Thermal Flux Profile",
        "04 · Six-Group Inhour Dispersion & Point Kinetics Transients",
        "05 · Xe-135 Shutdown Poisoning & Reactor Dead-Time Curves",
        "06 · 18-Chapter Reactor Physics Curriculum Dependency Map",
      ];
      const captionsZh = [
        "图 01 · Bethe–Weizsäcker 液滴公式与 AME2020 核比结合能曲线",
        "图 02 · 长期平衡与暂时放射性衰变平衡演化曲线",
        "图 03 · 一维两群带轻水反射层压水堆快/热中子通量分布",
        "图 04 · 六组缓发中子倒时数色散关系与点堆动力学瞬态",
        "图 05 · 氙-135 停堆碘坑中毒瞬态与反应堆死时间窗口",
        "图 06 · 18 章核反应堆物理课程知识依赖图谱",
      ];
      const captions = currentLang === "zh" ? captionsZh : captionsEn;
      el.innerHTML = `<div class="gallery-grid">${data.figures
        .map(
          (src, idx) =>
            `<div class="gallery-item"><img src="${src}" alt="${captions[idx] || src}" /><div class="gallery-caption">${captions[idx] || src}</div></div>`
        )
        .join("")}</div>`;
    }
  }

  function updateCalculators() {
    const k = Math.max(0.01, parseFloat(document.getElementById("calc-keff").value) || 1.0);
    const rhoPcm = ((k - 1.0) / k) * 1e5;
    const rhoDol = rhoPcm / 650.0;
    const s = rhoPcm >= 0 ? "+" : "";
    document.getElementById("calc-keff-out").textContent = `ρ = ${s}${rhoPcm.toFixed(1)} pcm | ${s}${rhoDol.toFixed(3)} $`;

    const th = Math.max(1e-6, parseFloat(document.getElementById("calc-thalf").value) || 6.57);
    const lam = Math.LN2 / (th * 3600.0);
    const tauH = th / Math.LN2;
    document.getElementById("calc-thalf-out").textContent = `λ = ${lam.toExponential(3)} s⁻¹ | τ = ${tauH.toFixed(2)} h`;

    const T = Math.max(1.0, parseFloat(document.getElementById("calc-temp").value) || 580);
    const Ep = 8.617333e-5 * T;
    const vp = 2200.0 * Math.sqrt(T / 293.6);
    document.getElementById("calc-temp-out").textContent = `E_p = ${Ep.toFixed(4)} eV | v_p = ${vp.toFixed(0)} m/s`;
  }

  function bindRefEvents() {
    document.querySelectorAll("[data-ref-view]").forEach((btn) => {
      btn.addEventListener("click", () => {
        currentRefView = btn.dataset.refView;
        document.querySelectorAll("[data-ref-view]").forEach((b) => b.classList.toggle("active", b === btn));
        renderRefView();
      });
    });
    ["calc-keff", "calc-thalf", "calc-temp"].forEach((id) => {
      document.getElementById(id).addEventListener("input", updateCalculators);
    });
  }

  // --------------------------------------------------------------------------
  // 8. Global Navigation, Theme & Language Switching
  // --------------------------------------------------------------------------
  function applyI18n() {
    const dict = I18N[currentLang];
    try { localStorage.setItem("rpa_lang", currentLang); } catch {}
    document.documentElement.dataset.lang = currentLang;
    document.documentElement.lang = currentLang === "zh" ? "zh-CN" : "en";
    document.title = dict.pageTitle;
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.dataset.i18n;
      if (dict[key]) el.textContent = dict[key];
    });
    document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
      const key = el.dataset.i18nPlaceholder;
      if (dict[key]) el.setAttribute("placeholder", dict[key]);
    });
    const portalLink = document.getElementById("portal-back-link");
    if (portalLink) {
      portalLink.href = `https://zephyr-zzf27.github.io/?lang=${currentLang}`;
      portalLink.title = dict.portalBackTitle;
    }
    const langBtn = document.getElementById("btn-lang");
    if (langBtn) {
      langBtn.textContent = currentLang === "en" ? "中文" : "EN";
      langBtn.title = dict.langTitle;
    }
    const themeBtn = document.getElementById("btn-theme");
    if (themeBtn) {
      themeBtn.textContent = currentTheme === "dark" ? dict.themeLight : dict.themeDark;
      themeBtn.title = dict.themeTitle;
    }
    const pauseBtn = document.getElementById("btn-pk-pause");
    if (pauseBtn) {
      pauseBtn.textContent = pkState.running ? dict.btnPause : dict.btnPaused;
    }
    if (coreState.result) runCoreSolveAndRender();
    updatePkReadouts();
    drawPkCanvas();
    renderXenonLab();
    selectChapter(activeChapterIdx, false);
    renderRefView();
  }

  function switchTab(tabId) {
    currentTab = tabId;
    document.querySelectorAll(".nav-tab").forEach((btn) => {
      const active = btn.dataset.tab === tabId;
      btn.classList.toggle("active", active);
      btn.setAttribute("aria-selected", String(active));
    });
    document.querySelectorAll(".tab-panel").forEach((panel) => {
      panel.classList.toggle("active", panel.id === `panel-${tabId}`);
    });
    // Trigger crisp canvas redraws when becoming visible
    requestAnimationFrame(() => {
      if (tabId === "core") {
        drawCoreHeatmap();
        drawCoreSlice();
      } else if (tabId === "kinetics") {
        drawPkCanvas();
        renderXenonLab();
      }
    });
  }

  function init() {
    currentTheme = document.documentElement.dataset.theme === "dark" ? "dark" : "light";
    document.documentElement.dataset.theme = currentTheme;

    document.querySelectorAll(".nav-tab").forEach((btn) => {
      btn.addEventListener("click", () => switchTab(btn.dataset.tab));
    });

    const langBtn = document.getElementById("btn-lang");
    if (langBtn) {
      langBtn.addEventListener("click", () => {
        currentLang = currentLang === "en" ? "zh" : "en";
        applyI18n();
      });
    }

    const themeBtn = document.getElementById("btn-theme");
    if (themeBtn) {
      const dict = I18N[currentLang];
      themeBtn.textContent = currentTheme === "dark" ? dict.themeLight : dict.themeDark;
      themeBtn.addEventListener("click", (ev) => {
        currentTheme = currentTheme === "dark" ? "light" : "dark";
        document.documentElement.dataset.theme = currentTheme;
        const d = I18N[currentLang];
        ev.currentTarget.textContent = currentTheme === "dark" ? d.themeLight : d.themeDark;
        updateCoreColorbar();
        drawCoreHeatmap();
        drawCoreSlice();
        drawPkCanvas();
        renderXenonLab();
      });
    }

    bindCoreEvents();
    bindKineticsAndXenonEvents();
    bindAtlasEvents();
    bindRefEvents();

    // Initialize Tab 1 at critical boron concentration
    searchCriticalBoron();
    // Initialize Tab 2
    resetPointKinetics();
    renderXenonLab();
    // Initialize Tab 3 & Tab 4
    selectChapter(0, false);
    renderRefView();
    updateCalculators();
    applyI18n();

    window.addEventListener("resize", () => {
      if (currentTab === "core") {
        drawCoreHeatmap();
        drawCoreSlice();
      } else if (currentTab === "kinetics") {
        drawPkCanvas();
        renderXenonLab();
      }
    });

    requestAnimationFrame(pkLoop);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
