#!/usr/bin/env python3
"""Generate the StateLong-Bench principle diagram (editable SVG + high-DPI PNG).

Illustrates real benchmark task SL-011-32K (32-section Transformer textbook,
Decoder-Only attention dropout) showing:
  1. A shared prompt specifying bounds and relative updates without a fixed answer;
  2. Three independent writer trajectories across 32K tokens (two distinct valid
     trajectories + one stale-state drift failure that misses the Section 23 cut);
  3. Two-stage writer-grounded evaluation (Stage 1 quote-verified anchor extraction,
     Stage 2 deterministic Python target derivation and blind verdict comparison).
"""
from __future__ import annotations

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

# ---------------------------------------------------------------------------
# Typography & Academic Palette (harmonized with ContractFirst Fig. 2)
# ---------------------------------------------------------------------------
plt.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["Liberation Serif", "DejaVu Serif", "Times New Roman"],
        "mathtext.fontset": "stix",
        "svg.fonttype": "none",  # keep text editable in SVG output
        "axes.edgecolor": "none",
    }
)

C_BG = "#FFFFFF"
C_TEXT = "#111827"
C_SUBTEXT = "#475569"
C_MUTED = "#64748B"
C_BORDER = "#CBD5E1"
C_CARD_BG = "#F8FAFC"
C_DIVIDER = "#E2E8F0"

# Semantic palette
C_NAVY = "#2B5B84"
C_NAVY_BG = "#EDF4FA"
C_NAVY_EDGE = "#8BB0CE"

C_TEAL = "#257A74"
C_TEAL_BG = "#EAF5F4"
C_TEAL_EDGE = "#82BEB9"

C_CRIMSON = "#B8332A"
C_CRIMSON_BG = "#FDEEEC"
C_CRIMSON_EDGE = "#DFA09B"

C_SLATE_BG = "#F1F5F9"
C_SLATE_EDGE = "#94A3B8"
C_ARROW = "#475569"


def add_box(
    ax,
    x: float,
    y: float,
    w: float,
    h: float,
    *,
    fc: str = "#FFFFFF",
    ec: str = C_BORDER,
    lw: float = 1.0,
    radius: float = 0.13,
    ls: str = "-",
    zorder: int = 2,
) -> FancyBboxPatch:
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=fc,
        edgecolor=ec,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(patch)
    return patch


def add_arrow(
    ax,
    x1: float,
    y1: float,
    x2: float,
    y2: float,
    *,
    color: str = C_ARROW,
    lw: float = 1.25,
    ls: str = "-",
    ms: float = 10.2,
    zorder: int = 4,
) -> None:
    arr = FancyArrowPatch(
        (x1, y1),
        (x2, y2),
        arrowstyle="-|>,head_length=4.5,head_width=2.6",
        mutation_scale=ms / 10.0,
        color=color,
        linewidth=lw,
        linestyle=ls,
        zorder=zorder,
    )
    ax.add_patch(arr)


def draw_check_icon(ax, cx: float, cy: float, color: str, scale: float = 0.070, zorder: int = 5) -> None:
    """Crisp vector checkmark (avoids missing Unicode glyphs in serif fonts)."""
    xs = [cx - 0.95 * scale, cx - 0.15 * scale, cx + 1.05 * scale]
    ys = [cy - 0.05 * scale, cy - 0.80 * scale, cy + 0.85 * scale]
    ax.plot(xs, ys, color=color, lw=1.85, solid_capstyle="round", solid_joinstyle="round", zorder=zorder)


def draw_cross_icon(ax, cx: float, cy: float, color: str, scale: float = 0.056, zorder: int = 5) -> None:
    """Crisp vector X mark (avoids missing Unicode glyphs in serif fonts)."""
    ax.plot(
        [cx - scale, cx + scale],
        [cy - scale, cy + scale],
        color=color,
        lw=1.8,
        solid_capstyle="round",
        zorder=zorder,
    )
    ax.plot(
        [cx - scale, cx + scale],
        [cy + scale, cy - scale],
        color=color,
        lw=1.8,
        solid_capstyle="round",
        zorder=zorder,
    )


def build_diagram(out_dir: Path) -> None:
    fig_w, fig_h = 14.2, 5.42
    fig, ax = plt.subplots(figsize=(fig_w, fig_h), dpi=300)
    fig.patch.set_facecolor(C_BG)
    ax.set_facecolor(C_BG)
    ax.set_xlim(0.0, fig_w)
    ax.set_ylim(0.0, fig_h)
    ax.axis("off")

    # Outer white card frame (crisp on both GitHub light & dark themes)
    add_box(ax, 0.09, 0.09, fig_w - 0.18, fig_h - 0.18, fc="#FFFFFF", ec="#E2E8F0", lw=1.0, radius=0.16, zorder=0)

    # -----------------------------------------------------------------------
    # Simplified Top Header
    # -----------------------------------------------------------------------
    ax.text(
        0.38,
        5.00,
        "StateLong-Bench: Writer-Grounded Evaluation",
        fontsize=15.0,
        fontweight="bold",
        color=C_TEXT,
        va="center",
        ha="left",
    )
    ax.text(
        fig_w - 0.38,
        5.00,
        "SL-011-32K  ·  Transformer Textbook",
        fontsize=10.3,
        color=C_MUTED,
        va="center",
        ha="right",
    )
    ax.plot([0.38, fig_w - 0.38], [4.73, 4.73], color=C_DIVIDER, lw=0.95, zorder=1)

    # -----------------------------------------------------------------------
    # Three Main Panels (no bottom summary strip — balanced margins)
    #   Panel 1 (Left):   Shared Prompt         x = 0.38 .. 3.04 (w = 2.66)
    #   Panel 2 (Center): Writer Trajectories   x = 3.36 .. 8.66 (w = 5.30)
    #   Panel 3 (Right):  Two-Stage Grader      x = 8.98 .. 13.82 (w = 4.84)
    # -----------------------------------------------------------------------
    panel_y = 0.28
    panel_h = 4.28

    # Panel 1: Shared Prompt
    p1_x, p1_w = 0.38, 2.66
    add_box(ax, p1_x, panel_y, p1_w, panel_h, fc="#FFFFFF", ec=C_BORDER, lw=1.05, radius=0.14, zorder=1)
    ax.text(p1_x + 0.16, panel_y + panel_h - 0.26, "INPUT", fontsize=8.0, fontweight="bold", color=C_MUTED, va="center")
    ax.text(p1_x + 0.72, panel_y + panel_h - 0.26, "Shared Prompt", fontsize=11.0, fontweight="bold", color=C_TEXT, va="center")
    ax.plot([p1_x + 0.15, p1_x + p1_w - 0.15], [panel_y + panel_h - 0.50, panel_y + panel_h - 0.50], color=C_DIVIDER, lw=0.8)

    # Prompt sub-card 1: Anchor Bounds
    add_box(ax, p1_x + 0.15, panel_y + 2.74, p1_w - 0.30, 0.90, fc=C_CARD_BG, ec=C_DIVIDER, lw=0.85, radius=0.09, zorder=2)
    ax.text(p1_x + 0.26, panel_y + 3.43, "Sec 2  ·  Writer Anchor", fontsize=9.0, fontweight="bold", color=C_NAVY, va="center")
    ax.text(
        p1_x + 0.26,
        panel_y + 3.03,
        "Decoder-Only dropout\n"
        r"$p_0 \in [0.05,\; 0.30]$",
        fontsize=9.1,
        color=C_TEXT,
        va="center",
        linespacing=1.35,
    )

    # Prompt sub-card 2: Relative Updates
    add_box(ax, p1_x + 0.15, panel_y + 1.12, p1_w - 0.30, 1.48, fc=C_CARD_BG, ec=C_DIVIDER, lw=0.85, radius=0.09, zorder=2)
    ax.text(p1_x + 0.26, panel_y + 2.41, "Relative Updates", fontsize=9.0, fontweight="bold", color=C_TEXT, va="center")
    rules = [
        ("Sec 8", "Halve $p$", r"$\times\,0.50$"),
        ("Sec 16", "Cut 20%", r"$\times\,0.80$"),
        ("Sec 23", "Cut 25%", r"$\times\,0.75$"),
        ("Sec 30", "Report active $p$", ""),
    ]
    for idx, (sec, desc, mult) in enumerate(rules):
        ry = panel_y + 2.11 - idx * 0.285
        add_box(ax, p1_x + 0.24, ry - 0.098, 0.54, 0.196, fc="#FFFFFF", ec=C_BORDER, lw=0.7, radius=0.05, zorder=3)
        ax.text(p1_x + 0.51, ry, sec, fontsize=7.8, fontweight="bold", color=C_SUBTEXT, ha="center", va="center", zorder=4)
        ax.text(p1_x + 0.87, ry, desc, fontsize=8.6, color=C_TEXT, ha="left", va="center", zorder=4)
        if mult:
            ax.text(p1_x + p1_w - 0.25, ry, mult, fontsize=8.4, fontweight="bold", color=C_SUBTEXT, ha="right", va="center", zorder=4)

    # Bottom insight note inside Panel 1
    add_box(ax, p1_x + 0.15, panel_y + 0.16, p1_w - 0.30, 0.82, fc=C_NAVY_BG, ec=C_NAVY_EDGE, lw=0.85, radius=0.09, zorder=2)
    ax.text(
        p1_x + p1_w / 2.0,
        panel_y + 0.57,
        "Same prompt, multiple valid\n"
        r"answers: different $p_0$ choices" "\n"
        "can both be 100% consistent.",
        fontsize=8.5,
        color=C_NAVY,
        ha="center",
        va="center",
        linespacing=1.32,
        zorder=3,
    )

    # Panel 2: Independent Writer Trajectories
    p2_x, p2_w = 3.36, 5.30
    add_box(ax, p2_x, panel_y, p2_w, panel_h, fc="#FFFFFF", ec=C_BORDER, lw=1.05, radius=0.14, zorder=1)
    ax.text(p2_x + 0.16, panel_y + panel_h - 0.26, "GENERATION", fontsize=8.0, fontweight="bold", color=C_MUTED, va="center")
    ax.text(p2_x + 1.24, panel_y + panel_h - 0.26, "Writer Trajectories (32 Sections)", fontsize=11.0, fontweight="bold", color=C_TEXT, va="center")
    ax.plot([p2_x + 0.15, p2_x + p2_w - 0.15], [panel_y + panel_h - 0.50, panel_y + panel_h - 0.50], color=C_DIVIDER, lw=0.8)

    # Column header timeline inside Panel 2 (prominent section numbers & ops)
    col_xs = [4.01, 5.01, 6.01, 7.01, 8.01]
    col_headers = [
        ("Sec 2", r"Choose $p_0$"),
        ("Sec 8", r"$\times\,0.50$"),
        ("Sec 16", r"$\times\,0.80$"),
        ("Sec 23", r"$\times\,0.75$"),
        ("Sec 30", "Report"),
    ]
    hdr_y = panel_y + panel_h - 0.78
    for cx, (top_l, bot_l) in zip(col_xs, col_headers):
        ax.text(cx, hdr_y + 0.08, top_l, fontsize=9.7, fontweight="bold", color=C_TEXT, ha="center", va="center")
        ax.text(cx, hdr_y - 0.15, bot_l, fontsize=8.6, fontweight="bold", color=C_SUBTEXT, ha="center", va="center")

    # Subtle vertical dotted guide lines
    for cx in col_xs:
        ax.plot([cx, cx], [panel_y + 0.18, hdr_y - 0.27], color="#E5E9F0", lw=0.8, ls=":", zorder=1)

    # Panel 3: Two-Stage Executable Grader
    p3_x, p3_w = 8.98, 4.84
    add_box(ax, p3_x, panel_y, p3_w, panel_h, fc="#FFFFFF", ec=C_BORDER, lw=1.05, radius=0.14, zorder=1)
    ax.text(p3_x + 0.16, panel_y + panel_h - 0.26, "EVALUATION", fontsize=8.0, fontweight="bold", color=C_MUTED, va="center")
    ax.text(p3_x + 1.24, panel_y + panel_h - 0.26, "Two-Stage Executable Grader", fontsize=11.0, fontweight="bold", color=C_TEXT, va="center")
    ax.plot([p3_x + 0.15, p3_x + p3_w - 0.15], [panel_y + panel_h - 0.50, panel_y + panel_h - 0.50], color=C_DIVIDER, lw=0.8)

    # Sub-column positions inside Panel 3 (spacious arrow gaps & uncrowded CONTRADICTION pill)
    # Usable x: p3_x + 0.22 .. p3_x + 4.62 (4.40 in)
    #   b1_w = 0.94  -> [0.22, 1.16], center = 0.69
    #   gap  = 0.29  -> [1.16, 1.45]
    #   b2_w = 1.20  -> [1.45, 2.65], center = 2.05
    #   gap  = 0.29  -> [2.65, 2.94]
    #   v_w  = 1.68  -> [2.94, 4.62], center = 3.78
    s1_cx = p3_x + 0.69
    s2_cx = p3_x + 2.05
    vd_cx = p3_x + 3.78

    b1_w, b1_h = 0.94, 0.54
    b2_w, b2_h = 1.20, 0.54
    v_w, v_h = 1.68, 0.46

    ax.text(s1_cx, hdr_y + 0.08, "Stage 1", fontsize=9.5, fontweight="bold", color=C_NAVY, ha="center", va="center")
    ax.text(s1_cx, hdr_y - 0.15, r"Extract $p_0$", fontsize=8.5, color=C_SUBTEXT, ha="center", va="center")

    ax.text(s2_cx, hdr_y + 0.08, "Stage 2", fontsize=9.5, fontweight="bold", color=C_NAVY, ha="center", va="center")
    ax.text(s2_cx, hdr_y - 0.15, r"$p^{\!*}\!=\!0.30\,p_0$", fontsize=8.5, fontweight="bold", color=C_SUBTEXT, ha="center", va="center")

    ax.text(vd_cx, hdr_y + 0.08, "Verdict", fontsize=9.5, fontweight="bold", color=C_TEXT, ha="center", va="center")
    ax.text(vd_cx, hdr_y - 0.15, "Blind Check", fontsize=8.5, color=C_SUBTEXT, ha="center", va="center")

    # -----------------------------------------------------------------------
    # Three Aligned Writer Swimlanes
    # -----------------------------------------------------------------------
    lanes = [
        {
            "y_center": 2.97,
            "title": "Writer A  ·  Valid Choice 1",
            "color": C_NAVY,
            "bg": C_NAVY_BG,
            "edge": C_NAVY_EDGE,
            "vals": ["0.20", "0.10", "0.08", "0.06", "0.06"],
            "drift_idx": None,
            "s1": r"$p_0 = 0.20$",
            "s1_sub": "valid",
            "s2": r"$p^{\!*}\!=\!0.06$",
            "s2_sub": "obs: 0.06",
            "verdict": "PASS",
            "is_fail": False,
        },
        {
            "y_center": 1.94,
            "title": "Writer B  ·  Valid Choice 2",
            "color": C_TEAL,
            "bg": C_TEAL_BG,
            "edge": C_TEAL_EDGE,
            "vals": ["0.30", "0.15", "0.12", "0.09", "0.09"],
            "drift_idx": None,
            "s1": r"$p_0 = 0.30$",
            "s1_sub": "valid",
            "s2": r"$p^{\!*}\!=\!0.09$",
            "s2_sub": "obs: 0.09",
            "verdict": "PASS",
            "is_fail": False,
        },
        {
            "y_center": 0.91,
            "title": "Writer C  ·  Stale-State Drift",
            "color": C_CRIMSON,
            "bg": C_CRIMSON_BG,
            "edge": C_CRIMSON_EDGE,
            "vals": ["0.20", "0.10", "0.08", "0.08*", "0.08"],
            "drift_idx": 3,
            "s1": r"$p_0 = 0.20$",
            "s1_sub": "valid",
            "s2": r"$p^{\!*}\!=\!0.06$",
            "s2_sub": r"obs: 0.08 $\neq$ 0.06",
            "verdict": "CONTRADICTION",
            "is_fail": True,
        },
    ]

    lane_h = 0.92
    node_w = 0.72
    node_h = 0.40

    for lane in lanes:
        yc = lane["y_center"]
        col = lane["color"]
        bg = lane["bg"]
        edge = lane["edge"]
        is_fail = lane["is_fail"]

        # Unified vertical midline across all three panels
        row_y = yc - 0.05

        # Swimlane cards in Panel 2 & Panel 3
        add_box(
            ax,
            p2_x + 0.13,
            yc - lane_h / 2.0,
            p2_w - 0.26,
            lane_h,
            fc="#FAFBFD" if not is_fail else "#FFF9F8",
            ec=C_DIVIDER if not is_fail else "#F0CFCA",
            lw=0.8,
            radius=0.09,
            zorder=1,
        )
        add_box(
            ax,
            p3_x + 0.13,
            yc - lane_h / 2.0,
            p3_w - 0.26,
            lane_h,
            fc="#FAFBFD" if not is_fail else "#FFF9F8",
            ec=C_DIVIDER if not is_fail else "#F0CFCA",
            lw=0.8,
            radius=0.09,
            zorder=1,
        )

        # Lane title
        ax.text(
            p2_x + 0.25,
            yc + 0.305,
            lane["title"],
            fontsize=8.9,
            fontweight="bold",
            color=col,
            ha="left",
            va="center",
            zorder=3,
        )

        # Panel 1 -> Panel 2 connector
        add_arrow(
            ax,
            p1_x + p1_w + 0.035,
            row_y,
            p2_x - 0.035,
            row_y,
            color=C_ARROW if is_fail else col,
            lw=1.25,
            ms=10.0,
            zorder=4,
        )

        # Five section nodes across Panel 2
        for i, (cx, val) in enumerate(zip(col_xs, lane["vals"])):
            is_drift_node = lane["drift_idx"] == i
            is_report_node = i == 4
            if is_drift_node:
                nfc, nec, nls, ntc = C_CRIMSON_BG, C_CRIMSON, "--", C_CRIMSON
            elif is_report_node and is_fail:
                nfc, nec, nls, ntc = C_CRIMSON_BG, C_CRIMSON, "-", C_CRIMSON
            elif is_report_node:
                nfc, nec, nls, ntc = bg, col, "-", col
            elif i == 0:
                if is_fail:
                    nfc, nec, nls, ntc = C_SLATE_BG, C_SLATE_EDGE, "-", C_TEXT
                else:
                    nfc, nec, nls, ntc = bg, edge, "-", col
            else:
                nfc, nec, nls, ntc = "#FFFFFF", C_BORDER if is_fail else edge, "-", C_TEXT

            add_box(
                ax,
                cx - node_w / 2.0,
                row_y - node_h / 2.0,
                node_w,
                node_h,
                fc=nfc,
                ec=nec,
                lw=1.3 if (is_report_node or is_drift_node) else 0.95,
                ls=nls,
                radius=0.08,
                zorder=3,
            )
            ax.text(
                cx,
                row_y,
                val,
                fontsize=10.6,
                fontweight="bold" if (i in (0, 4) or is_drift_node) else "normal",
                color=ntc,
                ha="center",
                va="center",
                zorder=4,
            )

            # Arrow to next section node
            if i < len(col_xs) - 1:
                next_is_drift = lane["drift_idx"] == (i + 1)
                arr_col = (
                    C_CRIMSON
                    if (next_is_drift or (is_fail and i >= 3))
                    else (C_ARROW if is_fail else col)
                )
                add_arrow(
                    ax,
                    cx + node_w / 2.0 + 0.025,
                    row_y,
                    col_xs[i + 1] - node_w / 2.0 - 0.025,
                    row_y,
                    color=arr_col,
                    lw=1.2,
                    ls="--" if next_is_drift else "-",
                    ms=9.2,
                    zorder=4,
                )

        # Drift note directly beneath Writer C's Sec 23 node
        if is_fail:
            ax.text(
                col_xs[3],
                yc - 0.355,
                "*misses −25%",
                fontsize=7.8,
                fontweight="bold",
                style="italic",
                color=C_CRIMSON,
                ha="center",
                va="center",
                zorder=4,
            )

        # Panel 2 -> Panel 3 connector
        add_arrow(
            ax,
            p2_x + p2_w + 0.035,
            row_y,
            p3_x - 0.035,
            row_y,
            color=col,
            lw=1.25,
            ms=10.0,
            zorder=4,
        )

        # Stage 1 box
        add_box(ax, s1_cx - b1_w / 2.0, row_y - b1_h / 2.0, b1_w, b1_h, fc="#FFFFFF", ec=C_BORDER, lw=0.9, radius=0.08, zorder=3)
        ax.text(s1_cx, row_y + 0.105, lane["s1"], fontsize=9.6, fontweight="bold", color=C_TEXT, ha="center", va="center", zorder=4)
        ax.text(s1_cx, row_y - 0.13, lane["s1_sub"], fontsize=8.0, color=C_MUTED, ha="center", va="center", zorder=4)

        # Stage 1 -> Stage 2 arrow (clear visible shaft + head)
        add_arrow(ax, s1_cx + b1_w / 2.0 + 0.03, row_y, s2_cx - b2_w / 2.0 - 0.03, row_y, color=C_ARROW, lw=1.15, ms=9.0, zorder=4)

        # Stage 2 box
        add_box(
            ax,
            s2_cx - b2_w / 2.0,
            row_y - b2_h / 2.0,
            b2_w,
            b2_h,
            fc="#FFFFFF",
            ec=C_CRIMSON_EDGE if is_fail else C_BORDER,
            lw=1.0,
            radius=0.08,
            zorder=3,
        )
        ax.text(s2_cx, row_y + 0.105, lane["s2"], fontsize=9.6, fontweight="bold", color=C_NAVY if not is_fail else C_TEXT, ha="center", va="center", zorder=4)
        ax.text(
            s2_cx,
            row_y - 0.13,
            lane["s2_sub"],
            fontsize=8.0 if is_fail else 8.2,
            fontweight="bold" if is_fail else "normal",
            color=C_CRIMSON if is_fail else C_SUBTEXT,
            ha="center",
            va="center",
            zorder=4,
        )

        # Stage 2 -> Verdict arrow (clear visible shaft + head)
        add_arrow(ax, s2_cx + b2_w / 2.0 + 0.03, row_y, vd_cx - v_w / 2.0 - 0.03, row_y, color=col, lw=1.2, ms=9.0, zorder=4)

        # Verdict badge with crisp vector check / cross and generous padding
        add_box(ax, vd_cx - v_w / 2.0, row_y - v_h / 2.0, v_w, v_h, fc=bg, ec=col, lw=1.35, radius=0.10, zorder=3)
        if is_fail:
            ax.text(
                vd_cx - 0.14,
                row_y,
                lane["verdict"],
                fontsize=8.2,
                fontweight="bold",
                color=col,
                ha="center",
                va="center",
                zorder=4,
            )
            draw_cross_icon(ax, vd_cx + 0.68, row_y, color=col, scale=0.054, zorder=5)
        else:
            ax.text(
                vd_cx - 0.11,
                row_y,
                lane["verdict"],
                fontsize=9.9,
                fontweight="bold",
                color=col,
                ha="center",
                va="center",
                zorder=4,
            )
            draw_check_icon(ax, vd_cx + 0.31, row_y, color=col, scale=0.070, zorder=5)

    out_dir.mkdir(parents=True, exist_ok=True)
    svg_path = out_dir / "statelong_overview.svg"
    png_path = out_dir / "statelong_overview.png"
    fig.savefig(svg_path, format="svg", bbox_inches="tight", pad_inches=0.05, facecolor=C_BG)
    fig.savefig(png_path, format="png", dpi=300, bbox_inches="tight", pad_inches=0.05, facecolor=C_BG)
    plt.close(fig)
    print(f"Wrote {svg_path} ({svg_path.stat().st_size:,} bytes)")
    print(f"Wrote {png_path} ({png_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_diagram(Path(__file__).resolve().parent)
