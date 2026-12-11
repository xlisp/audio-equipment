#!/usr/bin/env python3
"""
Generate the step-by-step "comic strip" images for docs/learn/.
Each frame adds ONE idea to the previous frame, from the textbook common-emitter amplifier
all the way to the final 8-transistor Class-AB OTL amplifier.

Run:  python3 scripts/generate_learning_comics.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comic_lib import (Comic, INK, WIRE, NEW, NEW_BG, NEW_BD, RED, BLUE, GREEN, PURPLE, GRAY,  # noqa: E402
                       NOTE, NAME, PANEL_BG, PANEL_BD)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "learn", "img")
OUT = os.path.abspath(OUT)


def p(name):
    return os.path.join(OUT, name)


# =============================================================================
# Frame 0: meet the transistor
# =============================================================================
def frame00():
    c = Comic(1500, 980)
    c.header(0, "先认识三极管：三个脚、箭头到底是什么意思",
             "看懂这一格，后面每一格都只是“搭积木”", legend=False)

    # ---- Panel A: NPN
    c.panel(30, 118, 490, 668, "NPN 三极管")
    c.text(260, 162, "（2N5551、BD139、TIP41C 都是这种）", 14, NOTE, False, "ct")
    q = c.bjt(250, 410, "NPN", k=1.9, pins=False)
    bx, by = q["B"]
    cx_, cy_ = q["C"]
    ex, ey = q["E"]
    c.line(bx, by, 80, by)
    c.line(cx_, cy_, cx_, 205)
    c.line(ex, ey, ex, 600)
    c.text(78, 392, "B 基极", 19, BLUE, True, "lb")
    c.text(78, 430, "控制端（输入）", 14, NOTE, True, "lt")
    c.text(cx_ + 14, 214, "C 集电极", 19, INK, True, "lt")
    c.text(ex + 14, 590, "E 发射极", 19, INK, True, "lb")
    c.arrow(100, 470, 160, 470, RED, 3.2)
    c.text(130, 480, "Ib（很小）", 14, RED, True, "ct")
    c.arrow(cx_ + 40, 245, cx_ + 40, 310, RED, 4)
    c.text(cx_ + 52, 278, "Ic = β × Ib（大）", 15, RED, True, "lm")
    c.arrow(ex + 40, 505, ex + 40, 565, RED, 4.6)
    c.text(ex + 52, 535, "Ie = Ib + Ic", 15, RED, True, "lm")
    c.text(260, 622, "导通条件：B 比 E 高约 0.65V", 16, INK, True, "ct")
    c.text(260, 648, "符号箭头朝外 = 电流从 E 流出去", 15, NOTE, True, "ct")

    # ---- Panel B: PNP
    c.panel(510, 118, 970, 668, "PNP 三极管")
    c.text(740, 162, "（2N5401、BD140、TIP42C 都是这种）", 14, NOTE, False, "ct")
    q = c.bjt(730, 410, "PNP", flip=True, k=1.9, pins=False)
    bx, by = q["B"]
    ex, ey = q["E"]
    cx_, cy_ = q["C"]
    c.line(bx, by, 560, by)
    c.line(ex, ey, ex, 205)
    c.line(cx_, cy_, cx_, 600)
    c.text(558, 392, "B 基极", 19, BLUE, True, "lb")
    c.text(558, 430, "控制端（输入）", 14, NOTE, True, "lt")
    c.text(ex + 14, 214, "E 发射极（朝上）", 19, INK, True, "lt")
    c.text(cx_ + 14, 590, "C 集电极（朝下）", 19, INK, True, "lb")
    c.arrow(640, 470, 580, 470, RED, 3.2)
    c.text(610, 480, "Ib 流出", 14, RED, True, "ct")
    c.arrow(ex + 40, 245, ex + 40, 310, RED, 4.6)
    c.text(ex + 52, 278, "Ie 从 E 流进", 15, RED, True, "lm")
    c.arrow(cx_ + 40, 505, cx_ + 40, 565, RED, 4)
    c.text(cx_ + 52, 535, "Ic 从 C 流出", 15, RED, True, "lm")
    c.text(740, 622, "导通条件：B 比 E 低约 0.65V", 16, INK, True, "ct")
    c.text(740, 648, "记忆：PNP = 上下颠倒的 NPN", 15, NOTE, True, "ct")

    # ---- Panel C: faucet analogy
    c.panel(990, 118, 1470, 668, "最好用的比喻：水龙头")
    c.rect(1250, 200, 1310, 600, fill="#DBEAFE", outline=BLUE, w=2.6, r=6)
    c.rect(1250, 392, 1310, 410, fill="#64748B", outline="#334155", w=2, r=2)
    c.arrow(1280, 215, 1280, 375, BLUE, 6, 18)
    c.arrow(1280, 425, 1280, 585, BLUE, 4, 16)
    c.circle(1185, 401, 28, fill="#FFFFFF", outline=INK, w=3)
    c.line(1165, 381, 1205, 421, INK, 3)
    c.line(1165, 421, 1205, 381, INK, 3)
    c.line(1213, 401, 1250, 401, INK, 4)
    c.text(1320, 212, "C：大水从这进", 16, INK, True, "lt")
    c.text(1320, 236, "（来自电源）", 13, NOTE, False, "lt")
    c.text(1320, 588, "E：大水流出", 16, INK, True, "lb")
    c.text(1185, 445, "B：拧阀门", 16, BLUE, True, "ct")
    c.text(1185, 468, "（只需一点点力）", 13, NOTE, False, "ct")
    c.text(1230, 622, "小电流 Ib 控制大电流 Ic，β = Ic ÷ Ib ≈ 50~300", 15, INK, True, "ct")
    c.text(1230, 648, "能量全部来自电源，三极管只是“阀门”", 15, NOTE, True, "ct")

    # ---- three golden rules
    cards = [
        ("① 箭头 ≠ 输出方向", "符号上的箭头只表示电流方向（NPN 朝外、PNP 朝里）。它跟“信号从哪里输出”没有任何关系！"),
        ("② 输出看负载接在哪个脚", "电阻/喇叭接在 C 上 → 输出从 C 取（共射：电压放大、上下颠倒）。负载接在 E 上 → 输出从 E 取（射极跟随：电压不放大、电流放大）。"),
        ("③ 两个 E 连在一起 = 分一碗饭", "差分对的两个 E 接在同一个电流源上，是“共享进水口”，两个管子抢同一份电流——不是两路输出撞车！（第 9 格细讲）"),
    ]
    x = 30
    for t, body in cards:
        c.note(x, 690, x + 470, [body], title=t, title_col=NEW, size=15, fill=NEW_BG, outline=NEW_BD)
        x += 490
    c.save(p("step00_transistor.png"))


# =============================================================================
# Frame 1: the textbook common-emitter amplifier
# =============================================================================
def frame01():
    c = Comic(1500, 900)
    c.header(1, "单管共射放大 —— 就是你会的那张图",
             "输入从 B 进，输出从 C 取；E 接地，输入输出“共用”E，所以叫“共射”", legend=False)

    Y_TOP, Y_BOT = 175, 760
    q = c.bjt(400, 450, "NPN", k=1.25, name="T", val="β = 100", side="r")
    bx, by = q["B"]
    cx_, cy_ = q["C"]
    ex, ey = q["E"]
    # collector side
    c.line(cx_, Y_TOP, 860, Y_TOP)
    c.res_v(cx_, Y_TOP, 330, "Rc", "15kΩ", "l")
    c.line(cx_, 330, cx_, cy_)
    c.dot(cx_, 330)
    c.line(cx_, 330, 600, 330)
    c.circle(600, 330, 6, fill="#FFFFFF", outline=INK, w=2.4)
    c.text(612, 318, "+", 18, INK, True, "lb")
    c.text(600, 360, "输出 uo", 17, RED, True, "ct")
    c.text(600, 384, "（C 点对地的电压）", 13, NOTE, False, "ct")
    # emitter side
    c.line(ex, ey, ex, Y_BOT)
    c.dot(ex, Y_BOT)
    c.gnd(ex, Y_BOT)
    # supply
    c.line(860, Y_TOP, 860, 420)
    c.batt_v(860, 420, 500, "VCC", "l", sub="20V")
    c.line(860, 500, 860, Y_BOT)
    c.line(150, Y_BOT, 860, Y_BOT)
    c.circle(600, Y_BOT, 6, fill="#FFFFFF", outline=INK, w=2.4)
    c.text(612, Y_BOT - 10, "−", 18, INK, True, "lb")
    # input
    c.res_h(150, bx, by, "Rb", "100kΩ", "t")
    c.src_v(150, by, 600, "ui", "l", sub="输入")
    c.batt_v(150, 620, 700, "VBB", "l", sub="1.3V")
    c.line(150, 600, 150, 620)
    c.line(150, 700, 150, Y_BOT)

    c.wave(205, 575, 375, 675, "sine", BLUE, 0.25, "输入 ui：±0.1V（很小）")
    c.arrow(290, 540, 290, 462, BLUE, 2.4, 10)
    c.wave(640, 220, 830, 300, "inv", RED, 0.8, "输出 uo：±1.5V，而且上下颠倒", dc="10V")

    c.note(30, 120, 330, ["Rc 的作用：把“电流变化”变成“电压变化”。",
                          "Ic 变大 → Rc 上压降变大 → C 点电压变低。"],
           size=14, fill="#FFFFFF")
    c.note(440, 580, 600, ["E 接地：输入、输出都以 E（地）为参考 → “共射”"], size=13)

    c.note(900, 120, 1470, [
        ("静态（没有信号，ui = 0）", NAME, True),
        "Ib = (VBB − 0.65V) ÷ Rb = (1.3 − 0.65) ÷ 100k = 6.5µA",
        "Ic = β × Ib = 100 × 6.5µA = 0.65mA",
        "uo = VCC − Ic × Rc = 20 − 0.65mA × 15k ≈ 10V（正好在中间）",
        "",
        ("加上信号 ui = +0.1V", NAME, True),
        "Ib 多了 0.1V ÷ 100k = 1µA",
        "Ic 多了 100 × 1µA = 0.1mA",
        "uo 少了 0.1mA × 15k = 1.5V",
        ("放大倍数 = −1.5 ÷ 0.1 = −15 倍", RED, True),
        ("负号 = 反相：输入往上，输出往下", RED, False),
        "",
        ("一句话记住", NEW, True),
        ("B 是“阀门把手”，C 是“出水口”，Rc 把水流变成水压（电压）。输出从 C 取。", NEW, True),
    ], title="算一算（β = 100）", size=15)
    c.save(p("step01_common_emitter.png"))


# =============================================================================
# Frame 2: why it can't drive a speaker
# =============================================================================
def frame02():
    c = Comic(1500, 900)
    c.header(2, "能直接用它推喇叭吗？—— 两种失败",
             "共射适合做“电压放大”，但它推不动 4Ω 的喇叭", legend=False)

    # Panel A
    c.panel(30, 118, 730, 650, "失败 A：Rc 保持 15kΩ，喇叭挂在输出上")
    q = c.bjt(300, 470, "NPN", k=1.1)
    bx, by = q["B"]
    cx_, cy_ = q["C"]
    ex, ey = q["E"]
    c.rail(cx_, 600, 210, "+20V", RED)
    c.res_v(cx_, 210, 360, "Rc", "15kΩ", "l")
    c.line(cx_, 360, cx_, cy_)
    c.dot(cx_, 380)
    c.line(cx_, 380, 520, 380)
    c.speaker(520, 398, INK, "喇叭", "4Ω")
    c.line(520, 416, 520, 590)
    c.gnd(520, 590)
    c.line(ex, ey, ex, 590)
    c.gnd(ex, 590)
    c.line(bx, by, 150, by)
    c.src_v(150, by, 590, "", "l")
    c.gnd(150, 590)
    c.bigx(630, 275)
    c.note(46, 240, 260, ["15kΩ 推 4Ω：像用细吸管给浴缸放水"], size=14)

    # Panel B
    c.panel(770, 118, 1470, 650, "失败 B：把喇叭直接当 Rc")
    q = c.bjt(1060, 470, "NPN", k=1.1)
    bx, by = q["B"]
    cx_, cy_ = q["C"]
    ex, ey = q["E"]
    c.rail(cx_, 1300, 210, "+20V", RED)
    c.line(cx_, 210, cx_, 282)
    c.line(cx_, 282, cx_ + 22, 282)
    c.speaker(cx_ + 22, 300, NEW, "", "")
    c.text(cx_ + 118, 300, "4Ω 喇叭 = Rc", 15, NEW, True, "lm")
    c.line(cx_ + 22, 318, cx_, 318)
    c.line(cx_, 318, cx_, cy_)
    c.line(ex, ey, ex, 590)
    c.gnd(ex, 590)
    c.line(bx, by, 890, by)
    c.src_v(890, by, 590, "", "l")
    c.gnd(890, 590)
    c.arrow(cx_ - 26, 225, cx_ - 26, 410, RED, 4)
    c.text(cx_ - 34, 330, "一直 2.5A", 15, RED, True, "rm")
    c.bigx(1340, 420)

    c.note(30, 670, 730, [
        "输出电压被喇叭“拉垮”：",
        ("1.5V × 4 ÷ (15000 + 4) ≈ 0.0004V", RED, True),
        "几乎没声音。原因：从 C 看进去，“内阻”就是 Rc = 15kΩ，而喇叭只有 4Ω。",
    ], title="结果：几乎没声音", size=15)
    c.note(770, 670, 1470, [
        "要让 C 点停在 10V 中间，没声音时也得一直流：",
        ("10V ÷ 4Ω = 2.5A", RED, True),
        "管子白白发热 10V × 2.5A = 25W；喇叭里一直灌着 2.5A 直流，音圈会烧；B 还要 25mA，前面也给不起。",
    ], title="结果：发烫 + 烧喇叭", size=15)
    c.save(p("step02_why_not_single.png"))


# =============================================================================
# Frame 3: emitter follower
# =============================================================================
def frame03():
    c = Comic(1500, 900)
    c.header(3, "射极跟随器 —— 换个脚取输出：从 E 取！",
             "同一个三极管，负载从 C 挪到 E，就变成“电压不放大、电流放大”的功率小能手")

    # Panel A
    c.panel(30, 118, 730, 640, "A：负载接在 E 上 —— E 跟着 B 走")
    q = c.bjt(330, 380, "NPN", k=1.2, col=INK)
    bx, by = q["B"]
    cx_, cy_ = q["C"]
    ex, ey = q["E"]
    c.rail(cx_, 560, 190, "+10V", RED)
    c.line(cx_, 190, cx_, cy_)
    c.line(ex, ey, ex, 470)
    c.dot(ex, 470)
    c.line(ex, 470, 560, 470)
    c.text(570, 470, "输出（从 E 取！）", 15, RED, True, "lm")
    c.res_v(ex, 470, 580, "负载", "1kΩ", "r", col=NEW)
    c.rail(ex - 30, ex + 30, 600, "", BLUE)
    c.line(ex, 580, ex, 600)
    c.text(ex + 38, 600, "−10V", 15, BLUE, True, "lm")
    c.line(bx, by, 150, by)
    c.src_v(150, by, 560, "输入", "l")
    c.gnd(150, 560)
    c.wave(60, 200, 250, 290, "sine", BLUE, 0.75, "B 点（输入）")
    c.wave(450, 510, 640, 600, "sine", RED, 0.75, "E 点：一模一样！")

    # Panel B
    c.panel(770, 118, 1470, 640, "B：直接推喇叭 —— 只剩上半截")
    q = c.bjt(1060, 380, "NPN", k=1.2)
    bx, by = q["B"]
    cx_, cy_ = q["C"]
    ex, ey = q["E"]
    c.rail(cx_, 1220, 190, "+10V", RED)
    c.line(cx_, 190, cx_, cy_)
    c.line(ex, ey, ex, 470)
    c.line(ex, 470, 1220, 470)
    c.speaker(1220, 488, NEW)
    c.line(1220, 506, 1220, 570)
    c.gnd(1220, 570)
    c.line(bx, by, 880, by)
    c.src_v(880, by, 560, "输入", "l")
    c.gnd(880, 560)
    c.arrow(ex + 22, 445, 1200, 445, RED, 3)
    c.text(1148, 434, "只能“推”出电流", 14, RED, True, "cb")
    c.wave(790, 200, 980, 290, "sine", BLUE, 0.75, "输入（有正有负）")
    c.wave(1270, 200, 1460, 290, "half", RED, 0.75, "喇叭上：下半截没了")
    c.bigx(1420, 380, 26)

    c.note(30, 660, 730, [
        "E 永远比 B 低 0.65V：B = 5V → E = 4.35V；B = 6V → E = 5.35V。B 动 1V，E 也动 1V → 电压放大 = 1 倍。",
        ("但电流放大 β 倍：负载要 100mA，B 只要 1mA。而且输出内阻很小，推得动小电阻。", RED, True),
    ], title="射极跟随器（共集电极）：电压“跟随”，电流放大", size=15)
    c.note(770, 660, 1470, [
        "NPN 的电流只能从 E 流出去（“推”）。输入变负时 NPN 关掉，没人把喇叭往下“拉”，下半周全丢了。",
        ("→ 需要再找一个“只会拉”的管子负责下半周：PNP！", NEW, True),
    ], title="新问题：一个 NPN 只会推，不会拉", size=15)
    c.save(p("step03_emitter_follower.png"))


# =============================================================================
# Frame 4: push-pull
# =============================================================================
def frame04():
    c = Comic(1500, 900)
    c.header(4, "推挽 —— 上面 NPN 推，下面 PNP 拉",
             "两个射极跟随器上下对称，各管半个波；这就是“上下对称”的来历")

    Y_P, Y_N, Y_O = 175, 780, 470
    qa = c.bjt(500, 360, "NPN", k=1.15, name="上管", val="NPN", side="r")
    qb = c.bjt(500, 580, "PNP", flip=True, k=1.15, col=NEW, name="下管（新）", val="PNP", side="r")
    c.rail(300, 800, Y_P, "+10V", RED)
    c.rail(300, 800, Y_N, "−10V", BLUE)
    c.line(qa["C"][0], qa["C"][1], qa["C"][0], Y_P)
    c.line(qb["C"][0], qb["C"][1], qb["C"][0], Y_N)
    xo = qa["E"][0]
    c.line(xo, qa["E"][1], xo, Y_O)
    c.line(xo, qb["E"][1], xo, Y_O)
    c.dot(xo, Y_O)
    c.path([qa["B"], (380, 360), (380, 580), qb["B"]])
    c.dot(380, Y_O)
    c.line(200, Y_O, 380, Y_O)
    c.src_v(200, Y_O, 660, "输入", "l")
    c.gnd(200, 660)
    c.line(xo, Y_O, 720, Y_O)
    c.speaker(720, Y_O + 18)
    c.line(720, Y_O + 36, 720, 600)
    c.gnd(720, 600)

    c.arrow(xo + 36, 200, xo + 36, 300, RED, 4)
    c.text(xo + 46, 250, "正半周：上管“推”", 15, RED, True, "lm")
    c.arrow(xo + 30, Y_O - 14, 700, Y_O - 14, RED, 3)
    c.arrow(700, Y_O + 52, xo + 30, Y_O + 52, BLUE, 3)
    c.arrow(xo + 36, 650, xo + 36, 755, BLUE, 4)
    c.text(xo + 46, 700, "负半周：下管“拉”", 15, BLUE, True, "lm")
    c.note(555, 388, 725, ["两个 E 汇合 = 输出点"], size=13)

    c.wave(40, 190, 250, 300, "sine", BLUE, 0.8, "输入 ±7V")
    c.wave(790, 570, 1000, 690, "xover", RED, 0.8, "输出：中间断一截！")

    c.note(1030, 118, 1470, [
        "正半周：上管 NPN 导通，电流从 +10V 推进喇叭；下管关着休息。",
        "负半周：下管 PNP 导通，电流从喇叭拉到 −10V；上管关着休息。",
        ("没声音时两管都关着 → 几乎不耗电，效率最高约 78%（单管甲类最多 25%）。", GREEN, True),
        "",
        ("PNP 为什么倒着画？", NAME, True),
        "PNP 的 E 要接在比 B 高的地方，电流从 E 流进、C 流出；它放在下面时 E 朝上接输出、C 朝下接 −10V，刚好和上管镜像。",
    ], title="上下对称的意义", size=15)
    c.note(1030, 520, 1470, [
        "三极管要 B-E 差 0.65V 才导通。输入在 −0.65V ~ +0.65V 之间时，两个管子都没开 → 输出为 0，波形中间断一截。",
        ("小音量时声音沙哑、发毛。", RED, True),
    ], title="新问题：交越失真", title_col=RED, size=15)
    c.save(p("step04_push_pull.png"))


# =============================================================================
# Frame 5: bias battery -> Q4
# =============================================================================
def frame05():
    c = Comic(1500, 960)
    c.header(5, "加一颗“偏置电池”消除交越失真 → 它就是 Q4",
             "让两个管子提前“半开着”待命，一有信号马上接手")

    Y_P, Y_N, Y_O = 175, 780, 470
    c.panel(30, 118, 760, 820, None)
    qa = c.bjt(480, 360, "NPN", k=1.15, name="上管", val="", side="r")
    qb = c.bjt(480, 580, "PNP", flip=True, k=1.15, name="下管", val="", side="r")
    c.rail(300, 720, Y_P, "+10V", RED)
    c.rail(300, 720, Y_N, "−10V", BLUE)
    c.line(qa["C"][0], qa["C"][1], qa["C"][0], Y_P)
    c.line(qb["C"][0], qb["C"][1], qb["C"][0], Y_N)
    xo = qa["E"][0]
    c.line(xo, qa["E"][1], xo, Y_O)
    c.line(xo, qb["E"][1], xo, Y_O)
    c.dot(xo, Y_O)
    c.path([qa["B"], (340, 360), (340, 385)])
    c.batt_v(340, 385, 445, "0.65V", "l", col=NEW)
    c.line(340, 445, 340, 495)
    c.dot(340, Y_O)
    c.batt_v(340, 495, 555, "0.65V", "l", col=NEW)
    c.path([(340, 555), (340, 580), qb["B"]])
    c.line(170, Y_O, 340, Y_O)
    c.src_v(170, Y_O, 660, "输入", "l")
    c.gnd(170, 660)
    c.line(xo, Y_O, 640, Y_O)
    c.speaker(640, Y_O + 18)
    c.line(640, Y_O + 36, 640, 600)
    c.gnd(640, 600)
    c.wave(530, 646, 740, 754, "sine", RED, 0.8, "输出：完整、无缺口")
    c.tick(726, 588)
    c.text(345, 330, "上管 B = 输入 + 0.65V", 14, NEW, True, "lb")
    c.text(345, 612, "下管 B = 输入 − 0.65V", 14, NEW, True, "lt")
    c.note(40, 830, 750, [
        "两管都“半开着”，平时只流约 30mA 小电流待命，一有信号立刻接手 → 叫“甲乙类（Class AB）”。",
    ], size=15, fill=NEW_BG, outline=NEW_BD)

    # Panel B: Q4 vbe multiplier
    c.panel(790, 118, 1470, 940, "真电路里，这颗电池用 Q4 做")
    q4 = c.bjt(1000, 420, "NPN", mirror=True, k=1.3, col=NEW, name="", val="")
    c.text(930, 410, "Q4", 18, NEW, True, "rm")
    c.text(930, 434, "BD139", 14, INK, True, "rm")
    tx, ty = q4["C"][0], 290
    bxx = 1130
    c.line(q4["C"][0], q4["C"][1], tx, ty)
    c.line(q4["E"][0], q4["E"][1], tx, 560)
    c.line(tx, ty, bxx, ty)
    c.dot(tx, ty)
    c.line(tx, 560, bxx, 560)
    c.dot(tx, 560)
    c.res_v(bxx, ty, 420, "R10", "2.2kΩ", "r", col=NEW)
    c.dot(bxx, 420)
    c.line(q4["B"][0], 420, bxx, 420)
    c.res_v(bxx, 420, 560, "R11 + VR2", "680Ω + 可调", "r", col=NEW)
    c.line(tx, ty, tx, 240)
    c.text(tx, 232, "接上管 B", 14, NAME, True, "cb")
    c.line(tx, 560, tx, 610)
    c.text(tx, 618, "接下管 B", 14, NAME, True, "ct")
    c.text(1255, 425, "≡", 46, INK, True, "cm")
    c.batt_v(1335, 380, 470, "可调电池", "r", col=NEW)
    c.note(805, 660, 1455, [
        "① Q4 的 B-E 两脚永远约 0.65V。",
        "② 所以下面电阻上的电流 I = 0.65V ÷ (R11 + VR2)。",
        "③ 同一个电流也流过 R10，再多出 I × R10 的电压。",
        ("④ 总电压 = 0.65V × (1 + R10 ÷ (R11+VR2))", NEW, True),
        "⑤ 拧 VR2 = 拧电池电压。Q4 贴在散热片上：大管热了 → Q4 跟着热 → 电压自动降低 → 防热失控。",
    ], size=14)
    c.save(p("step05_bias_q4.png"))


# =============================================================================
# Frame 6: Darlington drivers Q5/Q6
# =============================================================================
def frame06():
    c = Comic(1500, 900)
    c.header(6, "大管 β 太小 → 前面再串一级小管（达林顿）：Q5、Q6",
             "原来的上管/下管换成大功率 TIP41C/TIP42C（Q7/Q8），前面加 BD139/BD140 帮它“放大电流”")

    YP, YN, YO = 140, 820, 475
    c.rail(380, 760, YP, "+10V", RED)
    c.rail(380, 760, YN, "−10V", BLUE)
    q5 = c.bjt(420, 300, "NPN", col=NEW)
    q7 = c.bjt(640, 370, "NPN", name="Q7", val="TIP41C 大管", side="r")
    q6 = c.bjt(420, 650, "PNP", flip=True, col=NEW)
    q8 = c.bjt(640, 580, "PNP", flip=True, name="Q8", val="TIP42C 大管", side="r")
    c.text(398, 254, "Q5", 17, NEW, True, "rm")
    c.text(398, 232, "BD139", 13, INK, True, "rm")
    c.text(398, 702, "Q6", 17, NEW, True, "rm")
    c.text(398, 724, "BD140", 13, INK, True, "rm")
    for q in (q5, q7):
        c.line(q["C"][0], q["C"][1], q["C"][0], YP)
    for q in (q6, q8):
        c.line(q["C"][0], q["C"][1], q["C"][0], YN)
    xd, xp = q5["E"][0], q7["E"][0]
    c.line(xd, q5["E"][1], xd, 370)
    c.dot(xd, 370)
    c.line(xd, 370, q7["B"][0], 370)
    c.res_v(xd, 370, YO, "R12", "220Ω", "l", col=NEW, body=40)
    c.line(xd, q6["E"][1], xd, 580)
    c.dot(xd, 580)
    c.line(xd, 580, q8["B"][0], 580)
    c.res_v(xd, YO, 580, "R13", "220Ω", "l", col=NEW, body=40)
    c.res_v(xp, q7["E"][1], YO, "R14", "0.33Ω", "r", col=NEW, body=36)
    c.res_v(xp, YO, q8["E"][1], "R15", "0.33Ω", "r", col=NEW, body=36)
    c.line(xd, YO, 790, YO)
    c.dot(xd, YO)
    c.dot(xp, YO)
    c.speaker(790, YO + 18)
    c.line(790, YO + 36, 790, 600)
    c.gnd(790, 600)
    # bias stack
    c.path([q5["B"], (300, 300), (300, 360)])
    c.batt_v(300, 360, 425, "1.25V", "l")
    c.line(300, 425, 300, 525)
    c.dot(300, YO)
    c.batt_v(300, 525, 590, "1.25V", "l")
    c.path([(300, 590), (300, 650), q6["B"]])
    c.line(150, YO, 300, YO)
    c.src_v(150, YO, 700, "输入", "l")
    c.gnd(150, 700)
    c.note(40, 760, 360, ["两颗合计 2.5V（真电路里 = Q4）"], size=14)
    c.rect(355, 224, 768, 434, outline=PURPLE, w=2, r=12, dash=True)
    c.rect(355, 518, 768, 728, outline=PURPLE, w=2, r=12, dash=True)
    c.text(764, 214, "上臂：Q5 + Q7 = 一只“超级 NPN”", 15, PURPLE, True, "rb")
    c.text(764, 738, "下臂：Q6 + Q8 = 一只“超级 PNP”", 15, PURPLE, True, "rt")

    c.note(920, 118, 1470, [
        "喇叭峰值电流约 1.9A，TIP41C 的 β 只有约 45：",
        ("大管 B 要 1.9A ÷ 45 ≈ 42mA —— 前面小管给不起！", RED, True),
        "前面串一只 BD139（β ≈ 100）：",
        ("42mA ÷ 100 = 0.42mA —— 轻松！", GREEN, True),
        "合起来 β ≈ 100 × 45 = 4500，这就叫“达林顿（复合管）”。",
    ], title="为什么要两级接力？", size=15)
    c.note(920, 450, 1470, [
        ("R14 / R15（0.33Ω 水泥电阻）", NEW, True),
        "大管电流变大 → 电阻压降变大 → 自动把电流压回去（防热失控）。还能当“电流表”：两端 20mV ÷ 0.66Ω ≈ 30mA。",
        ("R12 / R13（220Ω）", NEW, True),
        "给大管 B 留一条放电路，关得更快更干净。",
        ("PN 结变成 4 个（Q5、Q7、Q6、Q8）", NAME, True),
        "所以偏置电池要 4 × 0.62 ≈ 2.5V（上一格是 1.3V）。",
    ], size=15)
    c.save(p("step06_darlington.png"))


# =============================================================================
# Frame 7: single supply + C11
# =============================================================================
def frame07():
    c = Comic(1500, 900)
    c.header(7, "USB 只有一个 20V 电源 → 整体抬高 10V，加 C11 隔直",
             "这叫 OTL（无输出变压器）单电源功放；把第 4~6 格打包成一个“输出级”方块")

    c.panel(30, 118, 720, 640, "之前：±10V 正负两个电源")
    c.block(250, 300, 450, 560, [("输出级", 20, INK, True), ("第 4~6 格", 15, NOTE, False),
                                 ("Q5 Q6 Q7 Q8", 15, NOTE, False), ("电压跟随 · 电流×4500", 14, NOTE, False)])
    c.rail(300, 400, 210, "+10V", RED)
    c.line(350, 210, 350, 300)
    c.rail(300, 400, 610, "−10V", BLUE)
    c.line(350, 560, 350, 610)
    c.line(120, 430, 250, 430)
    c.src_v(120, 430, 560, "输入", "l")
    c.gnd(120, 560)
    c.line(450, 430, 560, 430)
    c.speaker(560, 448)
    c.line(560, 466, 560, 560)
    c.gnd(560, 560)
    c.wave(470, 200, 690, 290, "sine", RED, 0.75, "输出：以 0V 为中心", dc="0V")

    c.panel(770, 118, 1470, 640, "现在：只有一个 +20V")
    c.block(940, 300, 1140, 560, [("输出级", 20, INK, True), ("第 4~6 格", 15, NOTE, False),
                                  ("Q5 Q6 Q7 Q8", 15, NOTE, False), ("电压跟随 · 电流×4500", 14, NOTE, False)])
    c.rail(990, 1090, 210, "+20V", RED)
    c.line(1040, 210, 1040, 300)
    c.line(1040, 560, 1040, 600)
    c.gnd(1040, 600)
    c.line(860, 430, 940, 430)
    c.src_v(860, 430, 560, "10V", "l", sub="+信号")
    c.gnd(860, 560)
    c.line(1140, 430, 1200, 430)
    c.dot(1200, 430)
    c.text(1200, 452, "VOUT", 14, NAME, True, "ct")
    c.cap_h(1200, 1300, 430, "C11", "2200µF", "t", col=NEW, pol=True)
    c.line(1300, 430, 1340, 430)
    c.speaker(1340, 448)
    c.line(1340, 466, 1340, 535)
    c.line(1340, 535, 1230, 535)
    c.gnd(1230, 535)
    c.wave(1210, 200, 1435, 285, "sine", RED, 0.6, "VOUT：以 10V 为中心", dc="10V")
    c.wave(1265, 560, 1455, 626, "sine", RED, 0.75, "", dc="0V")
    c.text(1360, 548, "喇叭上：回到 0V 中心", 13, INK, True, "cb")

    c.note(30, 660, 720, [
        "把电源整体往上平移 10V：+10V → +20V，−10V → 0V（地）。",
        "输出级的“中点”就从 0V 变成了 10V；输入也要以 10V 为中心。",
        ("中点 10V = 20V 的一半，上下各有 10V 空间可以摆动，波形最大不削顶。", GREEN, True),
    ], title="平移的想法", size=15)
    c.note(770, 660, 1470, [
        "电容就像水管里的弹性橡皮膜：10V 直流过不去（保护喇叭）；声音是来回震动的交流，膜一推一拉就传过去了。",
        ("1kHz 时 C11 的“阻力”只有 0.07Ω，比导线还顺。没有 C11：10V ÷ 4Ω = 2.5A 直流灌进喇叭 → 烧！", RED, True),
    ], title="C11：喇叭前为什么“隔空”串一个电容？", size=15)
    c.save(p("step07_single_supply.png"))


# =============================================================================
# Frame 8: add Q3 common-emitter voltage amplifier
# =============================================================================
def frame08():
    c = Comic(1500, 950)
    c.header(8, "在前面放一个共射放大 Q3 —— 你会的第 1 格又回来了",
             "Q3 负责把小电压放大成大电压，输出级负责出大电流")

    YP, YG = 140, 840
    X = 330
    c.rail(X, 640, YP, "+20V", RED)
    c.res_v(X, YP, 400, "R8 + R9", "680Ω + 680Ω", "l", col=NEW, body=60)
    c.text(X - 26, 320, "= 第1格的 Rc", 14, NEW, True, "rm")
    c.line(X, 400, X, 430)
    c.dot(X, 430)
    c.text(X + 12, 424, "c4", 13, NOTE, True, "lb")
    c.batt_v(X, 450, 540, "Q4 电池", "l", sub="2.5V")
    c.line(X, 430, X, 450)
    c.line(X, 540, X, 580)
    c.dot(X, 580)
    c.text(X + 12, 574, "c3", 13, NOTE, True, "lb")
    q3 = c.bjt(X - 16, 640, "NPN", col=NEW)
    c.text(X - 70, 600, "Q3", 18, NEW, True, "rm")
    c.text(X - 70, 622, "2N5551", 14, INK, True, "rm")
    c.line(X, 580, X, q3["C"][1])
    c.res_v(X, q3["E"][1], 790, "R6", "47Ω", "r", col=NEW)
    c.line(X, 790, X, YG)
    c.line(110, YG, 900, YG)
    c.gnd(560, YG)
    c.line(q3["B"][0], 640, 130, 640)
    c.src_v(130, 640, YG, "0.95V", "l", sub="+小信号", col=NEW)

    c.block(470, 390, 670, 620, [("输出级", 20, INK, True), ("Q5~Q8", 15, NOTE, False),
                                 ("电压：跟着走", 14, NOTE, False), ("电流：×4500", 14, NOTE, False)])
    c.line(X, 430, 470, 430)
    c.line(X, 580, 470, 580)
    c.line(570, YP, 570, 390)
    c.line(570, 620, 570, YG)
    c.line(670, 505, 740, 505)
    c.dot(740, 505)
    c.text(740, 527, "VOUT", 14, NAME, True, "ct")
    c.cap_h(740, 820, 505, "C11", "", "t", pol=True)
    c.speaker(820, 523)
    c.line(820, 541, 820, YG)

    c.arrow(392, 170, 392, 770, RED, 2.6, 12)
    c.text(400, 170, "静态电流", 13, RED, True, "lt")
    c.text(400, 190, "6.4mA ↓", 13, RED, True, "lt")
    c.wave(40, 420, 210, 500, "sine", BLUE, 0.22, "Q3 基极：小信号", dc="0.95V")
    c.arrow(155, 504, 185, 628, BLUE, 2.2, 10)
    c.wave(700, 300, 900, 390, "inv", RED, 0.8, "VOUT：大信号（倒相）", dc="10V")

    c.note(940, 118, 1470, [
        "VCC → R8+R9 → c4 → Q4 → c3 → Q3 → R6 → 地，这一串就是第 1 格的共射放大：",
        ("R8+R9 就是 Rc，只是 Rc 和 Q3 之间多串了一颗 Q4 电池。", NEW, True),
        "输出级的两个 B 夹在电池两头，跟着 c4/c3 的电压走 → VOUT 跟着 Q3 的 C 点走。",
        "",
        ("算一算", NAME, True),
        "c4 ≈ VOUT + 2 × 0.65 ≈ 11.3V",
        "I = (20 − 11.3) ÷ (680 + 680) ≈ 6.4mA",
        "Q3 基极 = 0.65 + 6.4mA × 47Ω ≈ 0.95V",
    ], title="对比第 1 格", size=15)
    c.note(940, 560, 1470, [
        "中点 10V 全靠 Q3 基极“正好 0.95V”来维持：",
        "· 基极偏 0.1V → 中点偏约 2.7V",
        "· 温度升 25°C，0.65V 变成 0.60V → 中点漂 1.3V",
        "· 换一只 β 不同的管子 → 中点又变",
        ("→ 需要“自动纠偏”：一直比较输出和目标，偏了就拉回来。", NEW, True),
    ], title="致命问题：中点稳不住", title_col=RED, size=15)
    c.save(p("step08_add_q3.png"))


# =============================================================================
# Frame 9: differential pair alone
# =============================================================================
def bars(c, x, y, i1, i2, title, sub):
    c.rect(x, y, x + 200, y + 190, fill="#FFFFFF", outline=PANEL_BD, w=1.6, r=10)
    c.text(x + 100, y + 12, title, 15, INK, True, "ct")
    base = y + 158
    scale = 54
    c.rect(x + 45, base - i1 * scale, x + 85, base, fill="#FDBA74", outline=NEW, w=2, r=3)
    c.rect(x + 115, base - i2 * scale, x + 155, base, fill="#BFDBFE", outline=BLUE, w=2, r=3)
    c.text(x + 65, base + 6, "Q1", 13, NEW, True, "ct")
    c.text(x + 135, base + 6, "Q2", 13, BLUE, True, "ct")
    c.text(x + 100, y + 36, sub, 12, NOTE, False, "ct")


def frame09():
    c = Comic(1500, 960)
    c.header(9, "差分对 Q1 + Q2 —— 两个 E 连在一起，是“分一碗饭”",
             "专门解答：为什么两个 E 接在一起？Q2 的 C 为什么接地？输出到底在哪？")

    YP, YG = 150, 760
    c.panel(30, 118, 760, 940, None)
    c.rail(250, 560, YP, "+20V", RED)
    c.res_v(400, YP, 300, "R4", "5.6kΩ", "l", col=NEW)
    c.line(400, 300, 400, 320)
    c.dot(400, 320)
    q1 = c.bjt(300, 430, "PNP", flip=True, k=1.2, col=NEW)
    q2 = c.bjt(500, 430, "PNP", flip=True, mirror=True, k=1.2, col=NEW)
    c.text(268, 470, "Q1", 18, NEW, True, "rm")
    c.text(268, 492, "2N5401", 13, INK, True, "rm")
    c.text(532, 470, "Q2", 18, NEW, True, "lm")
    c.text(532, 492, "2N5401", 13, INK, True, "lm")
    e1, e2 = q1["E"], q2["E"]
    c.path([(e1[0], e1[1]), (e1[0], 320), (e2[0], 320), (e2[0], e2[1])])
    c.text(400, 340, "两个 E 的汇合点", 13, NOTE, True, "ct")
    c1, c2 = q1["C"], q2["C"]
    c.line(c1[0], c1[1], c1[0], 580)
    c.dot(c1[0], 580)
    c.res_v(c1[0], 580, 710, "R5", "1.5kΩ", "l", col=NEW)
    c.line(c1[0], 710, c1[0], YG)
    c.gnd(c1[0], YG)
    c.line(c2[0], c2[1], c2[0], YG)
    c.gnd(c2[0], YG)
    c.hop_h(c1[0], 690, 580, [c2[0]])
    c.arrow(650, 580, 700, 580, NEW, 3)
    c.text(705, 568, "Q1 的输出", 14, NEW, True, "rb")
    c.text(705, 596, "→ 送给 Q3", 14, NEW, True, "rt")
    c.line(q1["B"][0], 430, 110, 430)
    c.text(110, 418, "B1：+ 输入", 15, NEW, True, "lb")
    c.text(110, 442, "（目标值）", 13, NOTE, False, "lt")
    c.line(q2["B"][0], 430, 690, 430)
    c.text(690, 418, "B2：− 输入", 15, BLUE, True, "rb")
    c.text(690, 442, "（实际值）", 13, NOTE, False, "rt")
    c.arrow(422, 170, 422, 290, RED, 4)
    c.text(432, 230, "一碗饭 1.65mA", 14, RED, True, "lm")
    c.arrow(390, 328, 335, 328, RED, 3, 10)
    c.arrow(410, 328, 465, 328, RED, 3, 10)
    c.arrow(c1[0] + 18, 500, c1[0] + 18, 560, RED, 3)
    c.text(c1[0] + 26, 530, "I1 ≈ 0.7mA", 13, RED, True, "lm")
    c.arrow(c2[0] - 18, 500, c2[0] - 18, 700, RED, 3)
    c.text(c2[0] - 26, 640, "I2 ≈ 0.9mA", 13, RED, True, "rm")
    c.text(c2[0] + 14, 730, "Q2 的 C 直接接地：", 13, BLUE, True, "lb")
    c.text(c2[0] + 14, 752, "它只负责“比较”，", 13, BLUE, True, "lb")
    c.text(c2[0] + 14, 774, "输出不要了", 13, BLUE, True, "lb")
    c.note(45, 800, 745, [
        ("两个 E 连在一起 ≠ 两路输出撞车！", RED, True),
        "E 在这里是“进水口”：R4 从 +20V 送来一碗固定的 1.65mA，Q1 和 Q2 分着吃。I1 + I2 永远 = 1.65mA。",
    ], size=15, fill=NEW_BG, outline=NEW_BD)

    # right: seesaw rules
    c.text(1115, 130, "跷跷板规则（PNP：B 越低，开得越大）", 19, INK, True, "ct")
    bars(c, 795, 165, 1.0, 1.0, "B1 = B2", "各分一半")
    bars(c, 1015, 165, 1.6, 0.4, "B1 比 B2 低", "Q1 多吃，Q2 少吃")
    bars(c, 1235, 165, 0.4, 1.6, "B1 比 B2 高", "Q1 少吃，Q2 多吃")
    c.note(795, 380, 1470, [
        ("Q1 分到多少电流，只看 B1 和 B2 谁高谁低（差值）", NEW, True),
        "→ 它天生就是一个“减法器 / 比较器”。",
        "天热时两只管子一起变，差值不变 → 温度漂移互相抵消。",
        "",
        ("Q1 其实就是一个“倒过来的共射放大”", NAME, True),
        "输入：B1（相对 E）。输出：C 的电流流过 R5 变成电压 —— R5 就是它的“Rc”，只是 PNP 倒着放，所以 R5 接到地。",
        "",
        ("为什么用 PNP、E 画在上面？", NAME, True),
        "B1 坐在 10V 左右，PNP 的 E 要比 B 高 0.65V，所以 E 经 R4 接到 +20V，电流从上往下流。",
    ], size=15)
    c.save(p("step09_diff_pair.png"))


# =============================================================================
# Frame 10: closing the loop (negative feedback)
# =============================================================================
def frame10():
    c = Comic(1600, 1000)
    c.header(10, "把差分对接到 Q3 前面，再用 R7 把输出拉回 B2 —— 自动纠偏",
             "负反馈：差分对一直比较“目标 10V”和“实际 VOUT”，偏了就自动拉回来")

    YP, YG = 135, 900
    c.rail(200, 820, YP, "+20V", RED)
    c.line(100, YG, 1100, YG)
    c.gnd(700, YG)
    # diff pair
    c.res_v(360, YP, 300, "R4", "5.6kΩ", "r")
    c.line(360, 300, 360, 320)
    c.dot(360, 320)
    q1 = c.bjt(270, 430, "PNP", flip=True, k=1.1)
    q2 = c.bjt(450, 430, "PNP", flip=True, mirror=True, k=1.1)
    c.text(236, 470, "Q1", 17, NAME, True, "rm")
    c.text(484, 470, "Q2", 17, NAME, True, "lm")
    c.path([q1["E"], (q1["E"][0], 320), (q2["E"][0], 320), q2["E"]])
    # B1 reference
    c.path([q1["B"], (130, 430), (130, 470)])
    c.batt_v(130, 470, 560, "目标", "l", sub="10V")
    c.line(130, 560, 130, YG)
    # Q1 collector -> R5, -> Q3
    x1c, x2c = q1["C"][0], q2["C"][0]
    c.line(x1c, q1["C"][1], x1c, 640)
    c.dot(x1c, 640)
    c.res_v(x1c, 640, 800, "R5", "1.5kΩ", "l")
    c.line(x1c, 800, x1c, YG)
    c.line(x2c, q2["C"][1], x2c, YG)
    XF = 530
    c.hop_h(x1c, 560, 640, [x2c, XF])
    # Q3 + R6
    q3 = c.bjt(600, 640, "NPN")
    c.text(660, 680, "Q3", 17, NAME, True, "lm")
    X3 = q3["C"][0]
    c.res_v(X3, q3["E"][1], 800, "R6", "47Ω", "r")
    c.line(X3, 800, X3, YG)
    c.line(X3, q3["C"][1], X3, 560)
    c.dot(X3, 560)
    c.batt_v(X3, 470, 540, "Q4", "r", sub="2.5V")
    c.line(X3, 540, X3, 560)
    c.line(X3, 440, X3, 470)
    c.dot(X3, 440)
    c.res_v(X3, YP, 420, "R8+R9", "1.36kΩ", "l")
    c.line(X3, 420, X3, 440)
    # output block
    c.block(720, 400, 880, 600, [("输出级", 19, INK, True), ("Q5~Q8", 14, NOTE, False)])
    c.line(X3, 440, 720, 440)
    c.line(X3, 560, 720, 560)
    c.line(800, YP, 800, 400)
    c.line(800, 600, 800, YG)
    c.line(880, 500, 960, 500)
    c.dot(960, 500)
    c.text(946, 524, "VOUT", 15, NAME, True, "rt")
    c.cap_h(960, 1030, 500, "C11", "", "t", pol=True)
    c.speaker(1030, 518, sub="")
    c.line(1030, 536, 1030, YG)
    # feedback R7
    YF = 840
    c.line(960, 500, 960, YF)
    c.hop_h(780, 960, YF, [800], col=NEW, w=3)
    c.res_h(650, 780, YF, "R7", "22kΩ", "b", col=NEW)
    c.hop_h(XF, 650, YF, [X3], col=NEW, w=3)
    c.line(XF, YF, XF, 430, NEW, 3)
    c.line(XF, 430, q2["B"][0], 430, NEW, 3)
    c.dot(XF, 430, NEW)
    c.text(XF + 8, 410, "B2", 15, NEW, True, "lb")
    c.text(875, 862, "反馈线：把 VOUT 送回 B2", 14, NEW, True, "ct")

    # numbered chain badges
    c.badge(990, 545, "1")
    c.badge(555, 470, "2")
    c.badge(492, 380, "3")
    c.badge(228, 380, "4")
    c.badge(x1c + 24, 720, "5")
    c.badge(560, 700, "6")
    c.badge(800, 375, "7")

    c.note(1120, 118, 1580, [
        ("假如 VOUT 跑高了（比如 10.5V）：", RED, True),
        "① VOUT 偏高",
        "② 经 R7，B2 跟着变高",
        "③ PNP 规则：B2 高 → Q2 少吃电流",
        "④ 一碗饭固定 → Q1 多吃电流",
        "⑤ R5 上电压升高 → Q3 的 B 升高",
        "⑥ Q3 开大，把 c3/c4 往下拉",
        ("⑦ 输出级跟着往下 → VOUT 回到 10V", GREEN, True),
        "",
        "跑低了也一样被拉回来。结果：VOUT 被死死锁在 B1 = 10V。",
    ], title="自动纠偏 7 步（看图上的红圈）", size=15)
    c.note(1120, 580, 1580, [
        "B1 升高 → Q1 少吃 → Q3 关小 → c3/c4 升高 → VOUT 升高。",
        ("输入往上，输出也往上（同相）。", NAME, True),
        "",
        "Q1 的输出（C）→ Q3 的输入（B）→ Q3 的输出（C）→ 输出级 → VOUT → R7 → Q2 的 B。转一圈，形成闭环。",
    ], title="信号怎么走？", size=15)
    c.save(p("step10_feedback_loop.png"))


# =============================================================================
# Frame 11: set gain with R16 + C6, input network
# =============================================================================
def frame11():
    c = Comic(1500, 980)
    c.header(11, "加 R16 + C6：直流放大 1 倍（稳），交流放大 23 倍（响）",
             "再给 B1 配上 VREF、R3、C3：中点从 R1/R2 分压得到，声音从 C3 进来")

    c.panel(30, 118, 740, 960, "反馈网络：B2 这一侧")
    X = 330
    c.text(X, 188, "来自 VOUT", 15, NAME, True, "cb")
    c.res_v(X, 200, 380, "R7", "22kΩ", "r")
    c.line(X, 380, X, 410)
    c.dot(X, 410)
    q2 = c.bjt(X - 100, 410, "PNP", flip=True, mirror=True, k=1.0)
    c.line(q2["B"][0], 410, X, 410)
    c.line(q2["E"][0], q2["E"][1], q2["E"][0], 330)
    c.text(q2["E"][0], 322, "接 R4（尾电流）", 13, NOTE, True, "cb")
    c.line(q2["C"][0], q2["C"][1], q2["C"][0], 500)
    c.gnd(q2["C"][0], 500)
    c.text(q2["E"][0] - 40, 410, "Q2", 17, NAME, True, "rm")
    c.text(X + 12, 398, "B2", 15, BLUE, True, "lb")
    c.res_v(X, 410, 560, "R16", "1kΩ", "r", col=NEW)
    c.cap_v(X, 560, 690, "C6", "47µF", "r", col=NEW, pol=True)
    c.line(X, 690, X, 720)
    c.gnd(X, 720)

    # DC / AC mini sketches
    def mini(x0, title, ac):
        c.rect(x0, 160, x0 + 150, 640, fill="#FFFFFF", outline=PANEL_BD, w=1.6, r=10)
        c.text(x0 + 75, 172, title, 15, NEW if ac else BLUE, True, "ct")
        xm = x0 + 75
        c.text(xm, 205, "VOUT", 12, NAME, True, "ct")
        c.line(xm, 225, xm, 250)
        c.res_v(xm, 250, 330, "", "", body=40)
        c.text(xm + 14, 290, "22k", 12, INK, True, "lm")
        c.line(xm, 330, xm, 360)
        c.dot(xm, 360)
        c.line(xm, 360, xm - 40, 360)
        c.text(xm - 44, 360, "B2", 12, BLUE, True, "rm")
        c.res_v(xm, 360, 440, "", "", body=40)
        c.text(xm + 14, 400, "1k", 12, INK, True, "lm")
        if ac:
            c.line(xm, 440, xm, 520, NEW, 3.4)
            c.text(xm + 10, 480, "C6≈导线", 12, NEW, True, "lm")
            c.gnd(xm, 520)
            c.text(xm, 570, "B2 = VOUT ÷ 23", 13, NEW, True, "ct")
            c.text(xm, 595, "放大 23 倍", 13, NEW, True, "ct")
        else:
            c.line(xm, 440, xm, 470)
            c.line(xm - 12, 470, xm + 12, 470, RED, 3)
            c.line(xm - 12, 492, xm + 12, 492, RED, 3)
            c.text(xm + 18, 481, "断开", 12, RED, True, "lm")
            c.text(xm, 570, "1k 没电流流", 13, BLUE, True, "ct")
            c.text(xm, 595, "B2 = VOUT", 13, BLUE, True, "ct")
            c.text(xm, 620, "放大 1 倍", 13, BLUE, True, "ct")

    mini(420, "直流时", False)
    mini(580, "交流（声音）时", True)
    c.note(45, 760, 725, [
        ("C6 是“交直流开关”：直流不通、交流通。", NEW, True),
        "直流：差分对让 B2 = B1 = 10V，而 B2 = VOUT → 中点锁定 10V。",
        "交流：差分对让 B2 的声音 = B1 的声音，而 B2 = VOUT ÷ 23 → VOUT = 23 × 输入。",
        ("放大倍数 Av = 1 + R7 ÷ R16 = 1 + 22 ÷ 1 = 23，只由两颗电阻决定，跟 β 无关！", RED, True),
    ], size=15)

    # Right: input network
    c.panel(770, 118, 1470, 960, "输入网络：B1 这一侧")
    XR = 900
    c.rail(XR - 30, XR + 30, 190, "+20V", RED)
    c.res_v(XR, 190, 320, "R1", "10kΩ", "l", col=NEW)
    c.dot(XR, 340)
    c.line(XR, 320, XR, 360)
    c.res_v(XR, 360, 490, "R2", "10kΩ", "l", col=NEW)
    c.gnd(XR, 490)
    c.line(XR, 340, 1020, 340)
    c.dot(1020, 340)
    c.cap_v(1020, 340, 470, "C5", "100µF", "r", col=NEW, pol=True)
    c.gnd(1020, 470)
    c.text(XR - 14, 340, "VREF 10V", 14, NEW, True, "rm")
    c.line(1020, 340, 1180, 340)
    c.res_v(1180, 340, 520, "R3", "18kΩ", "r", col=NEW)
    c.line(1180, 520, 1180, 560)
    c.dot(1180, 560)
    c.line(1180, 560, 1330, 560)
    c.text(1340, 560, "→ Q1 的 B1", 15, NEW, True, "lm")
    c.line(1180, 560, 1180, 600)
    c.res_v(1180, 600, 690, "R_in", "1kΩ", "r", body=36)
    c.cap_v(1180, 690, 800, "C3", "4.7µF", "r", col=NEW, pol=False)
    c.line(1180, 800, 1180, 830)
    c.text(1180, 838, "声音输入（来自音量旋钮）", 14, NAME, True, "ct")
    c.note(785, 870 - 0, 1455, [
        "R1/R2 对半分出 10V 目标值，C5 把它滤得干干净净；R3 把 B1 的直流钉在 10V；C3 只放声音进来，又挡住 10V 不倒灌进手机。",
    ], size=14)
    c.wave(1270, 640, 1450, 720, "sine", BLUE, 0.25, "B1：0.3V 小信号", dc="10V")
    c.wave(1270, 760, 1450, 850, "sine", RED, 0.85, "VOUT：6.9V（×23）", dc="10V")
    c.save(p("step11_gain_and_input.png"))


# =============================================================================
# Frame 12: finishing touches (6 small patches)
# =============================================================================
def frame12():
    c = Comic(1500, 1000)
    c.header(12, "最后的 6 个“小补丁” —— 让它更响、更稳、更安全",
             "到这一格，原理图上的每一个元件你都认识了")

    cards = [(30, 118), (520, 118), (1010, 118), (30, 560), (520, 560), (1010, 560)]
    W, H = 460, 420

    def card(i, title):
        x, y = cards[i]
        c.panel(x, y, x + W, y + H, title, fill="#FFFFFF", title_col=NEW)
        return x, y

    # 1 bootstrap C8
    x, y = card(0, "① C8 自举：让正半周多摆近 2V")
    X = x + 120
    c.rail(X - 30, X + 30, y + 70, "+20V", RED)
    c.res_v(X, y + 70, y + 150, "R8", "680Ω", "l", body=36)
    c.dot(X, y + 160)
    c.line(X, y + 150, X, y + 170)
    c.res_v(X, y + 170, y + 250, "R9", "680Ω", "l", body=36)
    c.text(X, y + 262, "→ Q5 的 B", 13, NAME, True, "ct")
    c.cap_h(X, X + 140, y + 160, "C8", "100µF", "t", col=NEW, pol=True)
    c.line(X + 140, y + 160, X + 140, y + 230)
    c.text(X + 140, y + 240, "接 VOUT", 13, NAME, True, "ct")
    c.note(x + 12, y + 290, x + W - 12, [
        "C8 像一颗充好 5.6V 的小电池架在 VOUT 上：VOUT 升到 17V 时，它把 R8/R9 中间点顶到 22.6V（超过 20V！），上管能推得更满。",
    ], size=13)

    # 2 Miller C7
    x, y = card(1, "② C7 米勒电容：防止自激啸叫")
    q = c.bjt(x + 200, y + 195, "NPN")
    c.line(q["B"][0], q["B"][1], x + 100, q["B"][1])
    c.dot(x + 130, q["B"][1])
    c.path([(x + 130, q["B"][1]), (x + 130, y + 115), (x + 170, y + 115)])
    c.cap_h(x + 170, q["C"][0], y + 115, "C7", "220pF", "t", col=NEW)
    c.line(q["C"][0], q["C"][1], q["C"][0], y + 115)
    c.dot(q["C"][0], y + 115)
    c.line(q["C"][0], y + 115, q["C"][0], y + 92)
    c.line(q["E"][0], q["E"][1], q["E"][0], y + 266)
    c.text(x + 255, y + 195, "Q3", 16, NAME, True, "lm")
    c.note(x + 12, y + 290, x + W - 12, [
        "跨在 Q3 的 C 和 B 之间。对声音几乎看不见；到几百 kHz 时把 Q3 的放大压下来，给高频“踩刹车”，不让整机变成振荡器。",
    ], size=13)

    # 3 C9
    x, y = card(2, "③ C9：给 Q4 电池并一条高速路")
    X = x + 180
    c.line(X, y + 70, X, y + 110)
    c.batt_v(X, y + 110, y + 200, "Q4", "l", sub="2.5V")
    c.line(X, y + 200, X, y + 250)
    c.dot(X, y + 90)
    c.dot(X, y + 230)
    c.path([(X, y + 90), (X + 110, y + 90), (X + 110, y + 110)])
    c.cap_v(X + 110, y + 110, y + 210, "C9", "100nF", "r", col=NEW)
    c.path([(X + 110, y + 210), (X + 110, y + 230), (X, y + 230)])
    c.note(x + 12, y + 290, x + W - 12, [
        "让 Q3 的高频信号同时、等量地传给上下两个推动管，高频时上下交接更干净。",
    ], size=13)

    # 4 Zobel
    x, y = card(3, "④ R17 + C10 茹贝尔网络：稳住喇叭")
    X = x + 130
    c.line(x + 50, y + 114, X + 170, y + 114)
    c.text(x + 50, y + 104, "VOUT", 13, NAME, True, "lb")
    c.dot(X, y + 114)
    c.res_v(X, y + 114, y + 184, "R17", "10Ω", "l", col=NEW, body=34)
    c.cap_v(X, y + 184, y + 248, "C10", "100nF", "l", col=NEW)
    c.gnd(X, y + 248)
    c.speaker(X + 170, y + 132, sub="")
    c.line(X + 170, y + 150, X + 170, y + 248)
    c.gnd(X + 170, y + 248)
    c.note(x + 12, y + 290, x + W - 12, [
        "喇叭音圈是线圈，频率越高阻抗越大，容易引发高频自激。C10 在高频时接通，挂上 10Ω 纯电阻当“锚”。",
    ], size=13)

    # 5 power input
    x, y = card(4, "⑤ D1 + C1 + C2：电源入口")
    c.text(x + 68, y + 115, "+20V", 13, RED, True, "rm")
    c.diode_h(x + 74, x + 190, y + 115, "D1", "1N5822", col=NEW)
    c.line(x + 190, y + 115, x + 410, y + 115, RED, 3)
    c.text(x + 410, y + 105, "VCC", 13, RED, True, "rb")
    c.dot(x + 255, y + 115)
    c.cap_v(x + 255, y + 115, y + 225, "C1", "2200µF", "l", col=NEW, pol=True)
    c.gnd(x + 255, y + 225)
    c.dot(x + 345, y + 115)
    c.cap_v(x + 345, y + 115, y + 225, "C2", "100nF", "r", col=NEW)
    c.gnd(x + 345, y + 225)
    c.note(x + 12, y + 290, x + W - 12, [
        "D1：插反电源也不烧。C1：功放旁的大水缸，鼓点瞬间补 2A。C2：把高频毛刺倒进地里。",
    ], size=13)

    # 6 input mixing
    x, y = card(5, "⑥ 输入：左右混音 + 音量 + 抗干扰")
    c.text(x + 40, y + 110, "L", 15, NAME, True, "rm")
    c.text(x + 40, y + 166, "R", 15, NAME, True, "rm")
    c.res_h(x + 45, x + 150, y + 110, "R_mixL", "4.7k", "t", col=NEW, body=40)
    c.res_h(x + 45, x + 150, y + 166, "", "", "t", col=NEW, body=40)
    c.text(x + 97, y + 182, "R_mixR 4.7k", 12, NEW, True, "ct")
    c.path([(x + 150, y + 110), (x + 150, y + 166)])
    c.dot(x + 150, y + 138)
    c.path([(x + 150, y + 138), (x + 200, y + 138), (x + 200, y + 152)])
    wx, wy = c.pot_v(x + 200, y + 152, y + 244, "VR1", "", col=NEW)
    c.gnd(x + 200, y + 244)
    c.res_h(wx, wx + 100, wy, "R_in", "1k", "t", col=NEW, body=36)
    c.dot(wx + 100, wy)
    c.cap_v(wx + 100, wy, wy + 52, "", "", col=NEW)
    c.text(wx + 122, wy + 26, "C4 1nF", 12, NEW, True, "lm")
    c.gnd(wx + 100, wy + 52)
    c.note(x + 12, y + 290, x + W - 12, [
        "两颗 4.7k 防止手机左右声道直接短路；VR1 调音量；R_in + C4 把手机射频、升压板杂波倒进地里。",
    ], size=13)
    c.save(p("step12_finishing_touches.png"))


# =============================================================================
# Frame 13: map onto the real schematic
# =============================================================================
def frame13():
    from PIL import Image, ImageDraw, ImageFont
    from comic_lib import FONT_FILE, IS_PINGFANG

    src = os.path.join(os.path.dirname(OUT), "..", "schematic.png")
    src = os.path.abspath(src)
    base = Image.open(src).convert("RGBA")
    k = base.width / 2400.0  # logical->pixel
    over = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(over)
    font = ImageFont.truetype(FONT_FILE, int(17 * k), index=11 if IS_PINGFANG else 0)

    groups = [
        # (x1,y1,x2,y2, color, tag, tag_pos)  tag_pos: "top" or "bottom"
        ((1092, 760, 1220, 1000), (234, 88, 12), "第1/8格 Q3 共射", "bottom"),
        ((1838, 452, 2000, 860), (124, 58, 237), "第3/4格 推挽大管", "top"),
        ((1236, 465, 1560, 850), (220, 38, 38), "第5格 Q4 偏置", "bottom"),
        ((1630, 430, 1765, 885), (219, 39, 119), "第6格 达林顿", "top"),
        ((2085, 610, 2195, 700), (13, 148, 136), "第7格 C11", "top"),
        ((1300, 185, 1380, 465), (234, 88, 12), "第8格 R8 R9", "top"),
        ((712, 225, 965, 975), (5, 150, 105), "第9/10格 差分对", "top"),
        ((1110, 1118, 1320, 1180), (5, 150, 105), "第10格 R7", "top"),
        ((925, 840, 1005, 1130), (37, 99, 235), "第11格 R16 C6", "bottom"),
        ((490, 180, 700, 600), (37, 99, 235), "第11格 VREF R3", "top"),
        ((1420, 280, 1560, 352), (100, 116, 139), "补丁① C8", "top"),
        ((1078, 672, 1172, 728), (100, 116, 139), "补丁② C7", "top"),
        ((2048, 706, 2150, 965), (100, 116, 139), "补丁④ 茹贝尔", "bottom"),
        ((50, 100, 410, 460), (100, 116, 139), "补丁⑤ 电源", "top"),
        ((50, 480, 590, 900), (100, 116, 139), "补丁⑥ 输入", "top"),
    ]
    for (x1, y1, x2, y2), col, tag, pos in groups:
        box = [x1 * k, y1 * k, x2 * k, y2 * k]
        d.rounded_rectangle(box, radius=10 * k, fill=col + (38,), outline=col + (255,), width=int(3 * k))
        tw = d.textlength(tag, font=font)
        tx = x1 * k + 4 * k
        ty = (y1 * k - 26 * k) if pos == "top" else (y2 * k + 4 * k)
        d.rounded_rectangle([tx - 4 * k, ty - 2 * k, tx + tw + 6 * k, ty + 22 * k], radius=6 * k,
                            fill=col + (235,))
        d.text((tx + 1 * k, ty), tag, font=font, fill=(255, 255, 255, 255))
    out = Image.alpha_composite(base, over).convert("RGB")
    os.makedirs(OUT, exist_ok=True)
    out.save(p("step13_full_map.png"), optimize=True)
    print("saved", p("step13_full_map.png"))


ALL = [frame00, frame01, frame02, frame03, frame04, frame05, frame06, frame07,
       frame08, frame09, frame10, frame11, frame12, frame13]

if __name__ == "__main__":
    only = set(int(a) for a in sys.argv[1:])
    for i, f in enumerate(ALL):
        if not only or i in only:
            f()
