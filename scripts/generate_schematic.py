#!/usr/bin/env python3
"""
Generate a high-resolution engineering schematic (PNG + SVG) for the
8-Transistor Class-AB OTL Mono Audio Amplifier.
Every component designator, value, and net matches sim/otl_class_ab_amp.cir and docs/bom.md.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

# Logical canvas dimensions (rendered at 2x supersampling -> downsampled to crisp 3200x2200 PNG)
W, H = 2400, 1650
SCALE = 2
OUT_W, OUT_H = 3200, 2200

FONT_PATHS = [
    "/System/Library/AssetsV2/com_apple_MobileAsset_Font7/3419f2a427639ad8c8e139149a287865a90fa17e.asset/AssetData/PingFang.ttc",
    "/System/Library/AssetsV2/com_apple_MobileAsset_Font7/eb257c12d1a51c8c661b89f30eec56cacf9b8987.asset/AssetData/STHEITI.ttf",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
]
FONT_FILE = next((p for p in FONT_PATHS if os.path.exists(p)), None)
assert FONT_FILE is not None, "No Chinese TrueType font found!"

# Engineering Color Palette (KiCad / IEEE drafting style)
COL_BG       = "#FDFDFB"
COL_GRID     = "#EBEBE3"
COL_BORDER   = "#1E293B"
COL_WIRE     = "#0F5132"
COL_VCC      = "#B91C1C"
COL_GND      = "#1F2937"
COL_SYM      = "#8B1E24"
COL_REF      = "#0B4F8C"
COL_VAL      = "#111827"
COL_NOTE     = "#475569"
COL_TP_BG    = "#FEF3C7"
COL_TP_BD    = "#D97706"
COL_TP_TX    = "#92400E"
COL_WARN_BG  = "#FEF2F2"
COL_WARN_BD  = "#DC2626"
COL_WARN_TX  = "#991B1B"


class SchematicCanvas:
    def __init__(self, w, h, scale=2):
        self.w = w
        self.h = h
        self.s = scale
        self.img = Image.new("RGB", (w * scale, h * scale), COL_BG)
        self.draw = ImageDraw.Draw(self.img)
        self.fonts = {}
        self.svg = [
            '<?xml version="1.0" encoding="UTF-8"?>',
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'style="background:{COL_BG};font-family:\'PingFang SC\',\'Hiragino Sans GB\',\'Microsoft YaHei\',sans-serif;">',
        ]

    def _font(self, size, bold=False):
        key = (size, bold)
        if key not in self.fonts:
            # In macOS PingFang.ttc: index 3 = PingFang SC Regular, index 11 = PingFang SC Semibold
            idx = 11 if (bold and FONT_FILE.endswith(".ttc")) else (3 if FONT_FILE.endswith(".ttc") else 0)
            try:
                self.fonts[key] = ImageFont.truetype(FONT_FILE, int(size * self.s), index=idx)
            except Exception:
                self.fonts[key] = ImageFont.truetype(FONT_FILE, int(size * self.s))
        return self.fonts[key]

    def _esc(self, s):
        return (s.replace("&", "&amp;").replace("<", "&lt;")
                 .replace(">", "&gt;").replace('"', "&quot;"))

    def rect(self, x1, y1, x2, y2, fill=None, outline=None, width=2, dash=False, radius=0):
        s = self.s
        if radius > 0:
            self.draw.rounded_rectangle(
                [x1*s, y1*s, x2*s, y2*s], radius=radius*s,
                fill=fill, outline=outline if not dash else None, width=max(1, int(width*s))
            )
            if dash and outline:
                self._dashed_rect(x1, y1, x2, y2, outline, width)
        else:
            self.draw.rectangle(
                [x1*s, y1*s, x2*s, y2*s],
                fill=fill, outline=outline if not dash else None, width=max(1, int(width*s))
            )
            if dash and outline:
                self._dashed_rect(x1, y1, x2, y2, outline, width)
        f_attr = fill if fill else "none"
        o_attr = outline if outline else "none"
        d_attr = ' stroke-dasharray="8,6"' if dash else ""
        r_attr = f' rx="{radius}" ry="{radius}"' if radius > 0 else ""
        self.svg.append(
            f'<rect x="{x1}" y="{y1}" width="{x2-x1}" height="{y2-y1}"{r_attr} '
            f'fill="{f_attr}" stroke="{o_attr}" stroke-width="{width}"{d_attr}/>'
        )

    def _dashed_rect(self, x1, y1, x2, y2, color, width):
        for (a, b, c, d) in [(x1, y1, x2, y1), (x2, y1, x2, y2), (x2, y2, x1, y2), (x1, y2, x1, y1)]:
            self._dashed_line_pil(a, b, c, d, color, width)

    def _dashed_line_pil(self, x1, y1, x2, y2, color, width, dash=10, gap=7):
        dist = math.hypot(x2 - x1, y2 - y1)
        if dist == 0:
            return
        dx, dy = (x2 - x1) / dist, (y2 - y1) / dist
        pos = 0
        s = self.s
        while pos < dist:
            end = min(pos + dash, dist)
            self.draw.line(
                [(x1 + dx*pos)*s, (y1 + dy*pos)*s, (x1 + dx*end)*s, (y1 + dy*end)*s],
                fill=color, width=max(1, int(width*s))
            )
            pos += dash + gap

    def line(self, x1, y1, x2, y2, color=COL_WIRE, width=2.8, dash=False):
        s = self.s
        if dash:
            self._dashed_line_pil(x1, y1, x2, y2, color, width)
            self.svg.append(
                f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
                f'stroke-width="{width}" stroke-dasharray="8,6" stroke-linecap="round"/>'
            )
        else:
            self.draw.line([x1*s, y1*s, x2*s, y2*s], fill=color, width=max(1, int(round(width*s))))
            self.svg.append(
                f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" '
                f'stroke-width="{width}" stroke-linecap="round"/>'
            )

    def poly(self, pts, fill=None, outline=COL_SYM, width=2.5, closed=True):
        s = self.s
        spts = [(x*s, y*s) for x, y in pts]
        if closed:
            if fill:
                self.draw.polygon(spts, fill=fill, outline=outline)
            if outline:
                for i in range(len(spts)):
                    p1, p2 = spts[i], spts[(i+1) % len(spts)]
                    self.draw.line([p1, p2], fill=outline, width=max(1, int(round(width*s))))
            pts_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            self.svg.append(
                f'<polygon points="{pts_str}" fill="{fill or "none"}" '
                f'stroke="{outline or "none"}" stroke-width="{width}" stroke-linejoin="round"/>'
            )
        else:
            for i in range(len(spts) - 1):
                self.draw.line([spts[i], spts[i+1]], fill=outline, width=max(1, int(round(width*s))))
            pts_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
            self.svg.append(
                f'<polyline points="{pts_str}" fill="none" '
                f'stroke="{outline}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>'
            )

    def circle(self, cx, cy, r, fill=None, outline=COL_SYM, width=2.5):
        s = self.s
        self.draw.ellipse(
            [(cx-r)*s, (cy-r)*s, (cx+r)*s, (cy+r)*s],
            fill=fill, outline=outline, width=max(1, int(round(width*s)))
        )
        self.svg.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill or "none"}" '
            f'stroke="{outline or "none"}" stroke-width="{width}"/>'
        )

    def arc(self, cx, cy, r, start_deg, end_deg, color=COL_SYM, width=2.6):
        s = self.s
        self.draw.arc(
            [(cx-r)*s, (cy-r)*s, (cx+r)*s, (cy+r)*s],
            start=start_deg, end=end_deg, fill=color, width=max(1, int(round(width*s)))
        )
        a1, a2 = math.radians(start_deg), math.radians(end_deg)
        x1, y1 = cx + r*math.cos(a1), cy + r*math.sin(a1)
        x2, y2 = cx + r*math.cos(a2), cy + r*math.sin(a2)
        large = 1 if (end_deg - start_deg) % 360 > 180 else 0
        self.svg.append(
            f'<path d="M {x1:.1f} {y1:.1f} A {r} {r} 0 {large} 1 {x2:.1f} {y2:.1f}" '
            f'fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'
        )

    def dot(self, x, y, color=COL_WIRE, r=4.8):
        self.circle(x, y, r, fill=color, outline=color, width=1)

    def text(self, x, y, txt, size=15, color=COL_VAL, bold=False, anchor="lt"):
        s = self.s
        font = self._font(size, bold=bold)
        bbox = self.draw.textbbox((0, 0), txt, font=font)
        tw = (bbox[2] - bbox[0]) / s
        th = (bbox[3] - bbox[1]) / s
        ox = bbox[0] / s
        oy = bbox[1] / s
        ha, va = anchor[0], anchor[1]
        px = x if ha == "l" else (x - tw/2 if ha == "c" else x - tw)
        py = y if va == "t" else (y - th/2 if va == "m" else y - th)
        self.draw.text(((px - ox)*s, (py - oy)*s), txt, fill=color, font=font)

        svg_anchor = {"l": "start", "c": "middle", "r": "end"}[ha]
        svg_y = py + th * 0.86
        fw = "700" if bold else "400"
        self.svg.append(
            f'<text x="{x:.1f}" y="{svg_y:.1f}" font-size="{size}" font-weight="{fw}" '
            f'fill="{color}" text-anchor="{svg_anchor}">{self._esc(txt)}</text>'
        )

    def wire_path(self, pts, color=COL_WIRE, width=2.8):
        for i in range(len(pts) - 1):
            self.line(pts[i][0], pts[i][1], pts[i+1][0], pts[i+1][1], color=color, width=width)

    # ---------------- Electronic Symbols ----------------
    def gnd(self, x, y, color=COL_GND):
        self.line(x, y, x, y+15, color=color, width=2.8)
        self.line(x-16, y+15, x+16, y+15, color=color, width=3.0)
        self.line(x-10, y+22, x+10, y+22, color=color, width=2.6)
        self.line(x-4, y+29, x+4, y+29, color=color, width=2.2)

    def resistor_h(self, x1, x2, y, ref, val, label_pos="top", bw=52, bh=18, color=COL_SYM):
        cx = (x1 + x2) / 2
        self.line(x1, y, cx - bw/2, y, color=COL_WIRE, width=2.6)
        self.line(cx + bw/2, y, x2, y, color=COL_WIRE, width=2.6)
        self.rect(cx - bw/2, y - bh/2, cx + bw/2, y + bh/2, fill="#FFF8F6", outline=color, width=2.6)
        if label_pos == "top":
            self.text(cx, y - bh/2 - 20, ref, size=14, color=COL_REF, bold=True, anchor="cb")
            self.text(cx, y - bh/2 - 3, val, size=13, color=COL_VAL, bold=True, anchor="cb")
        elif label_pos == "bottom":
            self.text(cx, y + bh/2 + 4, ref, size=14, color=COL_REF, bold=True, anchor="ct")
            self.text(cx, y + bh/2 + 21, val, size=13, color=COL_VAL, bold=True, anchor="ct")

    def resistor_v(self, x, y1, y2, ref, val, label_side="right", bw=18, bh=50, color=COL_SYM, dx=16):
        cy = (y1 + y2) / 2
        self.line(x, y1, x, cy - bh/2, color=COL_WIRE, width=2.6)
        self.line(x, cy + bh/2, x, y2, color=COL_WIRE, width=2.6)
        self.rect(x - bw/2, cy - bh/2, x + bw/2, cy + bh/2, fill="#FFF8F6", outline=color, width=2.6)
        if label_side == "right":
            self.text(x + dx, cy - 9, ref, size=14, color=COL_REF, bold=True, anchor="lm")
            self.text(x + dx, cy + 9, val, size=13, color=COL_VAL, bold=True, anchor="lm")
        elif label_side == "left":
            self.text(x - dx, cy - 9, ref, size=14, color=COL_REF, bold=True, anchor="rm")
            self.text(x - dx, cy + 9, val, size=13, color=COL_VAL, bold=True, anchor="rm")

    def trimmer_v(self, x, y1, y2, ref, val, note=None, label_side="right"):
        cy = (y1 + y2) / 2
        bw, bh = 18, 48
        self.line(x, y1, x, cy - bh/2, color=COL_WIRE, width=2.6)
        self.line(x, cy + bh/2, x, y2, color=COL_WIRE, width=2.6)
        self.rect(x - bw/2, cy - bh/2, x + bw/2, cy + bh/2, fill="#FEF08A", outline=COL_SYM, width=2.6)
        # Diagonal preset wiper bar + lead tied to top terminal (fail-safe rheostat)
        self.line(x - 16, cy + 15, x + 16, cy - 15, color=COL_SYM, width=2.4)
        self.line(x + 11, cy - 20, x + 21, cy - 10, color=COL_SYM, width=2.4)
        self.wire_path([(x - 16, cy + 15), (x - 22, cy + 15), (x - 22, y1 + 6), (x, y1 + 6)],
                       color=COL_WIRE, width=2.2)
        self.dot(x, y1 + 6, r=3.5)
        if label_side == "right":
            self.text(x + 22, cy - 12, ref, size=14, color=COL_REF, bold=True, anchor="lm")
            self.text(x + 22, cy + 6, val, size=13, color=COL_VAL, bold=True, anchor="lm")
            if note:
                self.text(x + 22, cy + 23, note, size=12, color=COL_WARN_TX, bold=True, anchor="lm")

    def pot_v(self, x, y1, y2, wiper_x, ref, val):
        cy = (y1 + y2) / 2
        bw, bh = 20, 62
        self.line(x, y1, x, cy - bh/2, color=COL_WIRE, width=2.6)
        self.line(x, cy + bh/2, x, y2, color=COL_WIRE, width=2.6)
        self.rect(x - bw/2, cy - bh/2, x + bw/2, cy + bh/2, fill="#FFF8F6", outline=COL_SYM, width=2.6)
        self.line(x + bw/2 + 2, cy, wiper_x, cy, color=COL_WIRE, width=2.6)
        self.poly([(x + bw/2 + 2, cy), (x + bw/2 + 13, cy - 6), (x + bw/2 + 13, cy + 6)],
                  fill=COL_SYM, outline=COL_SYM, width=1.5)
        self.text(x - 16, cy - 15, ref, size=15, color=COL_REF, bold=True, anchor="rm")
        self.text(x - 16, cy + 4, val, size=14, color=COL_VAL, bold=True, anchor="rm")
        self.text(x - 16, cy + 22, "对数音量", size=12, color=COL_NOTE, anchor="rm")

    def cap_v(self, x, y1, y2, ref, val, polarized=False, plus_top=True, label_side="right", dx=22):
        cy = (y1 + y2) / 2
        gap = 10
        pw = 17
        self.line(x, y1, x, cy - gap/2, color=COL_WIRE, width=2.6)
        self.line(x, cy + gap/2, x, y2, color=COL_WIRE, width=2.6)
        if polarized:
            if plus_top:
                self.rect(x - pw, cy - gap/2 - 5, x + pw, cy - gap/2, fill="#FFF8F6", outline=COL_SYM, width=2.2)
                self.rect(x - pw, cy + gap/2, x + pw, cy + gap/2 + 5, fill=COL_SYM, outline=COL_SYM, width=2.0)
                self.text(x - pw - 5, cy - gap/2 - 11, "+", size=16, color=COL_VCC, bold=True, anchor="rm")
            else:
                self.rect(x - pw, cy - gap/2 - 5, x + pw, cy - gap/2, fill=COL_SYM, outline=COL_SYM, width=2.0)
                self.rect(x - pw, cy + gap/2, x + pw, cy + gap/2 + 5, fill="#FFF8F6", outline=COL_SYM, width=2.2)
                self.text(x - pw - 5, cy + gap/2 + 11, "+", size=16, color=COL_VCC, bold=True, anchor="rm")
        else:
            self.line(x - pw, cy - gap/2, x + pw, cy - gap/2, color=COL_SYM, width=3.2)
            self.line(x - pw, cy + gap/2, x + pw, cy + gap/2, color=COL_SYM, width=3.2)
        if label_side == "right":
            self.text(x + dx, cy - 9, ref, size=14, color=COL_REF, bold=True, anchor="lm")
            self.text(x + dx, cy + 9, val, size=13, color=COL_VAL, bold=True, anchor="lm")
        elif label_side == "left":
            self.text(x - dx, cy - 9, ref, size=14, color=COL_REF, bold=True, anchor="rm")
            self.text(x - dx, cy + 9, val, size=13, color=COL_VAL, bold=True, anchor="rm")

    def cap_h(self, x1, x2, y, ref, val, polarized=False, plus_left=True, label_pos="top"):
        cx = (x1 + x2) / 2
        gap = 10
        ph = 17
        self.line(x1, y, cx - gap/2, y, color=COL_WIRE, width=2.6)
        self.line(cx + gap/2, y, x2, y, color=COL_WIRE, width=2.6)
        if polarized:
            if plus_left:
                self.rect(cx - gap/2 - 5, y - ph, cx - gap/2, y + ph, fill="#FFF8F6", outline=COL_SYM, width=2.2)
                self.rect(cx + gap/2, y - ph, cx + gap/2 + 5, y + ph, fill=COL_SYM, outline=COL_SYM, width=2.0)
                self.text(cx - gap/2 - 12, y - ph - 3, "+", size=16, color=COL_VCC, bold=True, anchor="cb")
            else:
                self.rect(cx - gap/2 - 5, y - ph, cx - gap/2, y + ph, fill=COL_SYM, outline=COL_SYM, width=2.0)
                self.rect(cx + gap/2, y - ph, cx + gap/2 + 5, y + ph, fill="#FFF8F6", outline=COL_SYM, width=2.2)
                self.text(cx + gap/2 + 12, y - ph - 3, "+", size=16, color=COL_VCC, bold=True, anchor="cb")
        else:
            self.line(cx - gap/2, y - ph, cx - gap/2, y + ph, color=COL_SYM, width=3.2)
            self.line(cx + gap/2, y - ph, cx + gap/2, y + ph, color=COL_SYM, width=3.2)
        if label_pos == "top":
            self.text(cx, y - ph - 22, ref, size=14, color=COL_REF, bold=True, anchor="cb")
            self.text(cx, y - ph - 4, val, size=13, color=COL_VAL, bold=True, anchor="cb")
        else:
            self.text(cx, y + ph + 5, ref, size=14, color=COL_REF, bold=True, anchor="ct")
            self.text(cx, y + ph + 22, val, size=13, color=COL_VAL, bold=True, anchor="ct")

    def schottky_h(self, x1, x2, y, ref, val):
        cx = (x1 + x2) / 2
        self.line(x1, y, cx - 14, y, color=COL_VCC, width=3.0)
        self.line(cx + 14, y, x2, y, color=COL_VCC, width=3.0)
        self.poly([(cx - 14, y - 14), (cx - 14, y + 14), (cx + 14, y)], fill="#FFF8F6", outline=COL_SYM, width=2.6)
        self.poly([(cx + 9, y - 15), (cx + 14, y - 15), (cx + 14, y + 15), (cx + 19, y + 15)],
                  outline=COL_SYM, width=2.8, closed=False)
        self.text(cx, y - 36, ref, size=14, color=COL_REF, bold=True, anchor="cb")
        self.text(cx, y - 19, val, size=13, color=COL_VAL, bold=True, anchor="cb")

    def bjt(self, cx, cy, bjt_type="NPN", mirror=False, flip_v=False,
            ref="Q1", val="2N5551", label_side="right", power=False):
        r = 29 if power else 25
        sx = -1 if mirror else 1
        sy = -1 if flip_v else 1

        fill_col = "#FEE2E2" if power else "#FFFCF5"
        self.circle(cx, cy, r, fill=fill_col, outline=COL_SYM, width=3.0 if power else 2.6)

        bx_bar = cx - 9 * sx
        self.line(bx_bar, cy - 15, bx_bar, cy + 15, color=COL_SYM, width=3.8)
        bx_pin = cx - (r + 13) * sx
        self.line(bx_pin, cy, bx_bar, cy, color=COL_WIRE, width=2.6)

        lead_x = cx + 16 * sx
        top_y = cy - (r + 13)
        bot_y = cy + (r + 13)
        c_y_end = top_y if sy == 1 else bot_y
        e_y_end = bot_y if sy == 1 else top_y
        c_y_int = cy - 19 * sy
        e_y_int = cy + 19 * sy

        self.line(bx_bar, cy - 7*sy, lead_x, c_y_int, color=COL_SYM, width=2.6)
        self.line(lead_x, c_y_int, lead_x, c_y_end, color=COL_WIRE, width=2.6)
        self.line(bx_bar, cy + 7*sy, lead_x, e_y_int, color=COL_SYM, width=2.6)
        self.line(lead_x, e_y_int, lead_x, e_y_end, color=COL_WIRE, width=2.6)

        ax1, ay1 = bx_bar, cy + 7*sy
        ax2, ay2 = lead_x, e_y_int
        if bjt_type == "NPN":
            tip_x = ax1 + 0.84 * (ax2 - ax1)
            tip_y = ay1 + 0.84 * (ay2 - ay1)
            dx, dy = ax2 - ax1, ay2 - ay1
        else:
            tip_x = ax1 + 0.24 * (ax2 - ax1)
            tip_y = ay1 + 0.24 * (ay2 - ay1)
            dx, dy = ax1 - ax2, ay1 - ay2
        ln = math.hypot(dx, dy)
        ux, uy = dx / ln, dy / ln
        px, py = -uy, ux
        al, aw = 11, 5.2
        self.poly([
            (tip_x, tip_y),
            (tip_x - al*ux + aw*px, tip_y - al*uy + aw*py),
            (tip_x - al*ux - aw*px, tip_y - al*uy - aw*py),
        ], fill=COL_SYM, outline=COL_SYM, width=1.2)

        # Pin letters B, C, E
        self.text(bx_pin + 6*sx, cy - 10, "B", size=11, color=COL_NOTE, bold=True, anchor="cb")
        self.text(lead_x + 10*sx, c_y_end + (8 if c_y_end < cy else -8), "C", size=11, color=COL_NOTE, bold=True, anchor="cm")
        self.text(lead_x + 10*sx, e_y_end + (8 if e_y_end < cy else -8), "E", size=11, color=COL_NOTE, bold=True, anchor="cm")

        if label_side == "right":
            self.text(cx + r + 10, cy - 9, ref, size=15, color=COL_REF, bold=True, anchor="lm")
            self.text(cx + r + 10, cy + 9, val, size=14, color=COL_VAL, bold=True, anchor="lm")
        elif label_side == "left":
            self.text(cx - r - 10, cy - 9, ref, size=15, color=COL_REF, bold=True, anchor="rm")
            self.text(cx - r - 10, cy + 9, val, size=14, color=COL_VAL, bold=True, anchor="rm")
        elif label_side == "top_left":
            self.text(cx - r - 8, cy - 22, ref, size=15, color=COL_REF, bold=True, anchor="rm")
            self.text(cx - r - 8, cy - 4, val, size=14, color=COL_VAL, bold=True, anchor="rm")
        elif label_side == "bottom_left":
            self.text(cx - r - 8, cy + 4, ref, size=15, color=COL_REF, bold=True, anchor="rm")
            self.text(cx - r - 8, cy + 22, val, size=14, color=COL_VAL, bold=True, anchor="rm")
        elif label_side == "top_right":
            self.text(cx + r + 8, cy - 22, ref, size=15, color=COL_REF, bold=True, anchor="lm")
            self.text(cx + r + 8, cy - 4, val, size=14, color=COL_VAL, bold=True, anchor="lm")
        elif label_side == "bottom_right":
            self.text(cx + r + 8, cy + 4, ref, size=15, color=COL_REF, bold=True, anchor="lm")
            self.text(cx + r + 8, cy + 22, val, size=14, color=COL_VAL, bold=True, anchor="lm")

        return {"B": (bx_pin, cy), "C": (lead_x, c_y_end), "E": (lead_x, e_y_end)}

    def speaker(self, x, cy):
        self.rect(x + 12, cy - 24, x + 36, cy + 24, fill="#FFF8F6", outline=COL_SYM, width=2.8)
        self.poly([(x + 36, cy - 24), (x + 70, cy - 50), (x + 70, cy + 50), (x + 36, cy + 24)],
                  fill="#FEF2F2", outline=COL_SYM, width=2.8)
        self.arc(x + 64, cy, 20, -42, 42, color=COL_REF, width=2.4)
        self.arc(x + 64, cy, 32, -42, 42, color=COL_REF, width=2.4)
        self.line(x, cy - 18, x + 12, cy - 18, color=COL_WIRE, width=2.8)
        self.line(x, cy + 18, x + 12, cy + 18, color=COL_WIRE, width=2.8)
        self.text(x + 3, cy - 28, "+", size=15, color=COL_VCC, bold=True, anchor="cb")
        self.text(x + 3, cy + 30, "-", size=16, color=COL_GND, bold=True, anchor="ct")
        return {"pos": (x, cy - 18), "neg": (x, cy + 18)}

    def test_point(self, x, y, label, anchor="cm"):
        font = self._font(12.5, bold=True)
        bbox = self.draw.textbbox((0, 0), label, font=font)
        tw = (bbox[2] - bbox[0]) / self.s + 14
        th = 23
        ha, va = anchor[0], anchor[1]
        x1 = x if ha == "l" else (x - tw/2 if ha == "c" else x - tw)
        y1 = y if va == "t" else (y - th/2 if va == "m" else y - th)
        self.rect(x1, y1, x1 + tw, y1 + th, fill=COL_TP_BG, outline=COL_TP_BD, width=1.8, radius=10)
        self.text(x1 + tw/2, y1 + th/2, label, size=12.5, color=COL_TP_TX, bold=True, anchor="cm")

    def stage_box(self, x1, y1, x2, y2, title, bg="#F8FAFC", border="#CBD5E1", title_col="#334155"):
        self.rect(x1, y1, x2, y2, fill=bg, outline=border, width=1.8, dash=True, radius=10)
        self.text(x1 + 12, y1 + 8, title, size=14, color=title_col, bold=True, anchor="lt")

    def save(self, png_path, svg_path):
        self.svg.append("</svg>")
        os.makedirs(os.path.dirname(png_path), exist_ok=True)
        with open(svg_path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.svg))
        out_img = self.img.resize((OUT_W, OUT_H), Image.Resampling.LANCZOS)
        out_img.save(png_path, dpi=(300, 300))


def draw_pinout_legend(c, x1, y1, x2, y2):
    """Draw physical front-view package pinout reference for TO-92, TO-126, TO-220."""
    c.rect(x1, y1, x2, y2, fill="#FFFFFF", outline="#94A3B8", width=2.0, radius=8)
    c.rect(x1, y1, x2, y1 + 34, fill="#F1F5F9", outline="#94A3B8", width=1.6, radius=6)
    c.text(x1 + 14, y1 + 17, "三极管实物引脚排列速查（面对丝印/有字正面，引脚朝下）",
           size=14, color="#0F172A", bold=True, anchor="lm")

    # 1) TO-92: 2N5401 / 2N5551
    px = x1 + 125
    py = y1 + 110
    c.rect(px - 32, py - 24, px + 32, py + 24, fill="#334155", outline="#0F172A", width=2, radius=6)
    c.text(px, py - 5, "2N5401", size=11, color="#FFFFFF", bold=True, anchor="cm")
    c.text(px, py + 10, "2N5551", size=11, color="#E2E8F0", bold=True, anchor="cm")
    for dx, lbl in [(-18, "E"), (0, "B"), (18, "C")]:
        c.line(px + dx, py + 24, px + dx, py + 62, color="#475569", width=3.5)
        c.text(px + dx, py + 76, lbl, size=14, color=COL_REF, bold=True, anchor="cm")
    c.text(px, y1 + 56, "TO-92 (Q1, Q2, Q3)", size=13, color=COL_VAL, bold=True, anchor="cm")
    c.text(px, py + 102, "从左到右: E - B - C", size=13, color=COL_SYM, bold=True, anchor="cm")
    c.text(px, py + 122, "Q1/Q2=PNP, Q3=NPN", size=12, color=COL_NOTE, anchor="cm")

    c.line(x1 + 255, y1 + 48, x1 + 255, y2 - 16, color="#E2E8F0", width=1.6)

    # 2) TO-126: BD139 / BD140
    px = x1 + 390
    c.rect(px - 36, py - 32, px + 36, py + 26, fill="#1E293B", outline="#0F172A", width=2, radius=4)
    c.circle(px, py - 15, 7, fill="#CBD5E1", outline="#0F172A", width=1.6)
    c.text(px, py + 4, "BD139/140", size=11, color="#FFFFFF", bold=True, anchor="cm")
    for dx, lbl in [(-20, "E"), (0, "C"), (20, "B")]:
        c.line(px + dx, py + 26, px + dx, py + 62, color="#475569", width=3.8)
        c.text(px + dx, py + 76, lbl, size=14, color=COL_REF, bold=True, anchor="cm")
    c.text(px, y1 + 56, "TO-126 (Q4, Q5, Q6)", size=13, color=COL_VAL, bold=True, anchor="cm")
    c.text(px, py + 102, "从左到右: E - C - B", size=13, color=COL_SYM, bold=True, anchor="cm")
    c.text(px, py + 122, "⚠ 背面金属片与 C 极连通!", size=12, color=COL_WARN_TX, bold=True, anchor="cm")

    c.line(x1 + 525, y1 + 48, x1 + 525, y2 - 16, color="#E2E8F0", width=1.6)

    # 3) TO-220: TIP41C / TIP42C
    px = x1 + 665
    # Metal tab on top
    c.rect(px - 38, py - 46, px + 38, py - 20, fill="#CBD5E1", outline="#475569", width=2, radius=3)
    c.circle(px, py - 33, 7.5, fill="#FFFFFF", outline="#475569", width=1.8)
    # Plastic body
    c.rect(px - 38, py - 20, px + 38, py + 26, fill="#1E293B", outline="#0F172A", width=2, radius=2)
    c.text(px, py - 2, "TIP41C", size=11, color="#FFFFFF", bold=True, anchor="cm")
    c.text(px, py + 13, "TIP42C", size=11, color="#E2E8F0", bold=True, anchor="cm")
    for dx, lbl in [(-22, "B"), (0, "C"), (22, "E")]:
        c.line(px + dx, py + 26, px + dx, py + 62, color="#475569", width=4.2)
        c.text(px + dx, py + 76, lbl, size=14, color=COL_REF, bold=True, anchor="cm")
    c.text(px, y1 + 56, "TO-220 (Q7, Q8)", size=13, color=COL_VAL, bold=True, anchor="cm")
    c.text(px, py + 102, "从左到右: B - C - E", size=13, color=COL_SYM, bold=True, anchor="cm")
    c.text(px, py + 122, "⚠ 顶部金属背板通 C 极，必垫绝缘片!", size=12, color=COL_WARN_TX, bold=True, anchor="cm")


def draw_safety_and_title(c, x1, y1, x2, y2):
    # Middle Safety & Debug Box
    mx2 = x1 + 830
    c.rect(x1, y1, mx2, y2, fill="#FFFDF7", outline="#F59E0B", width=2.0, radius=8)
    c.rect(x1, y1, mx2, y1 + 34, fill="#FEF3C7", outline="#F59E0B", width=1.6, radius=6)
    c.text(x1 + 14, y1 + 17, "⚠ 关键安全与上电调试铁律（按此步骤 100% 防炸机）",
           size=14, color="#92400E", bold=True, anchor="lm")

    notes = [
        ("1. 散热片必须绝缘：",
         "Q7(C=VCC)、Q8(C=GND)、Q4(C=11.3V) 共用同一块铝散热片时，全部必须垫绝缘硅胶片+绝缘粒，",
         "通电前用万用表蜂鸣档测铝片对各管中脚必须完全断路（否则通电即烧管）！"),
        ("2. 首次通电防炸机：",
         "不接喇叭！先将 VR2 拧到最大阻值(500Ω)，电源正极串 10Ω/5W 限流电阻；通电测 TP5(VOUT)",
         "应接近 VCC/2（20V 供电时约 9.8~10.1V），确认无管子发烫即证明前级正常。"),
        ("3. 调甲乙类静态电流：",
         "拆掉限流电阻，万用表毫伏档测 R14+R15 两端（Q7 发射极到 Q8 发射极），缓慢减小 VR2",
         "至读数稳定在 18~25mV（对应末级静态电流 Iq ≈ 30mA），彻底消除小音量交越失真。"),
        ("4. 供电与喇叭建议：",
         "5V USB 裸电功率极小(<0.4W)，请配 USB-C PD 20V 诱骗板（无噪声首选）或 5V→20V 升压板；",
         "推荐自购 3~4 寸 4Ω / 10~15W 全频喇叭，并装入木盒或纸箱音箱壳以获得饱满低音。"),
    ]
    ny = y1 + 48
    for head, line1, line2 in notes:
        c.text(x1 + 14, ny, head, size=13, color=COL_WARN_TX, bold=True, anchor="lt")
        c.text(x1 + 154, ny, line1, size=12.5, color=COL_VAL, anchor="lt")
        c.text(x1 + 154, ny + 21, line2, size=12.5, color=COL_VAL, anchor="lt")
        ny += 52

    # Right Engineering Title Block
    tx1 = mx2 + 18
    c.rect(tx1, y1, x2, y2, fill="#FFFFFF", outline=COL_BORDER, width=2.4, radius=6)
    c.rect(tx1, y1, x2, y1 + 42, fill="#0F172A", outline=COL_BORDER, width=2.0)
    c.text((tx1 + x2)/2, y1 + 21, "工程图纸标题栏 / TITLE BLOCK", size=14, color="#FFFFFF", bold=True, anchor="cm")

    rows = [
        ("项目名称", "8 管纯三极管甲乙类 OTL 音频功放"),
        ("额定输出", "6.7W RMS @ 4Ω (20V) / 10.5W (24V)"),
        ("频率响应", "18 Hz ~ >150 kHz (-3dB, 4Ω)"),
        ("电压增益", "Av = 1 + R7/R16 = 23× (27.2 dB)"),
        ("静态指标", "VOUT=VCC/2, Iq_out≈30mA (20mV)"),
        ("仿真文件", "sim/otl_class_ab_amp.cir (Rev 1.0)"),
    ]
    ry = y1 + 42
    row_h = (y2 - ry) / len(rows)
    for k, v in rows:
        c.line(tx1, ry, x2, ry, color="#CBD5E1", width=1.4)
        c.line(tx1 + 115, ry, tx1 + 115, ry + row_h, color="#CBD5E1", width=1.4)
        c.text(tx1 + 12, ry + row_h/2, k, size=13, color=COL_NOTE, bold=True, anchor="lm")
        c.text(tx1 + 128, ry + row_h/2, v, size=13, color=COL_VAL, bold=True, anchor="lm")
        ry += row_h


def build_schematic():
    c = SchematicCanvas(W, H, scale=SCALE)

    # 1. Subtle engineering drafting grid
    for gx in range(40, W - 30, 40):
        for gy in range(40, H - 30, 40):
            c.draw.rectangle([gx*SCALE-1, gy*SCALE-1, gx*SCALE+1, gy*SCALE+1], fill=COL_GRID)

    # Outer double engineering border
    c.rect(18, 18, W - 18, H - 18, outline=COL_BORDER, width=3.0)
    c.rect(26, 26, W - 26, H - 26, outline=COL_BORDER, width=1.2)

    # Top Title Banner
    c.text(48, 40, "纯三极管甲乙类 (Class-AB) OTL 单声道大音量音响功放 — 完整电路原理图",
           size=24, color="#0F172A", bold=True, anchor="lt")
    c.text(W - 48, 46, "供电: 20V DC (USB-C PD 诱骗 / 5V→20V升压, 兼容 12~24V)  |  负载: 4Ω 10~15W  |  元件与 BOM & SPICE 完全一致",
           size=14, color=COL_REF, bold=True, anchor="rt")
    c.line(38, 78, W - 38, 78, color="#CBD5E1", width=1.8)

    # 2. Functional Stage Background Boxes
    c.stage_box(46, 94, 412, 462, "① 电源输入、防反接与主滤波", bg="#FEF2F2", border="#FCA5A5", title_col="#991B1B")
    c.stage_box(46, 480, 445, 1188, "② 3.5mm 立体声混音、音量与 RF 滤波", bg="#EFF6FF", border="#93C5FD", title_col="#1E40AF")
    c.stage_box(462, 94, 1020, 1188, "③ 中点偏置 (VCC/2)、PNP 差分输入与负反馈 (Av=23×)", bg="#F0FDF4", border="#86EFAC", title_col="#166534")
    c.stage_box(1038, 94, 1568, 1188, "④ 电压放大 (VAS)、自举升压与热补偿偏置 (Vbe 倍增器)", bg="#FFFBEB", border="#FCD34D", title_col="#92400E")
    c.stage_box(1584, 94, 2354, 1188, "⑤ 互补达林顿大功率推挽输出、茹贝尔消振与 4Ω 喇叭", bg="#FAF5FF", border="#D8B4FE", title_col="#6B21A8")

    # =========================================================================
    # Main Power Rail (VCC) and Ground Bus (GND)
    # =========================================================================
    Y_VCC = 192
    Y_GND = 1222

    # VCC red bus runs from D1 cathode (x=255) to Q7 collector (x=1910)
    c.line(255, Y_VCC, 1910, Y_VCC, color=COL_VCC, width=4.0)
    c.test_point(392, 162, "TP1: VCC ≈ 19.7V (20V供电)", anchor="cm")

    # Main GND bus across the bottom
    c.line(80, Y_GND, 2240, Y_GND, color=COL_GND, width=4.0)
    c.text(92, Y_GND + 8, "GND (主地线 — 洞洞板焊接时以 C1 负极为星型接地总汇点，前级小信号地与末级大电流地分开回总地！)",
           size=13.5, color=COL_GND, bold=True, anchor="lt")
    c.gnd(1195, Y_GND)

    # =========================================================================
    # STAGE 1: Power Supply Input, Reverse-Polarity Protection & Filtering
    # =========================================================================
    c.rect(62, 168, 146, 282, fill="#FFFFFF", outline=COL_BORDER, width=2.4, radius=6)
    c.text(104, 180, "J_PWR", size=14, color=COL_REF, bold=True, anchor="ct")
    c.text(104, 200, "DC 20V", size=13, color=COL_VCC, bold=True, anchor="ct")
    c.text(104, 220, "PD 诱骗板", size=12, color=COL_NOTE, anchor="ct")
    c.text(104, 237, "或 5V→20V", size=12, color=COL_NOTE, anchor="ct")
    c.text(104, 254, "升压模块", size=12, color=COL_NOTE, anchor="ct")
    c.circle(146, Y_VCC, 4.5, fill=COL_VCC, outline=COL_VCC)
    c.circle(146, 260, 4.5, fill=COL_GND, outline=COL_GND)
    c.text(136, Y_VCC, "+", size=15, color=COL_VCC, bold=True, anchor="rm")
    c.text(136, 260, "-", size=16, color=COL_GND, bold=True, anchor="rm")

    # D1: 1N5822 Schottky
    c.schottky_h(146, 255, Y_VCC, "D1", "1N5822 (3A)")
    c.text(200, Y_VCC + 20, "防反接保护", size=12, color=COL_NOTE, anchor="ct")

    # C1 (2200uF/35V) & C2 (100nF)
    c.dot(280, Y_VCC, color=COL_VCC)
    c.cap_v(280, Y_VCC, 396, "C1", "2200µF/35V", polarized=True, plus_top=True, label_side="left", dx=30)
    c.dot(348, Y_VCC, color=COL_VCC)
    c.cap_v(348, Y_VCC, 396, "C2", "100nF", polarized=False, label_side="right", dx=20)
    c.wire_path([(146, 260), (168, 260), (168, 396), (348, 396)], color=COL_GND, width=3.0)
    c.dot(280, 396, color=COL_GND)
    c.gnd(314, 396)
    c.dot(314, 396, color=COL_GND)
    c.text(314, 438, "★ 星型接地总汇点", size=12.5, color=COL_WARN_TX, bold=True, anchor="ct")

    # =========================================================================
    # STAGE 2: 3.5mm Audio Input, Stereo-to-Mono Mixer, Volume & RF Filter
    # =========================================================================
    c.rect(60, 595, 138, 765, fill="#FFFFFF", outline=COL_BORDER, width=2.4, radius=6)
    c.text(99, 609, "J_IN", size=15, color=COL_REF, bold=True, anchor="ct")
    c.text(99, 629, "3.5mm", size=13, color=COL_VAL, bold=True, anchor="ct")
    c.text(99, 648, "音频输入", size=12, color=COL_NOTE, anchor="ct")
    c.text(99, 666, "(手机/蓝牙)", size=11, color=COL_NOTE, anchor="ct")
    c.circle(138, 622, 4.5, fill=COL_WIRE, outline=COL_WIRE)
    c.circle(138, 694, 4.5, fill=COL_WIRE, outline=COL_WIRE)
    c.circle(138, 742, 4.5, fill=COL_GND, outline=COL_GND)
    c.text(130, 622, "L", size=13, color=COL_REF, bold=True, anchor="rm")
    c.text(130, 694, "R", size=13, color=COL_REF, bold=True, anchor="rm")
    c.text(130, 742, "G", size=13, color=COL_GND, bold=True, anchor="rm")
    c.wire_path([(138, 742), (162, 742), (162, Y_GND)], color=COL_GND, width=2.8)
    c.dot(162, Y_GND, color=COL_GND)

    # R_mixL & R_mixR (4.7k)
    c.resistor_h(138, 252, 622, "R_mixL", "4.7kΩ", label_pos="top")
    c.resistor_h(138, 252, 694, "R_mixR", "4.7kΩ", label_pos="bottom")
    c.wire_path([(252, 622), (252, 694)], color=COL_WIRE, width=2.8)
    c.dot(252, 658)
    c.wire_path([(252, 658), (288, 658), (288, 755)], color=COL_WIRE, width=2.8)

    # VR1 (A10K Volume Pot) — wiper exits right at y = (755+885)/2 = 820
    c.pot_v(288, 755, 885, wiper_x=328, ref="VR1", val="A10K")
    c.wire_path([(288, 885), (288, Y_GND)], color=COL_GND, width=2.8)
    c.dot(288, Y_GND, color=COL_GND)

    # C3 (4.7uF/25V) + R_in (1k) + C4 (1nF) -> b1 (y=650)
    c.cap_h(328, 405, 820, "C3", "4.7µF/25V", polarized=True, plus_left=False, label_pos="top")
    c.wire_path([(405, 820), (418, 820), (418, 650), (442, 650)], color=COL_WIRE, width=2.8)
    c.resistor_h(442, 540, 650, "R_in", "1kΩ", label_pos="top")

    # C4 (1nF) RF filter cap to GND at x=560
    c.line(540, 650, 690, 650, color=COL_WIRE, width=2.8)
    c.dot(560, 650)
    c.cap_v(560, 650, 795, "C4", "1nF", polarized=False, label_side="left", dx=22)
    c.wire_path([(560, 795), (560, Y_GND)], color=COL_GND, width=2.8)
    c.dot(560, Y_GND, color=COL_GND)
    c.text(552, 830, "RF 抗干扰", size=11.5, color=COL_NOTE, anchor="rm")

    # =========================================================================
    # STAGE 3: Vcc/2 Reference, PNP Differential Pair (Q1, Q2) & NFB
    # =========================================================================
    # R1 (10k) & R2 (10k) at x=530, C5 (100uF/35V) at x=605 -> local GND symbol (zero wire crossings over R_in!)
    c.dot(530, Y_VCC, color=COL_VCC)
    c.resistor_v(530, Y_VCC, 330, "R1", "10kΩ", label_side="right")
    Y_VREF = 352
    c.line(530, 330, 530, Y_VREF, color=COL_WIRE, width=2.8)
    c.dot(530, Y_VREF)
    c.resistor_v(530, Y_VREF, 498, "R2", "10kΩ", label_side="left")

    c.line(530, Y_VREF, 690, Y_VREF, color=COL_WIRE, width=2.8)
    c.dot(605, Y_VREF)
    c.cap_v(605, Y_VREF, 498, "C5", "100µF/35V", polarized=True, plus_top=True, label_side="right", dx=20)
    c.wire_path([(530, 498), (530, 526), (605, 526), (605, 498)], color=COL_GND, width=2.8)
    c.dot(568, 526, color=COL_GND)
    c.gnd(568, 526)
    c.test_point(625, 306, "TP2: VREF≈9.9V", anchor="cm")

    # R3 (18k) from VREF (x=690, y=352) down to b1 (y=650)
    c.resistor_v(690, Y_VREF + 75, 595, "R3", "18kΩ", label_side="left")
    c.line(690, Y_VREF, 690, Y_VREF + 75, color=COL_WIRE, width=2.8)
    c.line(690, 595, 690, 650, color=COL_WIRE, width=2.8)
    c.dot(690, 650)

    # Differential Pair Q1 (left) & Q2 (right): PNP 2N5401 (flip_v=True -> E top, C bottom)
    q1 = c.bjt(760, 650, bjt_type="PNP", mirror=False, flip_v=True,
               ref="Q1", val="2N5401", label_side="none")
    c.text(722, 684, "Q1", size=15, color=COL_REF, bold=True, anchor="rm")
    c.text(722, 703, "2N5401", size=14, color=COL_VAL, bold=True, anchor="rm")

    q2 = c.bjt(910, 650, bjt_type="PNP", mirror=True, flip_v=True,
               ref="Q2", val="2N5401", label_side="none")
    c.text(942, 602, "Q2", size=15, color=COL_REF, bold=True, anchor="lm")
    c.text(942, 621, "2N5401", size=13.5, color=COL_VAL, bold=True, anchor="lm")

    c.line(690, 650, q1["B"][0], q1["B"][1], color=COL_WIRE, width=2.8)

    # R4 (5.6k) tail resistor from VCC to shared emitters e12
    X_TAIL = 835
    c.dot(X_TAIL, Y_VCC, color=COL_VCC)
    c.resistor_v(X_TAIL, Y_VCC, 355, "R4", "5.6kΩ", label_side="right")
    c.wire_path([(X_TAIL, 355), (X_TAIL, 570)], color=COL_WIRE, width=2.8)
    c.dot(X_TAIL, 570)
    c.wire_path([(q1["E"][0], q1["E"][1]), (q1["E"][0], 570), (q2["E"][0], 570), (q2["E"][0], q2["E"][1])],
                color=COL_WIRE, width=2.8)

    # Q1(C) -> R5 (1.5k) to GND + branch right at y=815 to Q3(B)
    Y_Q3B = 815
    c.wire_path([(q1["C"][0], q1["C"][1]), (q1["C"][0], Y_Q3B)], color=COL_WIRE, width=2.8)
    c.dot(q1["C"][0], Y_Q3B)
    c.resistor_v(q1["C"][0], Y_Q3B, 965, "R5", "1.5kΩ", label_side="left")
    c.wire_path([(q1["C"][0], 965), (q1["C"][0], Y_GND)], color=COL_GND, width=2.8)
    c.dot(q1["C"][0], Y_GND, color=COL_GND)

    # Q2(C) -> GND
    c.wire_path([(q2["C"][0], q2["C"][1]), (q2["C"][0], Y_GND)], color=COL_GND, width=2.8)
    c.dot(q2["C"][0], Y_GND, color=COL_GND)

    # Negative Feedback at Q2(B): R16 (1k) + C6 (47uF/25V) to GND, R7 (22k) to VOUT
    X_B2 = 985
    c.line(q2["B"][0], q2["B"][1], X_B2, q2["B"][1], color=COL_WIRE, width=2.8)
    c.dot(X_B2, q2["B"][1])
    c.wire_path([(X_B2, q2["B"][1]), (X_B2, 855)], color=COL_WIRE, width=2.8)
    c.resistor_v(X_B2, 855, 975, "R16", "1kΩ", label_side="left")
    c.cap_v(X_B2, 975, 1118, "C6", "47µF/25V", polarized=True, plus_top=True, label_side="left", dx=30)
    c.wire_path([(X_B2, 1118), (X_B2, Y_GND)], color=COL_GND, width=2.8)
    c.dot(X_B2, Y_GND, color=COL_GND)

    # Feedback return bus along Y_FB=1150 -> R7 (22k) -> VOUT drop at x=2008
    Y_FB = 1150
    c.wire_path([(X_B2, q2["B"][1]), (1012, q2["B"][1]), (1012, Y_FB), (1160, Y_FB)], color=COL_WIRE, width=2.8)
    c.resistor_h(1160, 1300, Y_FB, "R7", "22kΩ (主负反馈)", label_pos="top")
    c.line(1300, Y_FB, 2008, Y_FB, color=COL_WIRE, width=2.8)

    # =========================================================================
    # STAGE 4: VAS (Q3), Miller Cap (C7), Bootstrap (R8,R9,C8) & Vbe Mult (Q4)
    # =========================================================================
    # Q3 (2N5551 NPN) at (1145, 815): B=(1107, 815), C=(1161, 777), E=(1161, 853)
    q3 = c.bjt(1145, Y_Q3B, bjt_type="NPN", mirror=False, flip_v=False,
               ref="Q3", val="2N5551", label_side="none")
    c.text(1112, 856, "Q3", size=15, color=COL_REF, bold=True, anchor="rm")
    c.text(1112, 875, "2N5551", size=14, color=COL_VAL, bold=True, anchor="rm")

    # Wire from Q1(C) (776, 815) -> Q3(B) (1107, 815)
    c.line(q1["C"][0], Y_Q3B, q3["B"][0], q3["B"][1], color=COL_WIRE, width=2.8)
    c.test_point(1048, 780, "TP3: Vb3≈0.95V", anchor="rm")

    # R6 (47 ohm) from Q3(E) to GND
    c.resistor_v(q3["E"][0], q3["E"][1], 995, "R6", "47Ω", label_side="right")
    c.wire_path([(q3["E"][0], 995), (q3["E"][0], Y_GND)], color=COL_GND, width=2.8)
    c.dot(q3["E"][0], Y_GND, color=COL_GND)

    # Miller Compensation Cap C7 (220pF) across Q3 C-B
    c.dot(1086, Y_Q3B)
    c.wire_path([(1086, Y_Q3B), (1086, 705), (1098, 705)], color=COL_WIRE, width=2.4)
    c.cap_h(1098, 1161, 705, "C7", "220pF (米勒防自激)", polarized=False, label_pos="top")
    c.wire_path([(q3["C"][0], q3["C"][1]), (q3["C"][0], 705)], color=COL_WIRE, width=2.8)
    c.dot(q3["C"][0], 705)

    # Bootstrap upper load R8 (680) + R9 (680) at X_VAS = 1350
    X_VAS = 1350
    c.dot(X_VAS, Y_VCC, color=COL_VCC)
    c.resistor_v(X_VAS, Y_VCC, 305, "R8", "680Ω", label_side="left")
    Y_BOOT = 330
    c.line(X_VAS, 305, X_VAS, Y_BOOT, color=COL_WIRE, width=2.8)
    c.dot(X_VAS, Y_BOOT)
    c.resistor_v(X_VAS, Y_BOOT, 460, "R9", "680Ω", label_side="left")
    c.test_point(1245, 330, "TP4: VBOOT≈15.6V", anchor="rm")

    # C8 (100uF/35V Bootstrap cap) from VBOOT -> across top at y=236 -> down to VOUT (x=2008, y=655)
    c.cap_h(X_VAS, 1528, Y_BOOT, "C8", "100µF/35V (自举升压)", polarized=True, plus_left=True, label_pos="top")
    c.wire_path([(1528, Y_BOOT), (1552, Y_BOOT), (1552, 236), (2008, 236), (2008, 655)], color=COL_WIRE, width=2.8)

    # Node c4 (Top of Vbe multiplier / Q5 Base) at Y_C4 = 475
    Y_C4 = 475
    c.line(X_VAS, 460, X_VAS, Y_C4, color=COL_WIRE, width=2.8)
    c.dot(X_VAS, Y_C4)

    # Node c3 (Bottom of Vbe multiplier / Q3 Collector / Q6 Base) at Y_C3 = 835
    Y_C3 = 835
    c.wire_path([(q3["C"][0], 705), (1200, 705), (1200, Y_C3), (X_VAS, Y_C3)], color=COL_WIRE, width=2.8)
    c.dot(X_VAS, Y_C3)

    # Q4 (BD139 NPN Vbe multiplier, MIRRORED so Base faces RIGHT into R10/R11+VR2!)
    # With mirror=True at cx=1366, cy=655: C=(1350, 617), E=(1350, 693), B=(1404, 655)
    c.rect(1284, 588, 1420, 720, fill="#FEF3C7", outline="#F59E0B", width=2.0, dash=True, radius=8)
    c.text(1342, 576, "★ Q4 贴散热片!", size=12, color="#B45309", bold=True, anchor="rb")
    q4 = c.bjt(1366, 655, bjt_type="NPN", mirror=True, flip_v=False,
               ref="Q4", val="BD139", label_side="none")
    c.text(1332, 646, "Q4", size=14, color=COL_REF, bold=True, anchor="rm")
    c.text(1332, 664, "BD139", size=13, color=COL_VAL, bold=True, anchor="rm")

    c.line(X_VAS, Y_C4, q4["C"][0], q4["C"][1], color=COL_WIRE, width=2.8)
    c.line(q4["E"][0], q4["E"][1], X_VAS, Y_C3, color=COL_WIRE, width=2.8)

    # C9 (100nF) AC bypass across Q4 C-E on the LEFT (x=1246)
    c.line(1246, Y_C4, X_VAS, Y_C4, color=COL_WIRE, width=2.6)
    c.cap_v(1246, Y_C4, Y_C3, "C9", "100nF", polarized=False, label_side="left", dx=20)
    c.dot(1246, Y_C3)

    # Fail-safe Vbe Multiplier Resistor Divider at X_VBE = 1452
    X_VBE = 1452
    c.line(X_VAS, Y_C4, X_VBE, Y_C4, color=COL_WIRE, width=2.8)
    c.dot(X_VBE, Y_C4)
    c.resistor_v(X_VBE, Y_C4, 615, "R10", "2.2kΩ", label_side="right")
    c.line(X_VBE, 615, X_VBE, 655, color=COL_WIRE, width=2.8)
    c.dot(X_VBE, 655)
    c.line(q4["B"][0], q4["B"][1], X_VBE, 655, color=COL_WIRE, width=2.8)
    # Lower leg (B-to-E): R11 (680) + VR2 (500Ω fail-safe trimmer)
    c.resistor_v(X_VBE, 655, 745, "R11", "680Ω", label_side="right")
    c.trimmer_v(X_VBE, 745, Y_C3, "VR2", "500Ω 多圈", note="静态电流微调", label_side="right")
    c.line(X_VAS, Y_C3, X_VBE, Y_C3, color=COL_WIRE, width=2.8)
    c.dot(X_VBE, Y_C3)

    # =========================================================================
    # STAGE 5: Complementary Darlington Output (Q5/Q7 + Q6/Q8), Zobel & Speaker
    # =========================================================================
    Y_VOUT = 655

    # Q5 (BD139 NPN Driver) at (1675, 475): B=(1637, 475), C=(1691, 437), E=(1691, 513)
    q5 = c.bjt(1675, Y_C4, bjt_type="NPN", mirror=False, flip_v=False,
               ref="Q5", val="BD139", label_side="none")
    c.text(1712, 464, "Q5", size=15, color=COL_REF, bold=True, anchor="lm")
    c.text(1712, 483, "BD139", size=14, color=COL_VAL, bold=True, anchor="lm")
    c.line(X_VBE, Y_C4, q5["B"][0], q5["B"][1], color=COL_WIRE, width=2.8)
    c.line(q5["C"][0], q5["C"][1], q5["C"][0], Y_VCC, color=COL_VCC, width=3.0)
    c.dot(q5["C"][0], Y_VCC, color=COL_VCC)

    # Q6 (BD140 PNP Driver, flip_v=True) at (1675, 835): B=(1637, 835), E=(1691, 797), C=(1691, 873)
    q6 = c.bjt(1675, Y_C3, bjt_type="PNP", mirror=False, flip_v=True,
               ref="Q6", val="BD140", label_side="none")
    c.text(1712, 828, "Q6", size=15, color=COL_REF, bold=True, anchor="lm")
    c.text(1712, 847, "BD140", size=14, color=COL_VAL, bold=True, anchor="lm")
    c.line(X_VBE, Y_C3, q6["B"][0], q6["B"][1], color=COL_WIRE, width=2.8)
    c.line(q6["C"][0], q6["C"][1], q6["C"][0], Y_GND, color=COL_GND, width=3.0)
    c.dot(q6["C"][0], Y_GND, color=COL_GND)

    # R12 (220) & R13 (220) driver emitter bleeder resistors to VOUT
    X_DRV = q5["E"][0]  # 1691
    Y_E5 = q5["E"][1]   # 513
    Y_E6 = q6["E"][1]   # 797
    c.dot(X_DRV, Y_E5)
    c.resistor_v(X_DRV, Y_E5, Y_VOUT, "R12", "220Ω", label_side="left")
    c.dot(X_DRV, Y_E6)
    c.resistor_v(X_DRV, Y_VOUT, Y_E6, "R13", "220Ω", label_side="left")
    c.dot(X_DRV, Y_VOUT)

    # Q7 (TIP41C NPN Power) at (1894, 513): B=(1852, 513), C=(1910, 471), E=(1910, 555)
    c.rect(1838, 452, 2000, 574, fill="#FEE2E2", outline="#EF4444", width=1.6, dash=True, radius=8)
    c.text(1902, 444, "▲ 装铝散热片(加绝缘片!)", size=12, color=COL_WARN_TX, bold=True, anchor="rb")
    q7 = c.bjt(1894, Y_E5, bjt_type="NPN", mirror=False, flip_v=False,
               ref="Q7", val="TIP41C", label_side="right", power=True)
    c.line(X_DRV, Y_E5, q7["B"][0], q7["B"][1], color=COL_WIRE, width=2.8)
    c.line(q7["C"][0], q7["C"][1], q7["C"][0], Y_VCC, color=COL_VCC, width=3.6)
    c.dot(q7["C"][0], Y_VCC, color=COL_VCC)

    # Q8 (TIP42C PNP Power, flip_v=True) at (1894, 797): B=(1852, 797), E=(1910, 755), C=(1910, 839)
    c.rect(1838, 736, 2000, 858, fill="#FEE2E2", outline="#EF4444", width=1.6, dash=True, radius=8)
    c.text(1902, 868, "▼ 装铝散热片(加绝缘片!)", size=12, color=COL_WARN_TX, bold=True, anchor="rt")
    q8 = c.bjt(1894, Y_E6, bjt_type="PNP", mirror=False, flip_v=True,
               ref="Q8", val="TIP42C", label_side="right", power=True)
    c.line(X_DRV, Y_E6, q8["B"][0], q8["B"][1], color=COL_WIRE, width=2.8)
    c.line(q8["C"][0], q8["C"][1], q8["C"][0], Y_GND, color=COL_GND, width=3.6)
    c.dot(q8["C"][0], Y_GND, color=COL_GND)

    # R14 (0.33Ω/2W) & R15 (0.33Ω/2W) emitter degeneration / test resistors
    X_PWR = q7["E"][0]  # 1910
    c.resistor_v(X_PWR, q7["E"][1], Y_VOUT, "R14", "0.33Ω/2W", label_side="right", bh=44)
    c.resistor_v(X_PWR, Y_VOUT, q8["E"][1], "R15", "0.33Ω/2W", label_side="right", bh=44)
    c.test_point(1802, 622, "TP6: V(R14+R15)=20mV", anchor="cm")

    # VOUT Midpoint Bus (from R12/R13 at x=1691 -> R14/R15 at x=1910 -> x=2065 -> C11 -> SPK)
    c.line(X_DRV, Y_VOUT, 2075, Y_VOUT, color=COL_WIRE, width=3.4)
    c.dot(X_PWR, Y_VOUT)
    c.dot(2008, Y_VOUT)
    # Connect VOUT down to R7 feedback bus at Y_FB=1150
    c.line(2008, Y_VOUT, 2008, Y_FB, color=COL_WIRE, width=2.8)
    c.test_point(2095, 588, "TP5: VOUT≈9.9V", anchor="cm")

    # Zobel Stability Network (R17=10Ω/1W + C10=100nF CBB) at x=2065
    X_ZOB = 2065
    c.dot(X_ZOB, Y_VOUT)
    c.resistor_v(X_ZOB, Y_VOUT, 800, "R17", "10Ω/1W", label_side="right")
    c.cap_v(X_ZOB, 800, 945, "C10", "100nF CBB", polarized=False, label_side="right", dx=20)
    c.wire_path([(X_ZOB, 945), (X_ZOB, Y_GND)], color=COL_GND, width=2.8)
    c.dot(X_ZOB, Y_GND, color=COL_GND)
    c.text(X_ZOB + 20, 978, "茹贝尔消振网络", size=12, color=COL_NOTE, anchor="lm")

    # Output Coupling Cap C11 (2200uF/35V) -> Speaker (4Ω 10W~15W)
    c.cap_h(2075, 2192, Y_VOUT, "C11", "2200µF/35V", polarized=True, plus_left=True, label_pos="top")
    c.text(2134, Y_VOUT + 28, "OTL输出隔直", size=12, color=COL_NOTE, anchor="ct")

    spk = c.speaker(2216, Y_VOUT + 18)
    c.line(2192, Y_VOUT, spk["pos"][0], spk["pos"][1], color=COL_WIRE, width=3.4)
    c.wire_path([spk["neg"], (2216, Y_GND)], color=COL_GND, width=3.4)
    c.dot(2216, Y_GND, color=COL_GND)

    c.text(2274, Y_VOUT - 54, "SPK (自购喇叭)", size=15, color=COL_REF, bold=True, anchor="cb")
    c.text(2284, Y_VOUT + 82, "推荐: 3~4寸全频", size=13, color=COL_VAL, bold=True, anchor="ct")
    c.text(2284, Y_VOUT + 102, "4Ω / 10W~15W", size=14, color=COL_VCC, bold=True, anchor="ct")

    # =========================================================================
    # Bottom Reference Strip: Pinout Diagrams + Safety Notes + Title Block
    # =========================================================================
    draw_pinout_legend(c, 46, 1272, 838, 1612)
    draw_safety_and_title(c, 856, 1272, 2354, 1612)

    png_path = "/Users/xlisp/PyPro/audio-equipment/docs/schematic.png"
    svg_path = "/Users/xlisp/PyPro/audio-equipment/docs/schematic.svg"
    c.save(png_path, svg_path)
    print(f"Saved:\n  PNG: {png_path}\n  SVG: {svg_path}")


if __name__ == "__main__":
    build_schematic()
