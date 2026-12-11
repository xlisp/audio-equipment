#!/usr/bin/env python3
"""
Small drawing library for the step-by-step "comic strip" circuit tutorial.
Textbook look: black components on white, NEW parts in orange, current arrows red/blue,
mini oscilloscope boxes for waveforms.
"""
import math
import os
import re

from PIL import Image, ImageDraw, ImageFont

_FONT_CANDIDATES = [
    "/System/Library/AssetsV2/com_apple_MobileAsset_Font7/3419f2a427639ad8c8e139149a287865a90fa17e.asset/AssetData/PingFang.ttc",
    "/System/Library/AssetsV2/com_apple_MobileAsset_Font7/eb257c12d1a51c8c661b89f30eec56cacf9b8987.asset/AssetData/STHEITI.ttf",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
]
FONT_FILE = next((p for p in _FONT_CANDIDATES if os.path.exists(p)), None)
assert FONT_FILE, "No CJK font found"
IS_PINGFANG = FONT_FILE.endswith("PingFang.ttc")

INK = "#111827"
WIRE = "#1F2937"
NEW = "#EA580C"
NEW_BG = "#FFF7ED"
NEW_BD = "#FDBA74"
RED = "#DC2626"
BLUE = "#2563EB"
GREEN = "#059669"
PURPLE = "#7C3AED"
GRAY = "#9CA3AF"
NOTE = "#475569"
NAME = "#0B4F8C"
PANEL_BG = "#F8FAFC"
PANEL_BD = "#CBD5E1"

_TOKEN_RE = re.compile(r"(?:[A-Za-z0-9_.+\-−×/=≈()%µΩ°~:,'’]+|\s+|.)[。，、；：！？）】》」』”’]*", re.S)


class Comic:
    def __init__(self, w=1500, h=950, s=2):
        self.w, self.h, self.s = w, h, s
        self.img = Image.new("RGB", (w * s, h * s), "#FFFFFF")
        self.d = ImageDraw.Draw(self.img)
        self._fonts = {}

    # ------------------------------------------------------------ basics
    def font(self, size, bold=False):
        key = (size, bold)
        if key not in self._fonts:
            if IS_PINGFANG:
                idx = 11 if bold else 3
                self._fonts[key] = ImageFont.truetype(FONT_FILE, int(size * self.s), index=idx)
            else:
                self._fonts[key] = ImageFont.truetype(FONT_FILE, int(size * self.s))
        return self._fonts[key]

    def _w(self, w):
        return max(1, int(round(w * self.s)))

    def line(self, x1, y1, x2, y2, col=WIRE, w=2.6, dash=False):
        s = self.s
        if not dash:
            self.d.line([x1 * s, y1 * s, x2 * s, y2 * s], fill=col, width=self._w(w))
            return
        dist = math.hypot(x2 - x1, y2 - y1)
        if dist == 0:
            return
        ux, uy = (x2 - x1) / dist, (y2 - y1) / dist
        p = 0.0
        while p < dist:
            e = min(p + 8, dist)
            self.d.line([(x1 + ux * p) * s, (y1 + uy * p) * s, (x1 + ux * e) * s, (y1 + uy * e) * s],
                        fill=col, width=self._w(w))
            p += 14

    def path(self, pts, col=WIRE, w=2.6):
        for a, b in zip(pts, pts[1:]):
            self.line(a[0], a[1], b[0], b[1], col, w)

    def dot(self, x, y, col=WIRE, r=4.8):
        self.circle(x, y, r, fill=col, outline=col, w=1)

    def circle(self, cx, cy, r, fill=None, outline=WIRE, w=2.4):
        s = self.s
        self.d.ellipse([(cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s],
                       fill=fill, outline=outline, width=self._w(w))

    def rect(self, x1, y1, x2, y2, fill=None, outline=None, w=2.0, r=10, dash=False):
        s = self.s
        self.d.rounded_rectangle([x1 * s, y1 * s, x2 * s, y2 * s], radius=r * s, fill=fill,
                                 outline=None if dash else outline, width=self._w(w))
        if dash and outline:
            for a, b, c, e in [(x1, y1, x2, y1), (x2, y1, x2, y2), (x2, y2, x1, y2), (x1, y2, x1, y1)]:
                self.line(a, b, c, e, outline, w, dash=True)

    def poly(self, pts, fill=None, outline=WIRE, w=2.4):
        s = self.s
        sp = [(x * s, y * s) for x, y in pts]
        if fill:
            self.d.polygon(sp, fill=fill)
        if outline:
            for i in range(len(sp)):
                self.d.line([sp[i], sp[(i + 1) % len(sp)]], fill=outline, width=self._w(w))

    def arc(self, cx, cy, r, a0, a1, col=WIRE, w=2.4):
        s = self.s
        self.d.arc([(cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s], a0, a1, fill=col, width=self._w(w))

    def arrow(self, x1, y1, x2, y2, col=RED, w=3.4, head=13):
        dist = math.hypot(x2 - x1, y2 - y1)
        if dist == 0:
            return
        ux, uy = (x2 - x1) / dist, (y2 - y1) / dist
        bx, by = x2 - ux * head, y2 - uy * head
        self.line(x1, y1, bx, by, col, w)
        px, py = -uy, ux
        aw = head * 0.5
        self.poly([(x2, y2), (bx + px * aw, by + py * aw), (bx - px * aw, by - py * aw)], fill=col, outline=col, w=1)

    def text(self, x, y, txt, size=16, col=INK, bold=False, anchor="lt"):
        ha = {"l": "l", "c": "m", "r": "r"}[anchor[0]]
        va = {"t": "a", "m": "m", "b": "d"}[anchor[1]]
        self.d.text((x * self.s, y * self.s), txt, fill=col, font=self.font(size, bold), anchor=ha + va)

    def text_width(self, txt, size=16, bold=False):
        return self.font(size, bold).getlength(txt) / self.s

    def wrap(self, text, size, bold, maxw):
        f = self.font(size, bold)
        out = []
        for para in text.split("\n"):
            cur = ""
            for tok in _TOKEN_RE.findall(para):
                trial = cur + tok
                if cur == "" or f.getlength(trial) / self.s <= maxw:
                    cur = trial
                else:
                    out.append(cur.rstrip())
                    cur = tok.lstrip()
            out.append(cur)
        return out

    def note(self, x1, y1, x2, items, title=None, fill="#FFFFFF", outline=PANEL_BD, title_col=INK,
             size=16, pad=14, lh=1.55, w=1.8, title_size=None):
        """Auto-height wrapped note box. items: str or (text, color, bold, size). Returns bottom y."""
        maxw = x2 - x1 - 2 * pad
        rows = []
        if title:
            ts = title_size or size + 2
            for ln in self.wrap(title, ts, True, maxw):
                rows.append((ln, title_col, True, ts))
        for it in items:
            if isinstance(it, str):
                t, col, b, sz = it, INK, False, size
            else:
                t = it[0]
                col = it[1] if len(it) > 1 else INK
                b = it[2] if len(it) > 2 else False
                sz = it[3] if len(it) > 3 else size
            if t == "":
                rows.append(("", INK, False, sz * 0.5))
                continue
            for ln in self.wrap(t, sz, b, maxw):
                rows.append((ln, col, b, sz))
        h = pad * 2 + sum(r[3] * lh for r in rows) - rows[-1][3] * (lh - 1.15)
        self.rect(x1, y1, x2, y1 + h, fill=fill, outline=outline, w=w, r=10)
        y = y1 + pad
        for t, col, b, sz in rows:
            if t:
                self.text(x1 + pad, y, t, sz, col, b, "lt")
            y += sz * lh
        return y1 + h

    def badge(self, x, y, txt, col=RED, r=14, size=15):
        self.circle(x, y, r, fill=col, outline=col, w=1)
        self.text(x, y, txt, size, "#FFFFFF", True, "cm")

    # ------------------------------------------------------------ layout
    def header(self, step, title, sub, legend=True):
        self.rect(28, 22, 160, 80, fill=NEW, outline=None, r=14)
        label = f"第 {step} 格" if isinstance(step, int) else step
        self.text(94, 51, label, 24, "#FFFFFF", True, "cm")
        self.text(180, 24, title, 28, INK, True, "lt")
        self.text(182, 66, sub, 16, NOTE, False, "lt")
        if legend:
            x = self.w - 40
            self.text(x, 34, "橙色 = 这一格新加的部件", 15, NEW, True, "rt")
            self.text(x, 60, "黑色 = 前面已经有的部件", 15, INK, False, "rt")
        self.line(28, 100, self.w - 28, 100, PANEL_BD, 2)

    def panel(self, x1, y1, x2, y2, title=None, fill=PANEL_BG, outline=PANEL_BD, title_col=INK):
        self.rect(x1, y1, x2, y2, fill=fill, outline=outline, w=1.8, r=14)
        if title:
            self.text((x1 + x2) / 2, y1 + 14, title, 19, title_col, True, "ct")

    def bigx(self, x, y, r=34, col=RED):
        self.line(x - r, y - r, x + r, y + r, col, 7)
        self.line(x - r, y + r, x + r, y - r, col, 7)

    def tick(self, x, y, r=22, col=GREEN):
        self.line(x - r, y, x - r * 0.3, y + r * 0.7, col, 7)
        self.line(x - r * 0.3, y + r * 0.7, x + r, y - r * 0.8, col, 7)

    # ------------------------------------------------------------ symbols
    def _labels(self, x, y, name, val, side, col, dx=14):
        ncol = NEW if col == NEW else NAME
        if side == "r":
            if name:
                self.text(x + dx, y - 10, name, 16, ncol, True, "lm")
            if val:
                self.text(x + dx, y + 11, val, 14, INK, True, "lm")
        elif side == "l":
            if name:
                self.text(x - dx, y - 10, name, 16, ncol, True, "rm")
            if val:
                self.text(x - dx, y + 11, val, 14, INK, True, "rm")
        elif side == "t":
            if val:
                self.text(x, y - dx, val, 14, INK, True, "cb")
            if name:
                self.text(x, y - dx - 20, name, 16, ncol, True, "cb")
        elif side == "b":
            if name:
                self.text(x, y + dx, name, 16, ncol, True, "ct")
            if val:
                self.text(x, y + dx + 20, val, 14, INK, True, "ct")

    def res_v(self, x, y1, y2, name="", val="", side="r", col=INK, body=44, bw=17):
        cy = (y1 + y2) / 2
        self.line(x, y1, x, cy - body / 2)
        self.line(x, cy + body / 2, x, y2)
        self.rect(x - bw / 2, cy - body / 2, x + bw / 2, cy + body / 2,
                  fill=NEW_BG if col == NEW else "#FFFFFF", outline=col, w=2.6, r=2)
        self._labels(x, cy, name, val, side, col, dx=bw / 2 + 8)

    def res_h(self, x1, x2, y, name="", val="", side="t", col=INK, body=48, bh=17):
        cx = (x1 + x2) / 2
        self.line(x1, y, cx - body / 2, y)
        self.line(cx + body / 2, y, x2, y)
        self.rect(cx - body / 2, y - bh / 2, cx + body / 2, y + bh / 2,
                  fill=NEW_BG if col == NEW else "#FFFFFF", outline=col, w=2.6, r=2)
        self._labels(cx, y, name, val, side, col, dx=bh / 2 + 6)

    def cap_v(self, x, y1, y2, name="", val="", side="r", col=INK, pol=False, pw=17):
        cy = (y1 + y2) / 2
        g = 5
        self.line(x, y1, x, cy - g)
        self.line(x, cy + g, x, y2)
        self.line(x - pw, cy - g, x + pw, cy - g, col, 3.6)
        if pol:
            self.rect(x - pw, cy + g, x + pw, cy + g + 5, fill=col, outline=col, w=1, r=1)
            self.text(x - pw - 4, cy - g - 9, "+", 16, RED, True, "rm")
        else:
            self.line(x - pw, cy + g, x + pw, cy + g, col, 3.6)
        self._labels(x, cy, name, val, side, col, dx=pw + (18 if (pol and side == "l") else 8))

    def cap_h(self, x1, x2, y, name="", val="", side="t", col=INK, pol=False, ph=17):
        cx = (x1 + x2) / 2
        g = 5
        self.line(x1, y, cx - g, y)
        self.line(cx + g, y, x2, y)
        self.line(cx - g, y - ph, cx - g, y + ph, col, 3.6)
        if pol:
            self.rect(cx + g, y - ph, cx + g + 5, y + ph, fill=col, outline=col, w=1, r=1)
            self.text(cx - g - 10, y - ph - 2, "+", 16, RED, True, "cb")
        else:
            self.line(cx + g, y - ph, cx + g, y + ph, col, 3.6)
        self._labels(cx, y, name, val, side, col, dx=ph + (14 if (pol and side == "t") else 6))

    def batt_v(self, x, y1, y2, label="", side="r", col=INK, sub=""):
        cy = (y1 + y2) / 2
        self.line(x, y1, x, cy - 6)
        self.line(x, cy + 6, x, y2)
        self.line(x - 22, cy - 6, x + 22, cy - 6, col, 3.2)
        self.line(x - 12, cy + 6, x + 12, cy + 6, col, 6)
        self.text(x + 28 if side == "l" else x - 28, cy - 14, "+", 15, RED, True, "cm")
        self._labels(x, cy, label, sub, side, col, dx=30)

    def gnd(self, x, y, col=WIRE):
        self.line(x, y, x, y + 14, col, 2.6)
        self.line(x - 15, y + 14, x + 15, y + 14, col, 2.8)
        self.line(x - 9, y + 20, x + 9, y + 20, col, 2.4)
        self.line(x - 3, y + 26, x + 3, y + 26, col, 2.0)

    def rail(self, x1, x2, y, label, col=RED, side="l", w=3.6):
        self.line(x1, y, x2, y, col, w)
        if side == "l":
            self.text(x1 - 8, y, label, 16, col, True, "rm")
        else:
            self.text(x2 + 8, y, label, 16, col, True, "lm")

    def src_v(self, x, y1, y2, label="", side="l", col=INK, sub=""):
        cy = (y1 + y2) / 2
        r = 24
        self.line(x, y1, x, cy - r)
        self.line(x, cy + r, x, y2)
        self.circle(x, cy, r, fill="#FFFFFF", outline=col, w=2.6)
        pts = []
        for i in range(41):
            t = i / 40
            pts.append((x - 13 + 26 * t, cy - 8 * math.sin(2 * math.pi * t)))
        self.path(pts, col, 2.4)
        self._labels(x, cy, label, sub, side, col, dx=32)

    def speaker(self, x, cy, col=INK, label="喇叭", sub="4Ω"):
        """Leads exit LEFT at (x, cy-18) [+] and (x, cy+18) [-]."""
        self.line(x, cy - 18, x + 12, cy - 18)
        self.line(x, cy + 18, x + 12, cy + 18)
        self.rect(x + 12, cy - 24, x + 34, cy + 24, fill="#FFFFFF", outline=col, w=2.6, r=2)
        self.poly([(x + 34, cy - 24), (x + 64, cy - 46), (x + 64, cy + 46), (x + 34, cy + 24)],
                  fill="#FFFFFF", outline=col, w=2.6)
        self.arc(x + 60, cy, 18, -40, 40, NAME, 2.2)
        self.arc(x + 60, cy, 30, -40, 40, NAME, 2.2)
        if label:
            self.text(x + 40, cy - 56, label, 15, NAME, True, "cb")
        if sub:
            self.text(x + 40, cy + 56, sub, 14, INK, True, "ct")
        return (x, cy - 18), (x, cy + 18)

    def diode_h(self, x1, x2, y, name="", val="", col=INK):
        cx = (x1 + x2) / 2
        self.line(x1, y, cx - 13, y)
        self.line(cx + 13, y, x2, y)
        self.poly([(cx - 13, y - 13), (cx - 13, y + 13), (cx + 13, y)], fill="#FFFFFF", outline=col, w=2.4)
        self.line(cx + 13, y - 14, cx + 13, y + 14, col, 3)
        self._labels(cx, y, name, val, "t", col, dx=18)

    def pot_v(self, x, y1, y2, name="", val="", col=INK, wiper_len=36):
        cy = (y1 + y2) / 2
        self.res_v(x, y1, y2, "", "", col=col, body=52)
        self.line(x + 9 + wiper_len, cy, x + 12, cy)
        self.poly([(x + 10, cy), (x + 21, cy - 6), (x + 21, cy + 6)], fill=col, outline=col, w=1)
        self._labels(x, cy, name, val, "l", col, dx=16)
        return (x + 9 + wiper_len, cy)

    def bjt(self, cx, cy, kind="NPN", mirror=False, flip=False, k=1.0, col=INK,
            name="", val="", side="r", pins=True):
        """No-circle textbook BJT. Returns dict B/C/E pin coordinates.
        flip=False: C top, E bottom.  flip=True: E top, C bottom (usual for PNP).
        mirror=True: base enters from the right."""
        sx = -1 if mirror else 1
        bar = cx - 8 * k * sx
        B = (cx - 40 * k * sx, cy)
        lx = cx + 16 * k * sx
        top = (lx, cy - 46 * k)
        bot = (lx, cy + 46 * k)
        self.line(B[0], B[1], bar, cy)
        self.line(bar, cy - 19 * k, bar, cy + 19 * k, col, 4.4)
        self.line(bar, cy - 8 * k, lx, cy - 26 * k, col, 2.8)
        self.line(lx, cy - 26 * k, lx, top[1])
        self.line(bar, cy + 8 * k, lx, cy + 26 * k, col, 2.8)
        self.line(lx, cy + 26 * k, lx, bot[1])
        if flip:
            E, C = top, bot
            e0, e1 = (bar, cy - 8 * k), (lx, cy - 26 * k)
        else:
            C, E = top, bot
            e0, e1 = (bar, cy + 8 * k), (lx, cy + 26 * k)
        if kind == "NPN":
            t = 0.88
            tip = (e0[0] + (e1[0] - e0[0]) * t, e0[1] + (e1[1] - e0[1]) * t)
            dx, dy = e1[0] - e0[0], e1[1] - e0[1]
        else:
            t = 0.22
            tip = (e0[0] + (e1[0] - e0[0]) * t, e0[1] + (e1[1] - e0[1]) * t)
            dx, dy = e0[0] - e1[0], e0[1] - e1[1]
        ln = math.hypot(dx, dy)
        ux, uy = dx / ln, dy / ln
        px, py = -uy, ux
        al, aw = 12 * min(k, 1.5), 6 * min(k, 1.5)
        self.poly([tip, (tip[0] - al * ux + aw * px, tip[1] - al * uy + aw * py),
                   (tip[0] - al * ux - aw * px, tip[1] - al * uy - aw * py)], fill=col, outline=col, w=1)
        if pins:
            ps = 13 if k < 1.5 else 16
            self.text(B[0] + 9 * sx, cy - 6, "B", ps, NOTE, True, "cb")
            self.text(lx + 9 * sx, C[1] + (9 if C[1] < cy else -9), "C", ps, NOTE, True, ("l" if sx > 0 else "r") + "m")
            self.text(lx + 9 * sx, E[1] + (9 if E[1] < cy else -9), "E", ps, NOTE, True, ("l" if sx > 0 else "r") + "m")
        if name or val:
            ncol = NEW if col == NEW else NAME
            off = 26 * k + 12
            if side == "r":
                self.text(cx + off, cy - 11, name, 17, ncol, True, "lm")
                self.text(cx + off, cy + 11, val, 14, INK, True, "lm")
            elif side == "l":
                self.text(cx - off - 10, cy - 30, name, 17, ncol, True, "rm")
                self.text(cx - off - 10, cy - 10, val, 14, INK, True, "rm")
        return {"B": B, "C": C, "E": E}

    def wave(self, x1, y1, x2, y2, kind="sine", col=BLUE, amp=0.7, title=None, dc=None,
             cycles=2, title_col=INK, title_size=14):
        self.rect(x1, y1, x2, y2, fill="#FFFFFF", outline="#94A3B8", w=1.6, r=8)
        mid = (y1 + y2) / 2
        hh = (y2 - y1) / 2 - 7
        self.line(x1 + 6, mid, x2 - 6, mid, "#CBD5E1", 1.4, dash=True)
        if dc:
            self.text(x1 + 7, mid - 3, dc, 12, NOTE, True, "lb")
        pts = []
        n = 240
        for i in range(n + 1):
            t = i / n
            xx = x1 + 10 + t * (x2 - x1 - 20)
            s = math.sin(2 * math.pi * cycles * t)
            if kind == "sine":
                v = s
            elif kind == "inv":
                v = -s
            elif kind == "half":
                v = max(0.0, s)
            elif kind == "xover":
                dz = 0.38
                v = 0.0 if abs(s) < dz else (abs(s) - dz) / (1 - dz) * math.copysign(1, s)
            else:
                v = 0.0
            pts.append((xx, mid - v * amp * hh))
        self.path(pts, col, 2.8)
        if title:
            self.text((x1 + x2) / 2, y1 - 5, title, title_size, title_col, True, "cb")

    def block(self, x1, y1, x2, y2, lines, col=GRAY, fill="#F3F4F6"):
        self.rect(x1, y1, x2, y2, fill=fill, outline=col, w=2.4, r=10)
        n = len(lines)
        cy = (y1 + y2) / 2
        for i, (t, sz, c, b) in enumerate(lines):
            self.text((x1 + x2) / 2, cy + (i - (n - 1) / 2) * (sz + 9), t, sz, c, b, "cm")

    def hop_h(self, x1, x2, y, hops=(), col=WIRE, w=2.6, r=7):
        xs = sorted(hops)
        cur = x1
        for hx in xs:
            self.line(cur, y, hx - r, y, col, w)
            self.arc(hx, y, r, 180, 360, col, w)
            cur = hx + r
        self.line(cur, y, x2, y, col, w)

    def save(self, path, out_scale=1.5):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        out = self.img.resize((int(self.w * out_scale), int(self.h * out_scale)), Image.Resampling.LANCZOS)
        out.save(path, optimize=True)
        print("saved", path)
