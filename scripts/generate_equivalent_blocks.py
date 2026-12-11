#!/usr/bin/env python3
"""
Generate a visual "Equivalent-Circuit Decomposition" diagram (PNG + SVG)
showing how the 8-transistor OTL amplifier simplifies into 4 familiar textbook blocks
plus a quick visual cheat-sheet of the 5 capacitor roles.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 2200, 1400
SCALE = 2
OUT_W, OUT_H = 2800, 1782

FONT_PATHS = [
    "/System/Library/AssetsV2/com_apple_MobileAsset_Font7/3419f2a427639ad8c8e139149a287865a90fa17e.asset/AssetData/PingFang.ttc",
    "/System/Library/AssetsV2/com_apple_MobileAsset_Font7/eb257c12d1a51c8c661b89f30eec56cacf9b8987.asset/AssetData/STHEITI.ttf",
]
FONT_FILE = next((p for p in FONT_PATHS if os.path.exists(p)), None)
assert FONT_FILE is not None

COL_BG = "#FDFDFB"
COL_BORDER = "#1E293B"
COL_WIRE = "#0F5132"
COL_REF = "#0B4F8C"
COL_VAL = "#111827"
COL_NOTE = "#475569"
COL_RED = "#B91C1C"
COL_SYM = "#8B1E24"


class Canvas:
    def __init__(self, w, h, s=2):
        self.w, self.h, self.s = w, h, s
        self.img = Image.new("RGB", (w * s, h * s), COL_BG)
        self.draw = ImageDraw.Draw(self.img)
        self.fonts = {}

    def _font(self, size, bold=False):
        key = (size, bold)
        if key not in self.fonts:
            idx = 11 if (bold and FONT_FILE.endswith(".ttc")) else (3 if FONT_FILE.endswith(".ttc") else 0)
            try:
                self.fonts[key] = ImageFont.truetype(FONT_FILE, int(size * self.s), index=idx)
            except Exception:
                self.fonts[key] = ImageFont.truetype(FONT_FILE, int(size * self.s))
        return self.fonts[key]

    def rect(self, x1, y1, x2, y2, fill=None, outline=None, width=2, radius=10):
        s = self.s
        self.draw.rounded_rectangle(
            [x1*s, y1*s, x2*s, y2*s], radius=radius*s,
            fill=fill, outline=outline, width=max(1, int(width*s))
        )

    def line(self, x1, y1, x2, y2, color=COL_WIRE, width=3):
        s = self.s
        self.draw.line([x1*s, y1*s, x2*s, y2*s], fill=color, width=max(1, int(width*s)))

    def arrow(self, x1, y1, x2, y2, color=COL_WIRE, width=3.5):
        import math
        self.line(x1, y1, x2, y2, color=color, width=width)
        dx, dy = x2 - x1, y2 - y1
        ln = math.hypot(dx, dy)
        if ln == 0:
            return
        ux, uy = dx / ln, dy / ln
        px, py = -uy, ux
        al, aw = 14, 7
        s = self.s
        pts = [
            (x2*s, y2*s),
            ((x2 - al*ux + aw*px)*s, (y2 - al*uy + aw*py)*s),
            ((x2 - al*ux - aw*px)*s, (y2 - al*uy - aw*py)*s),
        ]
        self.draw.polygon(pts, fill=color)

    def poly(self, pts, fill=None, outline=COL_SYM, width=2.5):
        s = self.s
        spts = [(x*s, y*s) for x, y in pts]
        if fill:
            self.draw.polygon(spts, fill=fill, outline=outline)
        if outline:
            for i in range(len(spts)):
                self.draw.line([spts[i], spts[(i+1) % len(spts)]], fill=outline, width=max(1, int(width*s)))

    def circle(self, cx, cy, r, fill=None, outline=COL_SYM, width=2.5):
        s = self.s
        self.draw.ellipse(
            [(cx-r)*s, (cy-r)*s, (cx+r)*s, (cy+r)*s],
            fill=fill, outline=outline, width=max(1, int(width*s))
        )

    def text(self, x, y, txt, size=15, color=COL_VAL, bold=False, anchor="lt"):
        s = self.s
        font = self._font(size, bold=bold)
        bbox = self.draw.textbbox((0, 0), txt, font=font)
        tw = (bbox[2] - bbox[0]) / s
        th = (bbox[3] - bbox[1]) / s
        ox, oy = bbox[0] / s, bbox[1] / s
        ha, va = anchor[0], anchor[1]
        px = x if ha == "l" else (x - tw/2 if ha == "c" else x - tw)
        py = y if va == "t" else (y - th/2 if va == "m" else y - th)
        self.draw.text(((px - ox)*s, (py - oy)*s), txt, fill=color, font=font)

    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        out = self.img.resize((OUT_W, OUT_H), Image.Resampling.LANCZOS)
        out.save(path, dpi=(300, 300))


def build():
    c = Canvas(W, H, SCALE)
    c.rect(18, 18, W - 18, H - 18, fill=COL_BG, outline=COL_BORDER, width=3, radius=8)

    # Header
    c.text(50, 42, "把复杂的 8 管功放拆成 4 块「课本级」等效电路 + 电容作用一览",
           size=28, color="#0F172A", bold=True, anchor="lt")
    c.text(50, 82, "读图心法：先忘掉 8 只三极管，只看 4 个独立模块！每个模块都能用单管电路或初中欧姆定律直接口算。",
           size=16, color=COL_REF, bold=True, anchor="lt")
    c.line(42, 114, W - 42, 114, color="#CBD5E1", width=2)

    # =====================================================================
    # TOP ROW: 4 Equivalent Circuit Blocks Connected Left -> Right + NFB Loop
    # =====================================================================
    y_top, y_bot = 145, 710

    # --- Block 1: Differential Input + NFB === Op-Amp Comparator ---
    b1x1, b1x2 = 50, 535
    c.rect(b1x1, y_top, b1x2, y_bot, fill="#F0FDF4", outline="#22C55E", width=2.8, radius=14)
    c.rect(b1x1, y_top, b1x2, y_top + 46, fill="#DCFCE7", outline="#22C55E", width=2.2, radius=12)
    c.text((b1x1+b1x2)/2, y_top + 23, "模块①：Q1 + Q2 差分输入级", size=18, color="#166534", bold=True, anchor="cm")

    c.text((b1x1+b1x2)/2, y_top + 74, "等效为：一个「减法器 / 运放前端」", size=16, color=COL_REF, bold=True, anchor="cm")
    # Draw simplified op-amp triangle inside
    cx, cy = 290, 340
    c.poly([(cx - 85, cy - 68), (cx - 85, cy + 68), (cx + 80, cy)], fill="#FFFFFF", outline=COL_SYM, width=3.2)
    c.text(cx - 64, cy - 28, "+", size=22, color=COL_RED, bold=True, anchor="cm")
    c.text(cx - 64, cy + 28, "−", size=24, color=COL_REF, bold=True, anchor="cm")
    c.text(cx - 12, cy, "Q1 / Q2", size=15, color=COL_VAL, bold=True, anchor="cm")
    # + input (audio + 10V ref)
    c.line(100, cy - 28, cx - 85, cy - 28, color=COL_WIRE, width=3)
    c.text(100, cy - 48, "音频输入 +", size=14, color=COL_VAL, bold=True, anchor="lt")
    c.text(100, cy - 28 + 14, "VREF = 10V", size=13, color=COL_RED, bold=True, anchor="lt")
    # - input (feedback)
    c.line(150, cy + 28, cx - 85, cy + 28, color="#7C3AED", width=3)
    c.text(80, cy + 56, "来自输出 VOUT 的负反馈", size=13, color="#6D28D9", bold=True, anchor="lt")
    # Output of block 1
    c.line(cx + 80, cy, b1x2 - 20, cy, color=COL_WIRE, width=3)

    # Explanation bullets
    c.rect(b1x1 + 20, 448, b1x2 - 20, y_bot - 22, fill="#FFFFFF", outline="#BBF7D0", width=1.8, radius=10)
    b1_lines = [
        ("核心作用：", "把「输入信号」和「输出信号」做减法纠偏"),
        ("为什么左右对称：", "自动抵消温度漂移，把中点死死锁在 VCC/2"),
        ("手算公式（超简单）：", ""),
        ("  • 直流 (C6断开)：", "VOUT = VREF = VCC / 2 = 10.0V"),
        ("  • 交流 (C6导通)：", "整机放大倍数 Av = 1 + R7/R16 = 23倍"),
        ("  • 尾电流估算：", "Itail = (20 - 10.7) / 5.6k ≈ 1.65 mA"),
    ]
    ly = 466
    for k, v in b1_lines:
        c.text(b1x1 + 34, ly, k, size=14, color="#166534" if not k.startswith(" ") else COL_REF, bold=True, anchor="lt")
        if v:
            c.text(b1x1 + 188 if not k.startswith(" ") else b1x1 + 190, ly, v, size=13.5, color=COL_VAL, anchor="lt")
        ly += 36

    # --- Block 2: Q3 VAS === Textbook Single-Transistor CE Amp ---
    b2x1, b2x2 = 580, 1065
    c.arrow(b1x2, 340, b2x1, 340, color=COL_WIRE, width=4)
    c.rect(b2x1, y_top, b2x2, y_bot, fill="#FFFBEB", outline="#F59E0B", width=2.8, radius=14)
    c.rect(b2x1, y_top, b2x2, y_top + 46, fill="#FEF3C7", outline="#F59E0B", width=2.2, radius=12)
    c.text((b2x1+b2x2)/2, y_top + 23, "模块②：Q3 电压放大级 (VAS)", size=18, color="#92400E", bold=True, anchor="cm")

    c.text((b2x1+b2x2)/2, y_top + 74, "等效为：课本最基础的「单管共发射极 (CE)」", size=16, color=COL_REF, bold=True, anchor="cm")
    # Draw simple CE stage
    qx, qy = 815, 340
    # VCC top + Rc (=R8+R9)
    c.line(qx + 18, 250, qx + 18, 270, color=COL_RED, width=3)
    c.text(qx + 18, 244, "VCC (+20V，自举时最高顶到~28V)", size=13, color=COL_RED, bold=True, anchor="cb")
    c.rect(qx + 6, 270, qx + 30, 306, fill="#FFF8F6", outline=COL_SYM, width=2.5, radius=3)
    c.text(qx + 42, 288, "Rc = R8+R9 = 1.36kΩ", size=13.5, color=COL_VAL, bold=True, anchor="lm")
    c.line(qx + 18, 306, qx + 18, qy - 18, color=COL_WIRE, width=3)
    # Q3 circle
    c.circle(qx, qy, 26, fill="#FFFFFF", outline=COL_SYM, width=2.8)
    c.text(qx, qy, "Q3", size=15, color=COL_REF, bold=True, anchor="cm")
    c.line(b2x1 + 30, qy, qx - 26, qy, color=COL_WIRE, width=3)
    # Re (R6=47)
    c.line(qx + 18, qy + 18, qx + 18, 376, color=COL_WIRE, width=3)
    c.rect(qx + 6, 376, qx + 30, 408, fill="#FFF8F6", outline=COL_SYM, width=2.5, radius=3)
    c.text(qx + 42, 392, "Re = R6 = 47Ω → GND", size=13.5, color=COL_VAL, bold=True, anchor="lm")
    c.line(qx + 18, 408, qx + 18, 424, color=COL_BORDER, width=3)
    c.line(qx + 4, 424, qx + 32, 424, color=COL_BORDER, width=3)
    # Output wire
    c.line(qx + 18, 316, b2x2 - 18, 316, color=COL_WIRE, width=3)
    c.text(qx + 42, 336, "输出大幅度电压 (0.3V → 18V)", size=13, color="#B45309", bold=True, anchor="lm")

    c.rect(b2x1 + 20, 448, b2x2 - 20, y_bot - 22, fill="#FFFFFF", outline="#FDE68A", width=1.8, radius=10)
    b2_lines = [
        ("核心作用：", "把前级微弱信号拉成接近 20V 的大摆幅电压"),
        ("为什么加 C7：", "跨接 C-B 极给高频踩刹车，防止整机自激啸叫"),
        ("为什么加 C8：", "自举电容在正半周把上拉点顶超 20V，功率翻倍"),
        ("手算公式（就是单管 CE）：", ""),
        ("  • 静态电流：", "Ivas ≈ (20 - 11.3) / (680+680) ≈ 6.4 mA"),
        ("  • 自身开环增益：", "高达数百倍（靠外环负反馈压到精确 23 倍）"),
    ]
    ly = 466
    for k, v in b2_lines:
        c.text(b2x1 + 34, ly, k, size=14, color="#92400E" if not k.startswith(" ") else COL_REF, bold=True, anchor="lt")
        if v:
            c.text(b2x1 + 178 if not k.startswith(" ") else b2x1 + 185, ly, v, size=13.5, color=COL_VAL, anchor="lt")
        ly += 36

    # --- Block 3: Q4 Vbe Multiplier === Adjustable 2.5V Electronic Battery ---
    b3x1, b3x2 = 1110, 1555
    c.arrow(b2x2, 340, b3x1, 340, color=COL_WIRE, width=4)
    c.rect(b3x1, y_top, b3x2, y_bot, fill="#FEF2F2", outline="#EF4444", width=2.8, radius=14)
    c.rect(b3x1, y_top, b3x2, y_top + 46, fill="#FEE2E2", outline="#EF4444", width=2.2, radius=12)
    c.text((b3x1+b3x2)/2, y_top + 23, "模块③：Q4 偏置电路 (Vbe倍增)", size=18, color="#991B1B", bold=True, anchor="cm")

    c.text((b3x1+b3x2)/2, y_top + 74, "等效为：一颗「可调 2.5V 温控电池」", size=16, color=COL_REF, bold=True, anchor="cm")
    # Draw battery symbol
    bx, by = 1330, 338
    c.line(bx, 260, bx, by - 22, color=COL_WIRE, width=3)
    c.line(bx - 38, by - 22, bx + 38, by - 22, color=COL_RED, width=4.5)  # + plate
    c.line(bx - 20, by - 6, bx + 20, by - 6, color=COL_BORDER, width=6)   # - plate
    c.line(bx - 38, by + 10, bx + 38, by + 10, color=COL_RED, width=4.5)
    c.line(bx - 20, by + 26, bx + 20, by + 26, color=COL_BORDER, width=6)
    c.line(bx, by + 26, bx, 418, color=COL_WIRE, width=3)
    c.text(bx + 54, by - 16, "Vbias ≈ 2.5V", size=16, color=COL_RED, bold=True, anchor="lm")
    c.text(bx + 54, by + 12, "(由 VR2 微调)", size=13.5, color=COL_NOTE, bold=True, anchor="lm")
    c.text(bx - 54, by - 20, "接上臂 Q5(B)", size=13, color=COL_REF, bold=True, anchor="rm")
    c.text(bx - 54, by + 24, "接下臂 Q6(B)", size=13, color=COL_REF, bold=True, anchor="rm")
    c.line(bx, 280, b3x2 - 15, 280, color=COL_WIRE, width=3)
    c.line(bx, 396, b3x2 - 15, 396, color=COL_WIRE, width=3)

    c.rect(b3x1 + 20, 448, b3x2 - 20, y_bot - 22, fill="#FFFFFF", outline="#FECACA", width=1.8, radius=10)
    b3_lines = [
        ("核心作用：", "提前垫高 2.5V 门槛，抵消 4 个 PN 结死区"),
        ("为何要温控：", "贴散热片！大管变热时自动降压，防热失控"),
        ("手算公式（分压比）：", ""),
        ("  • Vbias =", "0.65V × (1 + R10 / (R11 + VR2))"),
        ("  • 例子：", "VR2=140Ω → 0.65×(1+2200/820) ≈ 2.45V"),
        ("  • 结果：", "恰好让末级保持 ~30mA 微导通 (Class-AB)"),
    ]
    ly = 466
    for k, v in b3_lines:
        c.text(b3x1 + 32, ly, k, size=14, color="#991B1B" if not k.startswith(" ") else COL_REF, bold=True, anchor="lt")
        if v:
            c.text(b3x1 + 172 if not k.startswith(" ") else b3x1 + 148, ly, v, size=13.2, color=COL_VAL, anchor="lt")
        ly += 36

    # --- Block 4: Complementary Darlington Output === Push-Pull Emitter Follower ---
    b4x1, b4x2 = 1600, 2150
    c.arrow(b3x2, 280, b4x1, 280, color=COL_WIRE, width=3.5)
    c.arrow(b3x2, 396, b4x1, 396, color=COL_WIRE, width=3.5)
    c.rect(b4x1, y_top, b4x2, y_bot, fill="#FAF5FF", outline="#A855F7", width=2.8, radius=14)
    c.rect(b4x1, y_top, b4x2, y_top + 46, fill="#F3E8FF", outline="#A855F7", width=2.2, radius=12)
    c.text((b4x1+b4x2)/2, y_top + 23, "模块④：Q5/Q7 + Q6/Q8 推挽功率输出级", size=18, color="#6B21A8", bold=True, anchor="cm")

    c.text((b4x1+b4x2)/2, y_top + 74, "等效为：两只超大号「射极跟随器 (CC)」接力推拉", size=16, color=COL_REF, bold=True, anchor="cm")
    # Draw Top Super-NPN + Bottom Super-PNP pushing into C11 + 4ohm speaker
    ox = 1790
    # Top block
    c.rect(ox - 78, 248, ox + 78, 312, fill="#FEE2E2", outline=COL_RED, width=2.5, radius=8)
    c.text(ox, 270, "上臂超大 NPN", size=14, color=COL_RED, bold=True, anchor="cm")
    c.text(ox, 294, "Q5+Q7 (β≈4500)", size=13, color=COL_VAL, bold=True, anchor="cm")
    c.text(ox + 92, 278, "只管正半周「推」", size=13.5, color=COL_RED, bold=True, anchor="lm")
    # Bottom block
    c.rect(ox - 78, 364, ox + 78, 428, fill="#DBEAFE", outline=COL_REF, width=2.5, radius=8)
    c.text(ox, 386, "下臂超大 PNP", size=14, color=COL_REF, bold=True, anchor="cm")
    c.text(ox, 410, "Q6+Q8 (β≈4500)", size=13, color=COL_VAL, bold=True, anchor="cm")
    c.text(ox + 92, 396, "只管负半周「拉」", size=13.5, color=COL_REF, bold=True, anchor="lm")
    # Join to VOUT -> C11 -> Speaker
    c.line(ox, 312, ox, 364, color=COL_WIRE, width=3.5)
    c.line(ox, 338, 1985, 338, color=COL_WIRE, width=3.5)
    # C11
    c.line(1985, 318, 1985, 358, color=COL_SYM, width=4)
    c.line(1998, 318, 1998, 358, color=COL_SYM, width=4)
    c.text(1992, 306, "C11 隔直", size=12.5, color=COL_SYM, bold=True, anchor="cb")
    c.line(1998, 338, 2045, 338, color=COL_WIRE, width=3.5)
    # Speaker box
    c.rect(2045, 310, 2132, 366, fill="#FFFFFF", outline=COL_BORDER, width=2.4, radius=6)
    c.text(2088, 329, "4Ω 喇叭", size=14, color=COL_RED, bold=True, anchor="cm")
    c.text(2088, 350, "2A 大电流", size=12.5, color=COL_NOTE, bold=True, anchor="cm")

    c.rect(b4x1 + 20, 448, b4x2 - 20, y_bot - 22, fill="#FFFFFF", outline="#E9D5FF", width=1.8, radius=10)
    b4_lines = [
        ("核心作用：", "电压放大 = 1 倍（跟着跑），只把电流放大 4500 倍！"),
        ("为什么上下接力：", "平时几乎不耗电，有声音才出大力（效率达 60%）"),
        ("为什么套两级管：", "单管 β≈45 推不动；套 BD139 后轻松推 2A"),
        ("手算最大功率（初中公式）：", ""),
        ("  • 20V 峰值摆幅：", "Vpk ≈ 10V - 2.5V = 7.5V"),
        ("  • 不失真功率：", "P = Vpk² / (2×RL) = 7.5² / 8 ≈ 7.0 W"),
    ]
    ly = 466
    for k, v in b4_lines:
        c.text(b4x1 + 32, ly, k, size=14, color="#6B21A8" if not k.startswith(" ") else COL_REF, bold=True, anchor="lt")
        if v:
            c.text(b4x1 + 178 if not k.startswith(" ") else b4x1 + 188, ly, v, size=13.2, color=COL_VAL, anchor="lt")
        ly += 36

    # Feedback return arrow running cleanly under Blocks 1..4
    y_fb = 755
    c.line(1875, y_bot, 1875, y_fb, color="#7C3AED", width=3.5)
    c.line(1875, y_fb, 260, y_fb, color="#7C3AED", width=3.5)
    c.arrow(260, y_fb, 260, y_bot, color="#7C3AED", width=3.5)
    c.rect(650, y_fb - 22, 1550, y_fb + 22, fill="#F5F3FF", outline="#7C3AED", width=2.2, radius=18)
    c.text(1100, y_fb, "大环路负反馈（R7=22kΩ, R16=1kΩ, C6=47µF）：把前面所有不完美自动纠偏，定死 Av = 23×、VOUT = VCC/2",
           size=14.5, color="#5B21B6", bold=True, anchor="cm")

    # =====================================================================
    # BOTTOM SECTION: 5 Capacitor Roles Visual Guide (Why grounded? Why in series?)
    # =====================================================================
    cy1, cy2 = 810, 1355
    c.rect(48, cy1, W - 48, cy2, fill="#F8FAFC", outline="#64748B", width=2.4, radius=14)
    c.rect(48, cy1, W - 48, cy1 + 48, fill="#1E293B", outline="#1E293B", width=2, radius=10)
    c.text(W / 2, cy1 + 24, "电容口诀「隔直通交」：全图 11 颗电容按功能只分 5 类，看完再也不觉得“接地没用”或“接喇叭绝缘”！",
           size=18, color="#FFFFFF", bold=True, anchor="cm")

    cards = [
        ("① 串联「隔空」耦合", "C3 (4.7µF), C11 (2200µF)", "#FEF2F2", "#DC2626", [
            "● 接在喇叭前不是绝缘吗？",
            "  对 10V 直流确实是「断路」",
            "  (防直流把喇叭音圈烧糊！)",
            "● 但声音是 20~20kHz 交流电，",
            "  C11 对 1kHz 声音阻力仅",
            "  0.072Ω，比铜线还通畅！",
            "● 像一根弹性橡皮膜：水",
            "  流不过去，震动完全传过去。",
        ]),
        ("② 接地「稳压水库」", "C1 (2200µF), C2 (100nF), C5", "#EFF6FF", "#2563EB", [
            "● 看着接地好像白白放着？",
            "  直流进不去，但电源里的",
            "  交流杂波/纹波会被它直接",
            "  「吸进地里」消除底噪！",
            "● 大音量鼓点瞬间需要 2A，",
            "  C1 就像紧贴功放的大水缸，",
            "  瞬间补水防止电压跌落。",
            "● C5 把 VREF 牢牢钉死在 10V。",
        ]),
        ("③ 接地「交直流开关」", "C6 (47µF 负反馈接地)", "#F0FDF4", "#16A34A", [
            "● 全电路最聪明的一颗电容！",
            "● 对直流电：C6 = 断开",
            "  → R16 悬空 → 直流增益=1",
            "  → 自动把 VOUT 锁死在 10V。",
            "● 对音乐交流：C6 = 导通接地",
            "  → R16(1k) 落地分压",
            "  → 交流增益暴增到 23 倍！",
            "● 兼顾「直流极稳 + 交流大声」。",
        ]),
        ("④ 接地「高频吸尘器」", "C4 (1nF), C10+R17 (茹贝尔)", "#FFFBEB", "#D97706", [
            "● 专门清理听不见的超高频！",
            "● C4(1nF) 对人耳声音阻力",
            "  高达 8kΩ+(完全放行)；",
            "  对 1MHz 手机/升压干扰阻力",
            "  仅 159Ω → 直接导入地！",
            "● 喇叭音圈是电感，高频容易",
            "  让功放啸叫；C10+R17 在",
            "  高频接通 10Ω 假负载稳住它。",
        ]),
        ("⑤ 跨接「提压 & 刹车」", "C8 (自举), C7 (米勒), C9", "#FAF5FF", "#9333EA", [
            "● C8 (100µF 自举)：像把充了",
            "  5.5V 的小电池架在输出端上，",
            "  输出升到 18V 时顶部被抬到",
            "  23.5V，让上管彻底吃饱！",
            "● C7 (220pF)：跨接 Q3 C-B，",
            "  给超高频踩刹车，根治自激。",
            "● C9 (100nF)：给偏置搭交流",
            "  高速桥，上下推挽同步驱动。",
        ]),
    ]

    cw = (W - 48*2 - 24*6) / 5
    cx = 48 + 24
    for title, parts, bg, bd, lines in cards:
        c.rect(cx, cy1 + 66, cx + cw, cy2 - 22, fill=bg, outline=bd, width=2.2, radius=10)
        c.text(cx + cw/2, cy1 + 92, title, size=16.5, color=bd, bold=True, anchor="cm")
        c.text(cx + cw/2, cy1 + 118, parts, size=13, color=COL_VAL, bold=True, anchor="cm")
        c.line(cx + 14, cy1 + 134, cx + cw - 14, cy1 + 134, color=bd, width=1.4)
        ty = cy1 + 150
        for ln in lines:
            is_bullet = ln.startswith("●")
            c.text(cx + 14, ty, ln, size=13.5, color=COL_VAL if not is_bullet else "#0F172A",
                   bold=is_bullet, anchor="lt")
            ty += 37
        cx += cw + 24

    c.save("/Users/xlisp/PyPro/audio-equipment/docs/equivalent_blocks.png")
    print("Saved /Users/xlisp/PyPro/audio-equipment/docs/equivalent_blocks.png")


if __name__ == "__main__":
    build()
