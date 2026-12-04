"""Reusable Style-Bible 2D vector primitives & kinetic caption helpers (1080x1920) using pycairo + PangoCairo."""
from __future__ import annotations

import math
from typing import Tuple
import cairo
import gi

gi.require_version("Pango", "1.0")
gi.require_version("PangoCairo", "1.0")
from gi.repository import Pango, PangoCairo

W, H = 1080, 1920


def hex_rgb(hex_color: str) -> Tuple[float, float, float]:
    """Convert hex color (#rrggbb) into normalized (r, g, b) floats."""
    h = hex_color.lstrip("#")
    return tuple(int(h[i : i + 2], 16) / 255.0 for i in (0, 2, 4))


def ease_out_back(x: float) -> float:
    """Spring overshoot easing for snappy cartoon pop-ins."""
    x = max(0.0, min(1.0, x))
    c1 = 1.70158
    c3 = c1 + 1.0
    return 1.0 + c3 * ((x - 1.0) ** 3) + c1 * ((x - 1.0) ** 2)


# Exact Style Bible Hex Palette
PALETTE = {
    "stage_center": hex_rgb("#d2eef3"),
    "stage_edge": hex_rgb("#a8c6cc"),
    "shadow": hex_rgb("#7a8c90"),
    "horizon": hex_rgb("#5a7882"),
    "cream_in": hex_rgb("#f5ebd6"),
    "cream_out": hex_rgb("#e6d7b9"),
    "sakuga_top": hex_rgb("#040b25"),
    "sakuga_bot": hex_rgb("#283a6a"),
    "sakuga_aura": hex_rgb("#5b8ec9"),
    "sakuga_rim": hex_rgb("#d49538"),
    "clash_top": hex_rgb("#3a527a"),
    "clash_bot": hex_rgb("#e8d08e"),
    "gold": hex_rgb("#ffd447"),
    "cyan": hex_rgb("#3fe6ff"),
    "black": (0.02, 0.02, 0.02),
    "white": (1.0, 1.0, 1.0),
}


def set_ink(ctx: cairo.Context, line_width: float = 5.0) -> None:
    """Apply crisp variable-weight pure black ink stroke settings."""
    ctx.set_source_rgb(*PALETTE["black"])
    ctx.set_line_width(line_width)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)


def draw_pastel_stage(ctx: cairo.Context, horizon_y: float | None = None) -> None:
    """Draw the clean pastel ice-cyan comedy stage (#d2eef3 -> #a8c6cc)."""
    pat = cairo.RadialGradient(W * 0.5, H * 0.48, 80, W * 0.5, H * 0.5, H * 0.72)
    pat.add_color_stop_rgb(0.0, *PALETTE["stage_center"])
    pat.add_color_stop_rgb(1.0, *PALETTE["stage_edge"])
    ctx.set_source(pat)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    if horizon_y is not None:
        ctx.set_source_rgb(*PALETTE["horizon"])
        ctx.set_line_width(4.5)
        ctx.move_to(0, horizon_y)
        ctx.line_to(W, horizon_y)
        ctx.stroke()


def draw_cream_reveal_card(ctx: cairo.Context, phase: float = 0.0) -> None:
    """Draw warm cream radial reveal card (#f5ebd6 -> #e6d7b9) with speed rays."""
    pat = cairo.RadialGradient(W * 0.5, H * 0.52, 60, W * 0.5, H * 0.52, H * 0.7)
    pat.add_color_stop_rgb(0.0, *PALETTE["cream_in"])
    pat.add_color_stop_rgb(1.0, *PALETTE["cream_out"])
    ctx.set_source(pat)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    cx, cy = W * 0.5, H * 0.55
    for i in range(26):
        ang = (2 * math.pi * i / 26) + phase * 0.3
        r0 = 240 + (i % 3) * 40
        ctx.set_source_rgba(0.15, 0.12, 0.08, 0.18 if i % 2 == 0 else 0.10)
        ctx.set_line_width(3.2 if i % 2 == 0 else 1.8)
        ctx.move_to(cx + math.cos(ang) * r0, cy + math.sin(ang) * r0)
        ctx.line_to(cx + math.cos(ang) * 1300, cy + math.sin(ang) * 1300)
        ctx.stroke()


def draw_sakuga_backdrop(ctx: cairo.Context, t: float = 0.0) -> None:
    """Draw deep midnight-navy sakuga power-up backdrop (#040b25 -> #283a6a)."""
    pat = cairo.LinearGradient(0, 0, 0, H)
    pat.add_color_stop_rgb(0.0, *PALETTE["sakuga_top"])
    pat.add_color_stop_rgb(0.62, *PALETTE["sakuga_bot"])
    pat.add_color_stop_rgb(1.0, *PALETTE["sakuga_top"])
    ctx.set_source(pat)
    ctx.rectangle(0, 0, W, H)
    ctx.fill()
    for i in range(14):
        px = 60 + i * 75 + math.sin(t * 6 + i) * 14
        pw = 26 + (i % 3) * 24
        g = cairo.LinearGradient(px, 0, px + pw, 0)
        g.add_color_stop_rgba(0, *PALETTE["sakuga_aura"], 0.0)
        g.add_color_stop_rgba(0.5, *PALETTE["sakuga_aura"], 0.36 if i % 2 == 0 else 0.18)
        g.add_color_stop_rgba(1, *PALETTE["sakuga_aura"], 0.0)
        ctx.set_source(g)
        ctx.rectangle(px, 0, pw, H)
        ctx.fill()


def draw_bw_impact_cut(ctx: cairo.Context, frame_idx: int = 0, starburst: bool = False) -> None:
    """Draw 1-2 frame pure #000000/#ffffff graphic slash or starburst impact cut."""
    if not starburst:
        ctx.set_source_rgb(0, 0, 0)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()
        ctx.set_source_rgb(1, 1, 1)
        if frame_idx % 2 == 0:
            ctx.move_to(-40, H * 0.22); ctx.line_to(W + 40, H * 0.72)
            ctx.line_to(W + 40, H * 0.77); ctx.line_to(-40, H * 0.26)
        else:
            ctx.move_to(W + 40, H * 0.18); ctx.line_to(-40, H * 0.78)
            ctx.line_to(-40, H * 0.82); ctx.line_to(W + 40, H * 0.22)
        ctx.close_path()
        ctx.fill()
    else:
        bg = (0, 0, 0) if frame_idx % 2 == 0 else (1, 1, 1)
        fg = (1, 1, 1) if frame_idx % 2 == 0 else (0, 0, 0)
        ctx.set_source_rgb(*bg)
        ctx.rectangle(0, 0, W, H)
        ctx.fill()
        cx, cy = W * 0.5, H * 0.52
        ctx.set_source_rgb(*fg)
        for i in range(56):
            ang = math.pi * i / 28
            r = 1200 if i % 2 == 0 else 190
            px, py = cx + math.cos(ang) * r, cy + math.sin(ang) * r
            ctx.move_to(px, py) if i == 0 else ctx.line_to(px, py)
        ctx.close_path()
        ctx.fill()


def draw_safe_kinetic_caption(
    ctx: cairo.Context,
    line1: str,
    line2: str = "",
    highlight_word: str = "",
    scale_pop: float = 1.0,
    y_top: float = 140.0,
    max_width: int = 880,
) -> None:
    """Draw auto-wrapped bold outlined captions in upper-safe zone (<= 880px wide)."""
    ctx.save()
    ctx.translate(W / 2, y_top)
    ctx.scale(scale_pop, scale_pop)
    layout = PangoCairo.create_layout(ctx)
    cur_y = 0
    for ln in [x for x in (line1, line2) if x]:
        fs = 54
        while fs > 34:
            layout.set_font_description(Pango.FontDescription(f"Ubuntu Bold {fs}"))
            layout.set_text(ln, -1)
            lw, lh = layout.get_pixel_size()
            if lw <= max_width:
                break
            fs -= 3
        x0 = -lw / 2
        ctx.move_to(x0, cur_y)
        PangoCairo.layout_path(ctx, layout)
        set_ink(ctx, 14.0)
        ctx.stroke_preserve()
        ctx.set_source_rgb(*PALETTE["white"])
        ctx.fill()
        if highlight_word and highlight_word in ln:
            esc_ln = ln.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            esc_hw = highlight_word.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            parts = esc_ln.split(esc_hw, 1)
            markup = (
                f'<span alpha="1%">{parts[0]}</span>'
                f'<span foreground="#ffd447">{esc_hw}</span>'
                f'<span alpha="1%">{parts[1]}</span>'
            )
            hl = PangoCairo.create_layout(ctx)
            hl.set_font_description(Pango.FontDescription(f"Ubuntu Bold {fs}"))
            hl.set_markup(markup, -1)
            ctx.move_to(x0, cur_y)
            PangoCairo.show_layout(ctx, hl)
        cur_y += lh + 10
    ctx.restore()
