"""Generate 6 publication-grade vector SVG figures directly from verified solvers/.

Output directory: assets/figures/
  01-semf-binding-energy.svg
  02-bateman-equilibrium.svg
  03-two-group-flux-profile.svg
  04-inhour-and-kinetics.svg
  05-xenon-dead-time.svg
  06-curriculum-dag.svg
"""

from __future__ import annotations

from pathlib import Path
import sys
from xml.sax.saxutils import escape as xml_escape
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from solvers import (
    EXPERIMENTAL_BA_MEV,
    KEEPIN_U235_THERMAL,
    equilibrium_analysis,
    inhour_reactivity,
    most_stable_z,
    pwr_fuel_2g,
    semf_binding_energy_per_nucleon,
    solve_2g_1d,
    solve_bateman_matrix,
    solve_inhour_roots,
    solve_point_kinetics,
    solve_xenon_shutdown,
    water_reflector_2g,
)

OUT_DIR = ROOT / "assets" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Archival Monograph Publication Palette (Physical Review / NSE aesthetic)
PAPER = "#FFFFFF"
SUBTLE_BG = "#FAF9F6"
HEADER_BG = "#F7F6F2"
BORDER = "#E2DFD7"
FRAME = "#374151"
GRID = "#ECE9E2"
AXIS = "#1F2937"
INK = "#16181D"
SECONDARY = "#4B5563"
MUTED = "#6B7280"

PRUSSIAN = "#123B5D"     # Primary scientific curve / thermal flux
STEEL = "#25587F"        # Secondary blue (Tier II)
TERRACOTTA = "#9A3412"   # Secondary curve / fast flux / fission
PINE = "#1F6E5C"         # Tertiary curve / equilibrium / fusion
VIOLET = "#5B4B8A"       # Quaternary curve / asymptote / transport
CRIMSON = "#B91C1C"      # Safety limit / prompt critical / lockout
SLATE_REF = "#64748B"    # Dashed analytical reference

FONT_SERIF = "'Newsreader', Georgia, 'Times New Roman', serif"
FONT_SANS = "Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif"
FONT_MONO = "'JetBrains Mono', 'Fira Code', Consolas, monospace"


def svg_header(width: int, height: int, title: str, subtitle: str) -> str:
    t_esc = xml_escape(title)
    s_esc = xml_escape(subtitle)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{t_esc}">
  <defs>
    <linearGradient id="prussian-fill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{PRUSSIAN}" stop-opacity="0.11"/>
      <stop offset="100%" stop-color="{PRUSSIAN}" stop-opacity="0.01"/>
    </linearGradient>
    <linearGradient id="crimson-fill" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{CRIMSON}" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="{CRIMSON}" stop-opacity="0.05"/>
    </linearGradient>
    <marker id="arrow-prussian" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{PRUSSIAN}"/>
    </marker>
    <marker id="arrow-pine" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{PINE}"/>
    </marker>
    <marker id="arrow-terracotta" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{TERRACOTTA}"/>
    </marker>
    <marker id="arrow-crimson" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="{CRIMSON}"/>
    </marker>
    <marker id="arrow-muted" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#7D8590"/>
    </marker>
    <style>
      .title {{ font-family: {FONT_SERIF}; font-size: 19px; font-weight: 600; fill: {INK}; letter-spacing: -0.01em; }}
      .subtitle {{ font-family: {FONT_SANS}; font-size: 11.5px; fill: {SECONDARY}; }}
      .panel-title {{ font-family: {FONT_SANS}; font-size: 13px; font-weight: 650; fill: {INK}; }}
      .axis-label {{ font-family: {FONT_SANS}; font-size: 11.5px; font-weight: 600; fill: {INK}; }}
      .tick {{ font-family: {FONT_MONO}; font-size: 10.5px; fill: {SECONDARY}; }}
      .anno {{ font-family: {FONT_SANS}; font-size: 11px; fill: {INK}; }}
      .anno-mono {{ font-family: {FONT_MONO}; font-size: 10.5px; fill: {INK}; }}
      .badge {{ font-family: {FONT_MONO}; font-size: 9.8px; font-weight: 600; letter-spacing: 0.03em; }}
    </style>
  </defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="6" fill="{PAPER}" stroke="{BORDER}" stroke-width="1"/>
  <text x="28" y="33" class="title">{t_esc}</text>
  <text x="28" y="51" class="subtitle">{s_esc}</text>
  <text x="{width - 28}" y="31" text-anchor="end" class="badge" fill="{MUTED}">REACTOR PHYSICS ATLAS · TIER 02</text>
  <line x1="28" y1="60" x2="{width - 28}" y2="60" stroke="{BORDER}" stroke-width="1"/>
"""


def polyline_pts(xs: np.ndarray, ys: np.ndarray) -> str:
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in zip(xs, ys))


def generate_01_semf() -> None:
    W, H = 960, 520
    px0, py0, pw, ph = 78, 82, 845, 368
    x_min, x_max = 0.0, 250.0
    y_min, y_max = 0.0, 9.6

    def sx(a: float | np.ndarray):
        return px0 + (np.asarray(a) - x_min) / (x_max - x_min) * pw

    def sy(b: float | np.ndarray):
        return py0 + ph - (np.asarray(b) - y_min) / (y_max - y_min) * ph

    A_curve = np.arange(8, 246, 1)
    Z_curve = most_stable_z(A_curve)
    BA_curve = semf_binding_energy_per_nucleon(A_curve, Z_curve)

    parts = [
        svg_header(
            W,
            H,
            "Nuclear Binding Energy per Nucleon B(A, Z) / A",
            "Bethe-Weizsaecker Semi-Empirical Mass Formula (SEMF) vs. Experimental AME2020 Nuclide Data",
        )
    ]

    # Plot background
    parts.append(f'  <rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" fill="{PAPER}"/>')

    # Subtle Fusion / Fission zones separated at A = 56
    x56 = float(sx(56))
    parts.append(f'  <rect x="{px0}" y="{py0}" width="{x56 - px0:.1f}" height="{ph}" fill="{PINE}" opacity="0.045"/>')
    parts.append(f'  <rect x="{x56:.1f}" y="{py0}" width="{px0 + pw - x56:.1f}" height="{ph}" fill="{TERRACOTTA}" opacity="0.035"/>')
    parts.append(f'  <line x1="{x56:.1f}" y1="{py0}" x2="{x56:.1f}" y2="{py0 + ph}" stroke="{PINE}" stroke-dasharray="4 4" stroke-width="1.2" opacity="0.75"/>')

    # Gridlines & ticks
    for a_tick in range(0, 251, 25):
        xg = float(sx(a_tick))
        parts.append(f'  <line x1="{xg:.1f}" y1="{py0}" x2="{xg:.1f}" y2="{py0 + ph}" stroke="{GRID}" stroke-width="0.9"/>')
        parts.append(f'  <line x1="{xg:.1f}" y1="{py0 + ph}" x2="{xg:.1f}" y2="{py0 + ph + 4}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{xg:.1f}" y="{py0 + ph + 18}" text-anchor="middle" class="tick">{a_tick}</text>')
    for b_tick in [0, 2, 4, 6, 8, 9]:
        yg = float(sy(b_tick))
        parts.append(f'  <line x1="{px0}" y1="{yg:.1f}" x2="{px0 + pw}" y2="{yg:.1f}" stroke="{GRID}" stroke-width="0.9"/>')
        parts.append(f'  <line x1="{px0 - 4}" y1="{yg:.1f}" x2="{px0}" y2="{yg:.1f}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{px0 - 10}" y="{yg + 4:.1f}" text-anchor="end" class="tick">{b_tick:.1f}</text>')

    # Area under SEMF curve + SEMF curve
    pts_curve = polyline_pts(sx(A_curve), sy(BA_curve))
    area_pts = f"{sx(A_curve[0]):.2f},{sy(0):.2f} {pts_curve} {sx(A_curve[-1]):.2f},{sy(0):.2f}"
    parts.append(f'  <polygon points="{area_pts}" fill="url(#prussian-fill)"/>')
    parts.append(f'  <polyline points="{pts_curve}" fill="none" stroke="{PRUSSIAN}" stroke-width="2.4"/>')

    # Experimental markers with non-overlapping label offsets
    label_offsets = {
        "2H": (12, -4),
        "3H": (12, 4),
        "4He": (14, -8),
        "12C": (14, -6),
        "16O": (14, 14),
        "56Fe": (10, -14),
        "90Zr": (0, -14),
        "135Xe": (0, -14),
        "208Pb": (-8, -14),
        "235U": (-10, 22),
    }
    for name, a_val, _z_val, ba_val in EXPERIMENTAL_BA_MEV:
        if name not in label_offsets:
            continue
        cx, cy = float(sx(a_val)), float(sy(ba_val))
        color = PINE if name == "56Fe" else (TERRACOTTA if name in ("235U", "2H", "3H", "4He") else PRUSSIAN)
        r = 4.8 if name in ("56Fe", "235U", "4He") else 3.6
        parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{color}" stroke="{PAPER}" stroke-width="1.5"/>')
        dx_l, dy_l = label_offsets[name]
        anchor = "start" if dx_l > 0 else ("end" if dx_l < 0 else "middle")
        extra = f" ({ba_val:.2f})" if name in ("56Fe", "235U", "4He") else ""
        parts.append(f'  <text x="{cx + dx_l:.1f}" y="{cy + dy_l:.1f}" text-anchor="{anchor}" class="anno-mono" fill="{color}">{name}{extra}</text>')

    # Fusion & Fission directional energy-release arrows
    parts.append(f'  <text x="{px0 + 95}" y="{py0 + 24}" text-anchor="middle" class="badge" fill="{PINE}">FUSION RELEASE ZONE</text>')
    parts.append(f'  <path d="M {sx(4):.1f} {sy(2.0):.1f} Q {sx(26):.1f} {sy(4.8):.1f} {sx(44):.1f} {sy(7.6):.1f}" fill="none" stroke="{PINE}" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrow-pine)"/>')
    parts.append(f'  <text x="{sx(24):.1f}" y="{sy(3.1):.1f}" class="anno" fill="{PINE}">D + T -&gt; 4He + n</text>')
    parts.append(f'  <text x="{sx(24):.1f}" y="{sy(2.55):.1f}" class="anno-mono" fill="{SECONDARY}">Q = +17.59 MeV</text>')

    parts.append(f'  <text x="{sx(152):.1f}" y="{py0 + 24}" text-anchor="middle" class="badge" fill="{TERRACOTTA}">FISSION RELEASE ZONE (A &gt; 56)</text>')
    parts.append(f'  <path d="M {sx(232):.1f} {sy(7.1):.1f} Q {sx(175):.1f} {sy(6.3):.1f} {sx(120):.1f} {sy(7.9):.1f}" fill="none" stroke="{TERRACOTTA}" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#arrow-terracotta)"/>')
    parts.append(f'  <text x="{sx(175):.1f}" y="{sy(5.7):.1f}" text-anchor="middle" class="anno" fill="{TERRACOTTA}">235U(n, f) -&gt; Fission Products + 2.43 n</text>')
    parts.append(f'  <text x="{sx(175):.1f}" y="{sy(5.15):.1f}" text-anchor="middle" class="anno-mono" fill="{SECONDARY}">Q ~ 200 MeV (~0.85 MeV / nucleon)</text>')

    # SEMF formula box
    bx, by = 525, 316
    parts.append(f'  <rect x="{bx}" y="{by}" width="380" height="116" rx="4" fill="{SUBTLE_BG}" stroke="{BORDER}"/>')
    parts.append(f'  <text x="{bx + 14}" y="{by + 22}" class="panel-title">Bethe-Weizsaecker SEMF Coefficients</text>')
    parts.append(f'  <text x="{bx + 14}" y="{by + 44}" class="anno-mono" fill="{PRUSSIAN}">B = a_v A - a_s A^(2/3) - a_c Z(Z-1)/A^(1/3)</text>')
    parts.append(f'  <text x="{bx + 36}" y="{by + 62}" class="anno-mono" fill="{PRUSSIAN}">- a_a (A-2Z)^2 / A +/- a_p / sqrt(A)</text>')
    parts.append(f'  <text x="{bx + 14}" y="{by + 86}" class="tick">a_v = 15.75  a_s = 17.80  a_c = 0.711 MeV</text>')
    parts.append(f'  <text x="{bx + 14}" y="{by + 104}" class="tick">a_a = 23.70  a_p = 11.18 MeV  (peak: 56Fe / 62Ni)</text>')

    # Crisp journal axis box
    parts.append(f'  <rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" fill="none" stroke="{FRAME}" stroke-width="1.2"/>')

    # Axis labels
    parts.append(f'  <text x="{px0 + pw / 2:.1f}" y="{H - 18}" text-anchor="middle" class="axis-label">Mass Number A = Z + N</text>')
    parts.append(f'  <text x="24" y="{py0 + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {py0 + ph / 2:.1f})" class="axis-label">Binding Energy per Nucleon B / A (MeV)</text>')
    parts.append("</svg>\n")

    (OUT_DIR / "01-semf-binding-energy.svg").write_text("\n".join(parts), encoding="utf-8")


def generate_02_bateman() -> None:
    W, H = 960, 504
    parts = [
        svg_header(
            W,
            H,
            "Radioactive Decay Chains: Secular vs. Transient Equilibrium",
            "Exact Matrix Exponential Bateman Solutions expm(A*t) Starting from Pure Parent A_1(0) = 1.0, A_2(0) = 0",
        )
    ]

    lam1_s = np.log(2.0) / 1000.0
    lam2_s = np.log(2.0) / 1.0
    t_s = np.linspace(0.0, 8.0, 240)
    res_s = solve_bateman_matrix([lam1_s, lam2_s], [1.0 / lam1_s, 0.0], t_s)
    a1_s = res_s.activities[:, 0]
    a2_s = res_s.activities[:, 1]
    atot_s = a1_s + a2_s

    lam1_t = np.log(2.0) / 10.0
    lam2_t = np.log(2.0) / 2.5
    eq_t = equilibrium_analysis(lam1_t, lam2_t)
    t_t = np.linspace(0.0, 24.0, 240)
    res_t = solve_bateman_matrix([lam1_t, lam2_t], [1.0 / lam1_t, 0.0], t_t)
    a1_t = res_t.activities[:, 0]
    a2_t = res_t.activities[:, 1]
    atot_t = a1_t + a2_t

    panels = [
        {
            "x0": 68, "y0": 102, "w": 395, "h": 324,
            "title": "Secular Equilibrium  (lambda_1 << lambda_2)",
            "sub": "T_1/2(1) = 1000 h, T_1/2(2) = 1.0 h  |  A_2 / A_1 -> 1.001",
            "t": t_s, "a1": a1_s, "a2": a2_s, "atot": atot_s,
            "xmax": 8.0, "ymax": 2.2, "xticks": [0, 2, 4, 6, 8], "yticks": [0.0, 0.5, 1.0, 1.5, 2.0],
            "xlabel": "Time t (daughter half-lives T_1/2,2)",
            "tmax": None,
        },
        {
            "x0": 532, "y0": 102, "w": 395, "h": 324,
            "title": "Transient Equilibrium  (lambda_1 < lambda_2)",
            "sub": f"T_1/2(1) = 10 h, T_1/2(2) = 2.5 h  |  A_2 / A_1 -> {eq_t['asymptotic_activity_ratio']:.3f}",
            "t": t_t, "a1": a1_t, "a2": a2_t, "atot": atot_t,
            "xmax": 24.0, "ymax": 1.65, "xticks": [0, 6, 12, 18, 24], "yticks": [0.0, 0.4, 0.8, 1.2, 1.6],
            "xlabel": "Time t (hours)",
            "tmax": float(eq_t["t_max"]),
        },
    ]

    for p in panels:
        x0, y0, pw, ph = p["x0"], p["y0"], p["w"], p["h"]
        sx = lambda v: x0 + (np.asarray(v) / p["xmax"]) * pw
        sy = lambda v: y0 + ph - (np.asarray(v) / p["ymax"]) * ph

        parts.append(f'  <text x="{x0}" y="{y0 - 22}" class="panel-title">{xml_escape(p["title"])}</text>')
        parts.append(f'  <text x="{x0}" y="{y0 - 7}" class="tick">{xml_escape(p["sub"])}</text>')
        parts.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="{PAPER}"/>')

        for xt in p["xticks"]:
            xg = float(sx(xt))
            parts.append(f'  <line x1="{xg:.1f}" y1="{y0}" x2="{xg:.1f}" y2="{y0 + ph}" stroke="{GRID}" stroke-width="0.9"/>')
            parts.append(f'  <line x1="{xg:.1f}" y1="{y0 + ph}" x2="{xg:.1f}" y2="{y0 + ph + 4}" stroke="{AXIS}" stroke-width="1"/>')
            parts.append(f'  <text x="{xg:.1f}" y="{y0 + ph + 17}" text-anchor="middle" class="tick">{xt}</text>')
        for yt in p["yticks"]:
            yg = float(sy(yt))
            parts.append(f'  <line x1="{x0}" y1="{yg:.1f}" x2="{x0 + pw}" y2="{yg:.1f}" stroke="{GRID}" stroke-width="0.9"/>')
            parts.append(f'  <line x1="{x0 - 4}" y1="{yg:.1f}" x2="{x0}" y2="{yg:.1f}" stroke="{AXIS}" stroke-width="1"/>')
            parts.append(f'  <text x="{x0 - 8}" y="{yg + 4:.1f}" text-anchor="end" class="tick">{yt:.1f}</text>')

        parts.append(f'  <polyline points="{polyline_pts(sx(p["t"]), sy(p["atot"]))}" fill="none" stroke="{VIOLET}" stroke-width="1.8" stroke-dasharray="5 3"/>')
        parts.append(f'  <polyline points="{polyline_pts(sx(p["t"]), sy(p["a1"]))}" fill="none" stroke="{TERRACOTTA}" stroke-width="2.2"/>')
        parts.append(f'  <polyline points="{polyline_pts(sx(p["t"]), sy(p["a2"]))}" fill="none" stroke="{PRUSSIAN}" stroke-width="2.5"/>')

        if p["tmax"] is not None:
            tm = p["tmax"]
            a_cross = float(np.exp(-lam1_t * tm))
            cx, cy = float(sx(tm)), float(sy(a_cross))
            parts.append(f'  <line x1="{cx:.1f}" y1="{y0}" x2="{cx:.1f}" y2="{y0 + ph}" stroke="{PINE}" stroke-dasharray="3 3" stroke-width="1.2"/>')
            parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.3" fill="{PINE}" stroke="{PAPER}" stroke-width="1.5"/>')
            parts.append(f'  <text x="{cx + 8:.1f}" y="{cy - 10:.1f}" class="anno-mono" fill="{PINE}">t_max = {tm:.2f} h</text>')
            parts.append(f'  <text x="{cx + 8:.1f}" y="{cy + 5:.1f}" class="tick" fill="{PINE}">A_2(t_max) = A_1(t_max)</text>')
            rx, ry = float(sx(18.0)), float(sy(float(np.interp(18.0, p["t"], p["a2"]))))
            parts.append(f'  <text x="{rx - 4:.1f}" y="{ry - 14:.1f}" text-anchor="middle" class="anno-mono" fill="{PRUSSIAN}">A_2 / A_1 = 1.333</text>')
        else:
            parts.append(f'  <text x="{sx(5.4):.1f}" y="{sy(1.13):.1f}" text-anchor="middle" class="anno-mono" fill="{PRUSSIAN}">A_2(t) -&gt; A_1(0) = 1.00</text>')
            parts.append(f'  <text x="{sx(5.4):.1f}" y="{sy(2.06):.1f}" text-anchor="middle" class="anno-mono" fill="{VIOLET}">A_total -&gt; 2 A_1(0)</text>')

        parts.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="none" stroke="{FRAME}" stroke-width="1.2"/>')
        parts.append(f'  <text x="{x0 + pw / 2:.1f}" y="{H - 38}" text-anchor="middle" class="axis-label">{p["xlabel"]}</text>')

    parts.append(f'  <text x="20" y="264" text-anchor="middle" transform="rotate(-90 20 264)" class="axis-label">Normalized Activity A(t) / A_1(0)</text>')

    # Legend bar
    ly = H - 14
    parts.append(f'  <line x1="246" y1="{ly - 4}" x2="270" y2="{ly - 4}" stroke="{TERRACOTTA}" stroke-width="2.4"/>')
    parts.append(f'  <text x="278" y="{ly}" class="anno">Parent Activity A_1(t)</text>')
    parts.append(f'  <line x1="438" y1="{ly - 4}" x2="462" y2="{ly - 4}" stroke="{PRUSSIAN}" stroke-width="2.5"/>')
    parts.append(f'  <text x="470" y="{ly}" class="anno">Daughter Activity A_2(t)</text>')
    parts.append(f'  <line x1="640" y1="{ly - 4}" x2="664" y2="{ly - 4}" stroke="{VIOLET}" stroke-width="2" stroke-dasharray="5 3"/>')
    parts.append(f'  <text x="672" y="{ly}" class="anno">Total Activity A_1 + A_2</text>')
    parts.append("</svg>\n")

    (OUT_DIR / "02-bateman-equilibrium.svg").write_text("\n".join(parts), encoding="utf-8")


def generate_03_two_group_flux() -> None:
    W, H = 960, 524
    fuel = pwr_fuel_2g(enrichment_wt=3.2, boron_ppm=600.0)
    refl = water_reflector_2g()
    dx = 0.5
    n_refl = 50   # 25 cm
    n_core = 280  # 140 cm
    reg = [0] * n_refl + [1] * n_core + [0] * n_refl
    res = solve_2g_1d(dx, reg, {0: refl, 1: fuel}, tol=1e-10)
    bare = solve_2g_1d(dx, [1] * n_core, {1: fuel}, tol=1e-10)

    x_cm = res.x - 0.5 * (len(reg) * dx)
    x_bare = bare.x - 0.5 * (n_core * dx)
    mid = len(res.phi1) // 2
    fast_to_thermal_center = float(res.phi1[mid] / res.phi2[mid])
    phi1 = res.phi1 / float(res.phi1[mid])
    phi2 = res.phi2 / float(res.phi2[mid])
    ymax = max(1.14, float(np.max(phi2)) * 1.12)
    bare_phi2_norm = bare.phi2 / float(bare.phi2[len(bare.phi2) // 2])

    px0, py0, pw, ph = 78, 98, 845, 342
    xmin, xmax = -95.0, 95.0
    sx = lambda v: px0 + (np.asarray(v) - xmin) / (xmax - xmin) * pw
    sy = lambda v: py0 + ph - (np.asarray(v) / ymax) * ph

    delta_rho_pcm = (1.0 / bare.k_eff - 1.0 / res.k_eff) * 1e5
    refl_peak_idx = int(np.argmax(phi2[:n_refl]))
    x_peak = float(x_cm[refl_peak_idx])
    y_peak = float(phi2[refl_peak_idx])

    parts = [
        svg_header(
            W,
            H,
            "1D Two-Group Reflected PWR Core Neutron Flux Profile",
            "Cell-Centered Finite-Difference Power Iteration (dx = 0.5 cm): 140 cm UO2 Fuel (3.2 wt%, 600 ppm B) + 25 cm H2O Reflector",
        )
    ]

    # Telemetry strip
    parts.append(f'  <rect x="{px0}" y="68" width="{pw}" height="24" rx="3" fill="{HEADER_BG}" stroke="{BORDER}"/>')
    parts.append(
        f'  <text x="{px0 + 12}" y="84" class="anno-mono" fill="{PRUSSIAN}">'
        f'k_eff(refl) = {res.k_eff:.5f}  |  k_eff(bare) = {bare.k_eff:.5f}  |  '
        f'Refl Worth = +{delta_rho_pcm:.0f} pcm  |  F_q = {res.peaking_factor:.3f}  |  phi_1(0)/phi_2(0) = {fast_to_thermal_center:.2f}</text>'
    )

    parts.append(f'  <rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" fill="{PAPER}"/>')

    # Shaded water reflector regions
    xl = float(sx(-70.0))
    xr = float(sx(70.0))
    parts.append(f'  <rect x="{px0}" y="{py0}" width="{xl - px0:.1f}" height="{ph}" fill="{PRUSSIAN}" opacity="0.06"/>')
    parts.append(f'  <rect x="{xr:.1f}" y="{py0}" width="{px0 + pw - xr:.1f}" height="{ph}" fill="{PRUSSIAN}" opacity="0.06"/>')
    parts.append(f'  <line x1="{xl:.1f}" y1="{py0}" x2="{xl:.1f}" y2="{py0 + ph}" stroke="{PRUSSIAN}" stroke-dasharray="4 4" opacity="0.55"/>')
    parts.append(f'  <line x1="{xr:.1f}" y1="{py0}" x2="{xr:.1f}" y2="{py0 + ph}" stroke="{PRUSSIAN}" stroke-dasharray="4 4" opacity="0.55"/>')

    # Region labels
    parts.append(f'  <text x="{(px0 + xl) / 2:.1f}" y="{py0 + 20}" text-anchor="middle" class="badge" fill="{PRUSSIAN}">H2O REFLECTOR</text>')
    parts.append(f'  <text x="{(xl + xr) / 2:.1f}" y="{py0 + 20}" text-anchor="middle" class="badge" fill="{TERRACOTTA}">HOMOGENIZED PWR FUEL CORE (140 cm)</text>')
    parts.append(f'  <text x="{(xr + px0 + pw) / 2:.1f}" y="{py0 + 20}" text-anchor="middle" class="badge" fill="{PRUSSIAN}">H2O REFLECTOR</text>')

    # Gridlines
    for xt in [-90, -70, -50, -25, 0, 25, 50, 70, 90]:
        xg = float(sx(xt))
        parts.append(f'  <line x1="{xg:.1f}" y1="{py0}" x2="{xg:.1f}" y2="{py0 + ph}" stroke="{GRID}" stroke-width="0.9"/>')
        parts.append(f'  <line x1="{xg:.1f}" y1="{py0 + ph}" x2="{xg:.1f}" y2="{py0 + ph + 4}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{xg:.1f}" y="{py0 + ph + 18}" text-anchor="middle" class="tick">{xt:+d}</text>')
    for yt in [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]:
        yg = float(sy(yt))
        parts.append(f'  <line x1="{px0}" y1="{yg:.1f}" x2="{px0 + pw}" y2="{yg:.1f}" stroke="{GRID}" stroke-width="0.9"/>')
        parts.append(f'  <line x1="{px0 - 4}" y1="{yg:.1f}" x2="{px0}" y2="{yg:.1f}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{px0 - 10}" y="{yg + 4:.1f}" text-anchor="end" class="tick">{yt:.1f}</text>')

    # Curves
    pts_phi1 = polyline_pts(sx(x_cm), sy(phi1))
    pts_phi2 = polyline_pts(sx(x_cm), sy(phi2))
    pts_bare = polyline_pts(sx(x_bare), sy(bare_phi2_norm))
    area_phi2 = f"{sx(x_cm[0]):.2f},{sy(0):.2f} {pts_phi2} {sx(x_cm[-1]):.2f},{sy(0):.2f}"

    parts.append(f'  <polygon points="{area_phi2}" fill="url(#prussian-fill)"/>')
    parts.append(f'  <polyline points="{pts_bare}" fill="none" stroke="{SLATE_REF}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    parts.append(f'  <polyline points="{pts_phi1}" fill="none" stroke="{TERRACOTTA}" stroke-width="2.4"/>')
    parts.append(f'  <polyline points="{pts_phi2}" fill="none" stroke="{PRUSSIAN}" stroke-width="2.7"/>')

    # Annotate thermal flux peak in the right reflector
    x_pk_r = -x_peak
    cx_pk, cy_pk = float(sx(x_pk_r)), float(sy(y_peak))
    parts.append(f'  <circle cx="{cx_pk:.1f}" cy="{cy_pk:.1f}" r="4.8" fill="{PRUSSIAN}" stroke="{PAPER}" stroke-width="1.6"/>')
    parts.append(f'  <line x1="{cx_pk - 58:.1f}" y1="{cy_pk - 52:.1f}" x2="{cx_pk - 6:.1f}" y2="{cy_pk - 7:.1f}" stroke="{PRUSSIAN}" stroke-width="1.4" marker-end="url(#arrow-prussian)"/>')
    parts.append(f'  <rect x="{cx_pk - 242:.1f}" y="{cy_pk - 90:.1f}" width="192" height="44" rx="4" fill="{PAPER}" stroke="{PRUSSIAN}" stroke-opacity="0.45"/>')
    parts.append(f'  <text x="{cx_pk - 232:.1f}" y="{cy_pk - 72:.1f}" class="anno" font-weight="600" fill="{PRUSSIAN}">Thermal Reflector Peak</text>')
    parts.append(f'  <text x="{cx_pk - 232:.1f}" y="{cy_pk - 56:.1f}" class="tick">x = {x_pk_r:+.1f} cm (low Sigma_a2)</text>')

    # Legend
    lx, ly = 112, 138
    parts.append(f'  <rect x="{lx}" y="{ly}" width="222" height="74" rx="4" fill="{PAPER}" stroke="{BORDER}"/>')
    parts.append(f'  <line x1="{lx + 12}" y1="{ly + 18}" x2="{lx + 36}" y2="{ly + 18}" stroke="{TERRACOTTA}" stroke-width="2.4"/>')
    parts.append(f'  <text x="{lx + 44}" y="{ly + 22}" class="anno">Fast Flux phi_1(x)</text>')
    parts.append(f'  <line x1="{lx + 12}" y1="{ly + 39}" x2="{lx + 36}" y2="{ly + 39}" stroke="{PRUSSIAN}" stroke-width="2.7"/>')
    parts.append(f'  <text x="{lx + 44}" y="{ly + 43}" class="anno">Thermal Flux phi_2(x)</text>')
    parts.append(f'  <line x1="{lx + 12}" y1="{ly + 60}" x2="{lx + 36}" y2="{ly + 60}" stroke="{SLATE_REF}" stroke-width="1.5" stroke-dasharray="5 4"/>')
    parts.append(f'  <text x="{lx + 44}" y="{ly + 64}" class="tick">Bare Core Cosine Ref.</text>')

    parts.append(f'  <rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" fill="none" stroke="{FRAME}" stroke-width="1.2"/>')

    parts.append(f'  <text x="{px0 + pw / 2:.1f}" y="{H - 22}" text-anchor="middle" class="axis-label">Spatial Position x from Core Centerline (cm)</text>')
    parts.append(f'  <text x="24" y="{py0 + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {py0 + ph / 2:.1f})" class="axis-label">Centerline-Normalized Flux phi_g(x) / phi_g(0)</text>')
    parts.append("</svg>\n")

    (OUT_DIR / "03-two-group-flux-profile.svg").write_text("\n".join(parts), encoding="utf-8")


def generate_04_inhour_kinetics() -> None:
    W, H = 960, 524
    beta = KEEPIN_U235_THERMAL.beta_eff
    lam1 = KEEPIN_U235_THERMAL.lambda_i[0]

    parts = [
        svg_header(
            W,
            H,
            "Six-Group Point Reactor Kinetics & Inhour Dispersion Relation",
            "Keepin (1965) U-235 Thermal Fission Data (beta_eff = 650 pcm, Lambda = 50 us) — Stiff Radau Implicit ODE Integration",
        )
    ]

    # Left Panel: Dominant Inhour Branch rho($) vs omega_0 (s^-1)
    x0, y0, pw, ph = 70, 102, 390, 342
    w_min, w_max = -0.020, 0.35
    r_min, r_max = -1.5, 1.25
    sx_l = lambda v: x0 + (np.asarray(v) - w_min) / (w_max - w_min) * pw
    sy_l = lambda v: y0 + ph - (np.asarray(v) - r_min) / (r_max - r_min) * ph

    parts.append(f'  <text x="{x0}" y="{y0 - 20}" class="panel-title">Inhour Relation: Reactivity vs. Inverse Period</text>')
    parts.append(f'  <text x="{x0}" y="{y0 - 5}" class="tick">Asymptote at omega = -lambda_1 = -0.0124 s^-1 (T_min = -80.6 s)</text>')
    parts.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="{PAPER}"/>')

    for wt in [0.0, 0.1, 0.2, 0.3]:
        xg = float(sx_l(wt))
        parts.append(f'  <line x1="{xg:.1f}" y1="{y0}" x2="{xg:.1f}" y2="{y0 + ph}" stroke="{GRID}" stroke-width="0.9"/>')
        parts.append(f'  <line x1="{xg:.1f}" y1="{y0 + ph}" x2="{xg:.1f}" y2="{y0 + ph + 4}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{xg:.1f}" y="{y0 + ph + 17}" text-anchor="middle" class="tick">{wt:.1f}</text>')
    for rt in [-1.0, -0.5, 0.0, 0.5, 1.0]:
        yg = float(sy_l(rt))
        stroke = CRIMSON if rt == 1.0 else (AXIS if rt == 0.0 else GRID)
        sw = "1.3" if rt == 1.0 else ("1.0" if rt == 0.0 else "0.9")
        dash = ' stroke-dasharray="5 3"' if rt == 1.0 else ""
        parts.append(f'  <line x1="{x0}" y1="{yg:.1f}" x2="{x0 + pw}" y2="{yg:.1f}" stroke="{stroke}" stroke-width="{sw}"{dash}/>')
        parts.append(f'  <line x1="{x0 - 4}" y1="{yg:.1f}" x2="{x0}" y2="{yg:.1f}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{x0 - 8}" y="{yg + 4:.1f}" text-anchor="end" class="tick">{rt:+.1f}$</text>')

    # Asymptote line at -lambda_1
    x_asym = float(sx_l(-lam1))
    parts.append(f'  <line x1="{x_asym:.1f}" y1="{y0}" x2="{x_asym:.1f}" y2="{y0 + ph}" stroke="{VIOLET}" stroke-dasharray="3 3" stroke-width="1.3"/>')

    # Dominant branch omega > -lam1
    w_dom = np.concatenate([
        np.linspace(-lam1 + 0.00055, 0.0, 120),
        np.linspace(0.0, w_max, 220),
    ])
    rho_dom = inhour_reactivity(w_dom) / beta
    mask = (rho_dom >= r_min) & (rho_dom <= r_max)
    parts.append(f'  <polyline points="{polyline_pts(sx_l(w_dom[mask]), sy_l(rho_dom[mask]))}" fill="none" stroke="{PRUSSIAN}" stroke-width="2.5"/>')

    # Operating points
    for dol, col, dy_off in [(0.25, PINE, -12), (0.50, TERRACOTTA, -12)]:
        sol = solve_inhour_roots(dol * beta)
        cx, cy = float(sx_l(sol.omega_0)), float(sy_l(dol))
        parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.4" fill="{col}" stroke="{PAPER}" stroke-width="1.5"/>')
        parts.append(f'  <text x="{cx + 8:.1f}" y="{cy + dy_off + 15:.1f}" class="anno-mono" fill="{col}">+${dol:.2f} (T={sol.asymptotic_period:.1f}s)</text>')

    parts.append(f'  <text x="{sx_l(0.205):.1f}" y="{sy_l(1.05):.1f}" class="badge" fill="{CRIMSON}">PROMPT CRITICAL (+$1.00 = beta)</text>')
    parts.append(f'  <rect x="{x0}" y="{y0}" width="{pw}" height="{ph}" fill="none" stroke="{FRAME}" stroke-width="1.2"/>')
    parts.append(f'  <text x="{x0 + pw / 2:.1f}" y="{H - 22}" text-anchor="middle" class="axis-label">Dominant Inverse Period omega_0 (s^-1)</text>')
    parts.append(f'  <text x="20" y="{y0 + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 20 {y0 + ph / 2:.1f})" class="axis-label">Reactivity rho (Dollars, rho / beta)</text>')

    # Right Panel: Step Reactivity Transients n(t)/n_0 (log10 scale, 0..25 s)
    rx0, ry0, rpw, rph = 536, 102, 390, 342
    t_eval = np.linspace(0.0, 25.0, 300)
    log_min, log_max = -1.2, 2.3
    sx_r = lambda v: rx0 + (np.asarray(v) / 25.0) * rpw
    sy_r = lambda v: ry0 + rph - (np.log10(np.clip(v, 10**log_min, 10**log_max)) - log_min) / (log_max - log_min) * rph

    parts.append(f'  <text x="{rx0}" y="{ry0 - 20}" class="panel-title">Point Kinetics Step Responses n(t) / n_0</text>')
    parts.append(f'  <text x="{rx0}" y="{ry0 - 5}" class="tick">Log-scale transient showing Prompt Jump + Delayed Asymptote</text>')
    parts.append(f'  <rect x="{rx0}" y="{ry0}" width="{rpw}" height="{rph}" fill="{PAPER}"/>')

    for tt in [0, 5, 10, 15, 20, 25]:
        xg = float(sx_r(tt))
        parts.append(f'  <line x1="{xg:.1f}" y1="{ry0}" x2="{xg:.1f}" y2="{ry0 + rph}" stroke="{GRID}" stroke-width="0.9"/>')
        parts.append(f'  <line x1="{xg:.1f}" y1="{ry0 + rph}" x2="{xg:.1f}" y2="{ry0 + rph + 4}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{xg:.1f}" y="{ry0 + rph + 17}" text-anchor="middle" class="tick">{tt}s</text>')
    for p10, lbl in [(-1, "0.1"), (0, "1.0"), (1, "10"), (2, "100")]:
        yg = float(ry0 + rph - (p10 - log_min) / (log_max - log_min) * rph)
        parts.append(f'  <line x1="{rx0}" y1="{yg:.1f}" x2="{rx0 + rpw}" y2="{yg:.1f}" stroke="{AXIS if p10 == 0 else GRID}" stroke-width="{1.0 if p10 == 0 else 0.9}"/>')
        parts.append(f'  <line x1="{rx0 - 4}" y1="{yg:.1f}" x2="{rx0}" y2="{yg:.1f}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{rx0 - 8}" y="{yg + 4:.1f}" text-anchor="end" class="tick">{lbl}</text>')

    cases = [
        (0.50, TERRACOTTA, "+$0.50 (+325 pcm)", 14.0),
        (0.25, PINE, "+$0.25 (+163 pcm)", 21.0),
        (-0.50, PRUSSIAN, "-$0.50 (-325 pcm)", 20.0),
        (-5.00, CRIMSON, "SCRAM -$5.00", 18.0),
    ]
    for dol, col, lbl, t_lbl in cases:
        res = solve_point_kinetics(dol * beta, (0.0, 25.0), t_eval=t_eval)
        mask_r = (res.n >= 10**log_min) & (res.n <= 10**log_max)
        parts.append(f'  <polyline points="{polyline_pts(sx_r(res.t[mask_r]), sy_r(res.n[mask_r]))}" fill="none" stroke="{col}" stroke-width="2.3"/>')
        y_at = float(np.interp(t_lbl, res.t, res.n))
        y_at = float(np.clip(y_at, 10**(log_min + 0.1), 10**(log_max - 0.12)))
        ly = float(sy_r(y_at)) - 9 if dol > 0 else float(sy_r(y_at)) + 15
        parts.append(f'  <text x="{sx_r(t_lbl):.1f}" y="{ly:.1f}" text-anchor="middle" class="anno-mono" fill="{col}">{lbl}</text>')

    parts.append(f'  <rect x="{rx0}" y="{ry0}" width="{rpw}" height="{rph}" fill="none" stroke="{FRAME}" stroke-width="1.2"/>')
    parts.append(f'  <text x="{rx0 + rpw / 2:.1f}" y="{H - 22}" text-anchor="middle" class="axis-label">Time After Reactivity Step t (s)</text>')
    parts.append(f'  <text x="{rx0 - 44}" y="{ry0 + rph / 2:.1f}" text-anchor="middle" transform="rotate(-90 {rx0 - 44} {ry0 + rph / 2:.1f})" class="axis-label">Relative Power n(t) / n_0 (log)</text>')
    parts.append("</svg>\n")

    (OUT_DIR / "04-inhour-and-kinetics.svg").write_text("\n".join(parts), encoding="utf-8")


def generate_05_xenon() -> None:
    W, H = 960, 524
    t_h = np.linspace(0.0, 50.0, 501)
    excess_pcm = 10000.0

    flux_cases = [
        (1.0e13, PINE, "phi_0 = 1e13"),
        (5.0e13, PRUSSIAN, "phi_0 = 5e13"),
        (1.0e14, TERRACOTTA, "phi_0 = 1e14"),
        (2.0e14, CRIMSON, "phi_0 = 2e14 n/cm^2/s"),
    ]
    results = [solve_xenon_shutdown(phi, t_hours=t_h, excess_reactivity_pcm=excess_pcm) for phi, _, _ in flux_cases]

    px0, py0, pw, ph = 84, 86, 840, 358
    xmax, ymax = 50.0, 29000.0
    sx = lambda v: px0 + (np.asarray(v) / xmax) * pw
    sy = lambda v: py0 + ph - (np.asarray(v) / ymax) * ph

    parts = [
        svg_header(
            W,
            H,
            "Xe-135 Post-Shutdown Poisoning Transients & Reactor Dead-Time",
            "Coupled I-135 (T_1/2 = 6.7 h) -> Xe-135 (T_1/2 = 9.2 h, sigma_a = 2.65 Mb) Shutdown Reactivity Worth",
        )
    ]
    parts.append(f'  <rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" fill="{PAPER}"/>')

    # Gridlines
    for xt in range(0, 51, 5):
        xg = float(sx(xt))
        parts.append(f'  <line x1="{xg:.1f}" y1="{py0}" x2="{xg:.1f}" y2="{py0 + ph}" stroke="{GRID}" stroke-width="0.9"/>')
        parts.append(f'  <line x1="{xg:.1f}" y1="{py0 + ph}" x2="{xg:.1f}" y2="{py0 + ph + 4}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{xg:.1f}" y="{py0 + ph + 18}" text-anchor="middle" class="tick">{xt} h</text>')
    for yt in range(0, 28001, 5000):
        yg = float(sy(yt))
        parts.append(f'  <line x1="{px0}" y1="{yg:.1f}" x2="{px0 + pw}" y2="{yg:.1f}" stroke="{GRID}" stroke-width="0.9"/>')
        parts.append(f'  <line x1="{px0 - 4}" y1="{yg:.1f}" x2="{px0}" y2="{yg:.1f}" stroke="{AXIS}" stroke-width="1"/>')
        parts.append(f'  <text x="{px0 - 10}" y="{yg + 4:.1f}" text-anchor="end" class="tick">{yt // 1000}k</text>')

    # Shaded Dead-Time region for phi0 = 1e14 above excess_pcm = 10,000 pcm
    res_1e14 = results[2]
    y_ex = float(sy(excess_pcm))
    if res_1e14.dead_time_start_hours is not None and res_1e14.dead_time_end_hours is not None:
        m_dead = (t_h >= res_1e14.dead_time_start_hours) & (t_h <= res_1e14.dead_time_end_hours)
        dead_pts = polyline_pts(sx(t_h[m_dead]), sy(res_1e14.worth_pcm[m_dead]))
        poly_dead = f"{sx(res_1e14.dead_time_start_hours):.2f},{y_ex:.2f} {dead_pts} {sx(res_1e14.dead_time_end_hours):.2f},{y_ex:.2f}"
        parts.append(f'  <polygon points="{poly_dead}" fill="url(#crimson-fill)"/>')
        x_ds = float(sx(res_1e14.dead_time_start_hours))
        x_de = float(sx(res_1e14.dead_time_end_hours))
        parts.append(f'  <line x1="{x_ds:.1f}" y1="{y_ex:.1f}" x2="{x_ds:.1f}" y2="{py0 + ph}" stroke="{TERRACOTTA}" stroke-dasharray="3 3" opacity="0.65"/>')
        parts.append(f'  <line x1="{x_de:.1f}" y1="{y_ex:.1f}" x2="{x_de:.1f}" y2="{py0 + ph}" stroke="{TERRACOTTA}" stroke-dasharray="3 3" opacity="0.65"/>')
        parts.append(f'  <line x1="{x_ds + 4:.1f}" y1="{y_ex + 22:.1f}" x2="{x_de - 4:.1f}" y2="{y_ex + 22:.1f}" stroke="{CRIMSON}" stroke-width="1.5" marker-start="url(#arrow-crimson)" marker-end="url(#arrow-crimson)"/>')
        parts.append(
            f'  <text x="{(x_ds + x_de) / 2:.1f}" y="{y_ex + 38:.1f}" text-anchor="middle" class="anno-mono" fill="{CRIMSON}">'
            f'Dead-Time (1e14): {res_1e14.dead_time_start_hours:.1f}h - {res_1e14.dead_time_end_hours:.1f}h ({res_1e14.dead_time_duration_hours:.1f} h)</text>'
        )

    # Excess reactivity horizontal threshold
    parts.append(f'  <line x1="{px0}" y1="{y_ex:.1f}" x2="{px0 + pw}" y2="{y_ex:.1f}" stroke="{CRIMSON}" stroke-width="1.6" stroke-dasharray="6 4"/>')
    parts.append(f'  <text x="{px0 + pw - 10}" y="{y_ex - 8:.1f}" text-anchor="end" class="badge" fill="{CRIMSON}">AVAILABLE EXCESS REACTIVITY = 10,000 pcm (10% dk/k)</text>')

    # Plot curves + peak markers
    for (phi, col, lbl), res in zip(flux_cases, results):
        parts.append(f'  <polyline points="{polyline_pts(sx(res.t_hours), sy(res.worth_pcm))}" fill="none" stroke="{col}" stroke-width="2.4"/>')
        cx, cy = float(sx(res.peak_time_hours)), float(sy(res.peak_worth_pcm))
        parts.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="4.3" fill="{col}" stroke="{PAPER}" stroke-width="1.5"/>')
        dy_t = -11 if phi >= 5e13 else -9
        parts.append(
            f'  <text x="{cx + 12:.1f}" y="{cy + dy_t:.1f}" class="anno-mono" fill="{col}">'
            f'{lbl}  (peak {res.peak_worth_pcm:,.0f} pcm @ {res.peak_time_hours:.1f} h)</text>'
        )

    # Governing mechanism box
    bx, by = 562, 108
    parts.append(f'  <rect x="{bx}" y="{by}" width="342" height="102" rx="4" fill="{SUBTLE_BG}" stroke="{BORDER}"/>')
    parts.append(f'  <text x="{bx + 14}" y="{by + 22}" class="panel-title">Post-Shutdown Poisoning Mechanism</text>')
    parts.append(f'  <text x="{bx + 14}" y="{by + 42}" class="anno" fill="{SECONDARY}">1. Burnout sink (sigma_aX * phi * X) drops to zero.</text>')
    parts.append(f'  <text x="{bx + 14}" y="{by + 60}" class="anno" fill="{SECONDARY}">2. Stored I-135 (6.7 h) decays into Xe-135 (9.2 h).</text>')
    parts.append(f'  <text x="{bx + 14}" y="{by + 78}" class="anno" fill="{SECONDARY}">3. Restart is precluded while |rho_Xe| &gt; rho_excess</text>')
    parts.append(f'  <text x="{bx + 26}" y="{by + 93}" class="anno" fill="{CRIMSON}">until decay restores positive excess margin.</text>')

    parts.append(f'  <rect x="{px0}" y="{py0}" width="{pw}" height="{ph}" fill="none" stroke="{FRAME}" stroke-width="1.2"/>')

    parts.append(f'  <text x="{px0 + pw / 2:.1f}" y="{H - 22}" text-anchor="middle" class="axis-label">Time After Reactor Shutdown (hours)</text>')
    parts.append(f'  <text x="24" y="{py0 + ph / 2:.1f}" text-anchor="middle" transform="rotate(-90 24 {py0 + ph / 2:.1f})" class="axis-label">Negative Xenon Worth |rho_Xe| (pcm)</text>')
    parts.append("</svg>\n")

    (OUT_DIR / "05-xenon-dead-time.svg").write_text("\n".join(parts), encoding="utf-8")


def generate_06_curriculum_dag() -> None:
    W, H = 960, 566
    parts = [
        svg_header(
            W,
            H,
            "18-Chapter Reactor Physics Curriculum Architecture & Dependency Map",
            "Xie Zhongsheng (4th Ed.) · Lamarsh & Baratta (4th Ed.) · Duderstadt & Hamilton (1976) · Stacey (3rd Ed.) · Keepin (1965)",
        )
    ]

    tiers = [
        ("TIER I · MICROSCOPIC & MODERATION", PRUSSIAN, 92, [
            ("01", "Binding Energy", "& SEMF"),
            ("02", "Decay Chains", "& Bateman"),
            ("03", "Cross Sections", "& Doppler"),
            ("04", "Moderation &", "Slowing Down"),
        ]),
        ("TIER II · DIFFUSION & CRITICALITY", STEEL, 184, [
            ("05", "Thermal Spectra", "& 6-Factor"),
            ("06", "Diffusion Theory", "& Fick's Law"),
            ("07", "Bare Reactors", "B_g^2 = B_m^2"),
            ("08", "Reflected Cores", "& Albedo"),
            ("09", "Two-Group", "Diffusion"),
        ]),
        ("TIER III · KINETICS, FEEDBACK & FUEL", TERRACOTTA, 276, [
            ("10", "Point Kinetics", "& Inhour Eq."),
            ("11", "Doppler & Mod.", "Feedback"),
            ("12", "Xe-135 / Sm-149", "Poisoning"),
            ("13", "Burnup & Pu", "Breeding"),
        ]),
        ("TIER IV · CORE DESIGN & TRANSPORT", VIOLET, 368, [
            ("14", "Control Rods", "& 1/M Approach"),
            ("15", "Core Loading", "& Peaking F_q"),
            ("16", "Boltzmann", "Transport S_N/P_N"),
        ]),
        ("TIER V · REACTOR SYSTEMS & FRONTIER", PINE, 460, [
            ("17", "PWR (HPR1000),", "SMRs & Marine"),
            ("18", "Gen-IV (HTGR,", "SFR, MSR) & Fusion"),
        ]),
    ]

    box_centers: dict[str, tuple[float, float, float, float]] = {}

    for label, col, y, items in tiers:
        n = len(items)
        bw = 152 if n <= 4 else 142
        bh = 52
        gap = 18 if n <= 4 else 14
        total_w = n * bw + (n - 1) * gap
        start_x = 225 + (705 - total_w) / 2.0

        parts.append(f'  <rect x="24" y="{y - 10}" width="912" height="{bh + 20}" rx="5" fill="{SUBTLE_BG}" stroke="{BORDER}"/>')
        parts.append(f'  <rect x="24" y="{y - 10}" width="4" height="{bh + 20}" rx="1.5" fill="{col}"/>')
        parts.append(f'  <text x="40" y="{y + 20}" class="badge" fill="{col}">{xml_escape(label)}</text>')

        for idx, (num, l1, l2) in enumerate(items):
            bx = start_x + idx * (bw + gap)
            box_centers[num] = (bx + bw / 2.0, y, y + bh, bx)

    # Dependency edges drawn behind nodes
    edges = [
        ("01", "02"), ("01", "03"), ("03", "04"),
        ("03", "05"), ("04", "05"), ("04", "06"),
        ("05", "07"), ("06", "07"), ("07", "08"), ("08", "09"), ("05", "09"),
        ("02", "10"), ("09", "10"), ("03", "11"), ("10", "11"), ("02", "12"), ("09", "12"), ("05", "13"), ("12", "13"),
        ("09", "14"), ("10", "14"), ("09", "15"), ("13", "15"), ("06", "16"), ("09", "16"),
        ("14", "17"), ("15", "17"), ("11", "17"), ("13", "18"), ("16", "18"), ("17", "18"),
    ]
    for src, dst in edges:
        x1, y1_top, y1_bot, _ = box_centers[src]
        x2, y2_top, y2_bot, _ = box_centers[dst]
        if abs(y1_top - y2_top) < 5:
            continue
        ym = (y1_bot + y2_top) / 2.0
        parts.append(
            f'  <path d="M {x1:.1f} {y1_bot:.1f} C {x1:.1f} {ym:.1f}, {x2:.1f} {ym:.1f}, {x2:.1f} {y2_top - 2:.1f}" '
            f'fill="none" stroke="#9CA3AF" stroke-width="1.15" opacity="0.82" marker-end="url(#arrow-muted)"/>'
        )

    # Chapter nodes on top
    for label, col, y, items in tiers:
        n = len(items)
        bw = 152 if n <= 4 else 142
        bh = 52
        gap = 18 if n <= 4 else 14
        total_w = n * bw + (n - 1) * gap
        start_x = 225 + (705 - total_w) / 2.0
        for idx, (num, l1, l2) in enumerate(items):
            bx = start_x + idx * (bw + gap)
            parts.append(f'  <rect x="{bx:.1f}" y="{y}" width="{bw}" height="{bh}" rx="5" fill="{PAPER}" stroke="{col}" stroke-width="1.25"/>')
            parts.append(f'  <rect x="{bx + 6:.1f}" y="{y + 7}" width="24" height="16" rx="3" fill="{col}" opacity="0.11"/>')
            parts.append(f'  <text x="{bx + 18:.1f}" y="{y + 18.5}" text-anchor="middle" class="badge" fill="{col}">{num}</text>')
            parts.append(f'  <text x="{bx + 36:.1f}" y="{y + 20}" class="anno" font-weight="600">{xml_escape(l1)}</text>')
            parts.append(f'  <text x="{bx + 36:.1f}" y="{y + 38}" class="tick" fill="{SECONDARY}">{xml_escape(l2)}</text>')

    parts.append("</svg>\n")
    (OUT_DIR / "06-curriculum-dag.svg").write_text("\n".join(parts), encoding="utf-8")


def main() -> None:
    generate_01_semf()
    generate_02_bateman()
    generate_03_two_group_flux()
    generate_04_inhour_kinetics()
    generate_05_xenon()
    generate_06_curriculum_dag()
    svgs = sorted(OUT_DIR.glob("*.svg"))
    print(f"Generated {len(svgs)} publication-grade SVG figures in {OUT_DIR}:")
    for p in svgs:
        print(f"  - {p.name} ({p.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
