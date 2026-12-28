# -*- coding: utf-8 -*-
"""Expand the clock design strictly along the blocks of 03_整机框图.pdf."""
import clock_modular as cm
from reportlab.pdfgen import canvas as cv
from reportlab.lib.pagesizes import A3, landscape

INK, GRAY, LIGHTGRAY = cm.INK, cm.GRAY, cm.LIGHTGRAY
BLUE, RED, GREEN, ORANGE = cm.BLUE, cm.RED, cm.GREEN, cm.ORANGE
PALE, PALE2, WHITE = cm.PALE, cm.PALE2, cm.WHITE

PW, PH = cm.PW, cm.PH


def table(c, x, y, widths, rows, size=5.4, rh=4.0, header=True, fills=None):
    """Simple left-aligned table; y is top of first row."""
    cx = [x]
    for w in widths:
        cx.append(cx[-1] + w)
    for ri, row in enumerate(rows):
        yy = y - ri * rh
        if header and ri == 0:
            cm.rect(c, x, yy - rh + 0.8, sum(widths), rh, stroke=HexFill("#E8EEF5"),
                    fill=HexFill("#E8EEF5"), lw=0.2)
        elif fills and fills.get(ri):
            cm.rect(c, x, yy - rh + 0.8, sum(widths), rh, stroke=fills[ri],
                    fill=fills[ri], lw=0.2)
        for ci, cell in enumerate(row):
            col = INK if (header and ri == 0) else GRAY
            bold = header and ri == 0
            cm.txt(c, cx[ci] + 1.0, yy - rh + 1.6, str(cell), size, col, "l", bold=bold)
    # grid
    for i in range(len(rows) + 1):
        yy = y - i * rh + 0.8
        cm.line(c, [(x, yy), (x + sum(widths), yy)], HexFill("#CCCCCC"), 0.18)
    for xx in cx:
        cm.line(c, [(xx, y + 0.8), (xx, y - len(rows) * rh + 0.8)], HexFill("#CCCCCC"), 0.18)


def HexFill(s):
    from reportlab.lib.colors import HexColor
    return HexColor(s)


def up_arrow(c, x, y1, y2, color=BLUE, lw=0.45):
    cm.line(c, [(x, y1), (x, y2)], color, lw)
    cm.line(c, [(x - 1.8, y2 - 3.0), (x, y2)], color, lw)
    cm.line(c, [(x + 1.8, y2 - 3.0), (x, y2)], color, lw)


def right_panel(c, x=306, y=12, w=104, h=254):
    cm.rect(c, x, y, w, h, stroke=INK, fill=WHITE, lw=0.35, r=1.0)


# ---------------------------------------------------------------------
# Page 1: expanded block diagram
# ---------------------------------------------------------------------
def draw_block_page(c):
    cm.page_border(c, "数字电子钟  整机框图（按《03_整机框图》展开）",
                   "秒信号发生器 → 校时电路 → 秒/分/时计数器 → 译码器 → 数码管显示  |  标注器件位号、信号名与对应图纸页",
                   1, 8)
    cx = [75, 175, 275]
    bw, bh = 84, 22
    names = [("时数码管显示", "DS1/DS2  CL5011AH"), ("分数码管显示", "DS3/DS4  CL5011AH"),
             ("秒数码管显示", "DS5/DS6  CL5011AH")]
    decs = [("时译码器", "IC4/IC5  CD4543"), ("分译码器", "IC6/IC7  CD4543"),
            ("秒译码器", "IC8/IC9  CD4543")]
    cnts = [("时计数器 24进制", "IC3  CD4518（H1/H2）"), ("分计数器 60进制", "IC2  CD4518（M1/M2）"),
            ("秒计数器 60进制", "IC1  CD4518（S1/S2）")]
    for y, items in [(220, names), (182, decs), (144, cnts)]:
        for x, (t, sub) in zip(cx, items):
            cm.rect(c, x - bw / 2, y, bw, bh, stroke=INK, fill=WHITE, lw=0.45, r=1.2)
            cm.txt(c, x, y + bh - 8.5, t, 8.4, INK, "c", bold=True)
            cm.txt(c, x, y + 5.0, sub, 5.6, GRAY, "c")
    # arrows between rows
    for x in cx:
        up_arrow(c, x, 204, 220)
        up_arrow(c, x, 166, 182)
        cm.txt(c, x + 2.5, 208.0, "七段 a~g", 5.2, BLUE, "l")
        cm.txt(c, x + 2.5, 170.0, "BCD Q0~Q3", 5.2, BLUE, "l")
    # setting block
    cm.rect(c, 95, 98, 270, 28, stroke=INK, fill=WHITE, lw=0.45, r=1.2)
    cm.txt(c, 230, 118.0, "校时电路", 8.6, INK, "c", bold=True)
    cm.txt(c, 230, 111.5, "IC10 CD4081 四与门 + K1 秒+ / K2 分+ / K3 时+ / K4 暂停 + 4 只冒号 LED",
           5.8, GRAY, "c")
    cm.txt(c, 230, 103.5, "A: S2_B·S2_C→RST_S    B: M2_B·M2_C→RST_M    C: H2_B·H1_C→RST_H    D: OSC_OUT·PAUSE_EN→SEC_CLK",
           5.3, GRAY, "c")
    # arrows from setting to counters
    for x, lab in zip(cx, ["RST_M（进位）/ K3 校时", "RST_S（进位）/ K2 校时", "SEC_CLK（1Hz）/ K1 校秒"]):
        up_arrow(c, x, 126, 144)
        cm.txt(c, x + 2.5, 132.0, lab, 5.2, BLUE, "l")
    # oscillator block
    cm.rect(c, 205, 52, 130, 24, stroke=INK, fill=WHITE, lw=0.45, r=1.2)
    cm.txt(c, 270, 68.5, "秒信号发生器", 8.6, INK, "c", bold=True)
    cm.txt(c, 270, 61.5, "IC11 NE555 + R_A 220Ω + RP1 100K", 5.6, GRAY, "c")
    cm.txt(c, 270, 56.0, "+ C1 10µF + C2 10nF → 1Hz 方波", 5.6, GRAY, "c")
    up_arrow(c, 270, 76, 98)
    cm.txt(c, 272.5, 84.0, "OSC_OUT  1Hz", 5.6, BLUE, "l")
    cm.txt(c, 272.5, 89.0, "（周期 1.000s）", 5.2, GRAY, "l")
    # note about the original two lines
    cm.txt(c, 100, 84.0, "原框图“秒信号发生器→秒计数器”的直连线，在本设计中", 5.4, GRAY, "l")
    cm.txt(c, 100, 78.5, "经 CD4081 D 门（暂停门控）后成为 SEC_CLK，即", 5.4, GRAY, "l")
    cm.txt(c, 100, 73.0, "OSC_OUT→校时电路→秒计数器，暂停时 SEC_CLK 停振。", 5.4, GRAY, "l")
    # bottom table
    cm.rect(c, 12, 12, 396, 34, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    rows = [
        ("框图模块", "器件位号", "电路图", "主要信号 / 功能"),
        ("秒信号发生器", "IC11 NE555 + R_A/RP1/C1/C2", "图 2", "OSC_OUT：1Hz 方波，T≈1s"),
        ("校时电路", "IC10 CD4081 + K1~K4 + 4×LED", "图 3", "RST_S/RST_M/RST_H 清零，SEC_CLK 门控，校时 +1"),
        ("秒计数器", "IC1 CD4518（S1 个位 / S2 十位）", "图 4", "SEC_CP 计数，S2=6 复位，向分进位"),
        ("分计数器", "IC2 CD4518（M1 个位 / M2 十位）", "图 5", "M1_CP 计数，M2=6 复位，向时进位"),
        ("时计数器", "IC3 CD4518（H1 个位 / H2 十位）", "图 6", "H1_CP 计数，H2=2 且 H1=4 复位"),
        ("译码器 / 数码管", "IC4~IC9 CD4543 + DS1~DS6 CL5011AH", "图 7", "BCD→七段，220Ω 限流，共阴显示"),
        ("整机接线", "J0 电源 + J1~J3 6 针连接器", "图 8", "+5V/GND 母线、板间信号、板内显示排线"),
    ]
    yy = 43.0
    for i, r in enumerate(rows):
        col = INK if i == 0 else GRAY
        bold = i == 0
        cm.txt(c, 16, yy, r[0], 5.5, col, "l", bold=bold)
        cm.txt(c, 66, yy, r[1], 5.5, col, "l", bold=bold)
        cm.txt(c, 218, yy, r[2], 5.5, BLUE if i else col, "l", bold=bold)
        cm.txt(c, 240, yy, r[3], 5.5, col, "l", bold=bold)
        if i:
            cm.line(c, [(12, yy + 1.6), (408, yy + 1.6)], HexFill("#DDDDDD"), 0.18)
        yy -= 3.9
    cm.txt(c, 12, 3.2, "整机框图 1/8：对应《03_整机框图》图 1，按框图模块展开为后续 7 张电路图", 5.8, GRAY, "l")
    cm.txt(c, PW - 12, 3.2, "数字电子钟 · 图1", 5.8, GRAY, "r")


# ---------------------------------------------------------------------
# Page 2: 1Hz oscillator
# ---------------------------------------------------------------------
def draw_555_page(c):
    cm.page_border(c, "数字电子钟  秒信号发生器电路（1Hz 多谐振荡器）",
                   "对应整机框图“秒信号发生器”  |  IC11 NE555  |  R_A 220Ω + RP1 100K + C1 10µF + C2 10nF  |  输出 OSC_OUT",
                   2, 8)
    # rails
    cm.line(c, [(30, 252), (296, 252)], RED, 0.7)
    cm.txt(c, 32, 254.5, "+5V", 6.2, RED, "l")
    cm.line(c, [(30, 128), (296, 128)], INK, 0.7)
    cm.txt(c, 32, 124.0, "GND", 6.0, GRAY, "l")
    # IC body
    ix, iy, iw, ih = 120, 150, 64, 82
    cm.rect(c, ix, iy, iw, ih, stroke=INK, fill=PALE2, lw=0.5, r=1.0)
    cm.txt(c, ix + iw / 2, iy + ih - 7, "IC11  NE555", 9.0, INK, "c", bold=True)
    cm.txt(c, ix + iw / 2, iy + ih - 13, "定时器", 5.8, GRAY, "c")
    lp = [(1, "GND", 156), (2, "TRIG", 176), (3, "OUT", 196), (4, "RESET", 216)]
    rp = [(5, "CTRL", 156), (6, "THRES", 176), (7, "DISCH", 196), (8, "VCC", 216)]
    for pin, nm, yy in lp:
        cm.line(c, [(ix, yy), (ix - 8, yy)], INK, 0.35)
        cm.txt(c, ix + 2, yy - 0.9, f"{pin}  {nm}", 6.0, INK, "l")
    for pin, nm, yy in rp:
        cm.line(c, [(ix + iw, yy), (ix + iw + 8, yy)], INK, 0.35)
        cm.txt(c, ix + iw - 2, yy - 0.9, f"{nm}  {pin}", 6.0, INK, "r")
    # pin1 GND
    cm.line(c, [(ix - 8, 156), (100, 156), (100, 128)], INK, 0.35)
    # pin2 TRIG -> TH
    cm.line(c, [(ix - 8, 176), (96, 176)], INK, 0.35)
    cm.net(c, 96, 176, "TH", "l", BLUE, 6.2)
    # pin3 OUT
    cm.line(c, [(ix - 8, 196), (86, 196)], INK, 0.35)
    cm.net(c, 86, 196, "OSC_OUT", "l", BLUE, 6.2)
    # pin4 RESET -> +5V
    cm.line(c, [(ix - 8, 216), (100, 216), (100, 252)], INK, 0.35)
    # pin5 CTRL -> C2
    cm.line(c, [(ix + iw + 8, 156), (210, 156), (210, 144.2)], INK, 0.35)
    cm.cap_v(c, 210, 142, "C2", "10nF")
    cm.line(c, [(210, 139.8), (210, 128)], INK, 0.35)
    # pin8 VCC
    cm.line(c, [(ix + iw + 8, 216), (240, 216), (240, 252)], INK, 0.35)
    # timing network at x=270
    nx = 270
    # R_A
    cm.line(c, [(nx, 252), (nx, 246)], INK, 0.35)
    cm.resistor_v(c, nx, 233, 22, 4.0, "", "")
    cm.txt(c, nx + 5.0, 236.5, "R_A", 5.8, GRAY, "l")
    cm.txt(c, nx + 5.0, 232.0, "220Ω", 5.8, INK, "l")
    cm.line(c, [(nx, 220), (nx, 200)], INK, 0.35)
    cm.dot(c, nx, 200)
    # RP1
    cm.resistor_v(c, nx, 188, 20, 4.0, "", "")
    cm.txt(c, nx + 5.0, 191.5, "RP1", 5.8, GRAY, "l")
    cm.txt(c, nx + 5.0, 187.0, "100K", 5.8, INK, "l")
    cm.txt(c, nx + 5.0, 182.5, "调≈72K", 5.4, RED, "l")
    cm.line(c, [(nx, 176), (nx, 172)], INK, 0.35)
    cm.dot(c, nx, 172)
    # pin7 -> node 200
    cm.line(c, [(ix + iw + 8, 196), (244, 196), (244, 200), (nx, 200)], INK, 0.35)
    # pin6 -> node 172
    cm.line(c, [(ix + iw + 8, 176), (248, 176), (248, 172), (nx, 172)], INK, 0.35)
    # C1
    cm.line(c, [(nx, 172), (nx, 152.2)], INK, 0.35)
    cm.cap_v(c, nx, 150, "C1", "10µF", polar=True)
    cm.line(c, [(nx, 147.8), (nx, 128)], INK, 0.35)
    cm.txt(c, nx - 6.5, 168.0, "TH 节点", 5.0, BLUE, "r")
    # pin7 note
    cm.txt(c, 200, 201.5, "放电端 7 接 R_A 与 RP1 之间", 5.0, GRAY, "l")
    cm.txt(c, 200, 180.0, "6、2 脚并接 C1 正极（阈值/触发）", 5.0, GRAY, "l")

    # formula box
    cm.rect(c, 12, 14, 288, 98, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    cm.txt(c, 16, 105.5, "设计计算与校准（C1 = 10µF，R_A = 220Ω，RP1 调至约 72KΩ）", 7.4, INK, "l", bold=True)
    lines = [
        "T高 = 0.693·(R_A + RP1)·C1 = 0.693×(220+72000)×10×10⁻⁶ ≈ 0.501 s",
        "T低 = 0.693·RP1·C1 = 0.693×72000×10×10⁻⁶ ≈ 0.499 s",
        "T = T高 + T低 = 0.693·(R_A + 2RP1)·C1 ≈ 1.000 s → f = 1/T ≈ 1 Hz",
        "占空比 D = T高/T ≈ 50.1%（近方波，上升沿触发计数）",
        "RP1 可调范围 0~100K：T ≈ 0.15~1.54 s，覆盖 1Hz 校准区间",
        "校准：上电后用秒表比对 60s，或示波器测 3 脚周期，细调 RP1 至 T = 1.000 s",
    ]
    for i, t in enumerate(lines):
        cm.txt(c, 16, 96 - i * 8.0, t, 5.8, GRAY, "l")
    # waveform
    wx, wy, ww, wh = 196, 34, 96, 44
    cm.line(c, [(wx, wy), (wx + ww, wy)], LIGHTGRAY, 0.25)
    cm.line(c, [(wx, wy), (wx, wy + wh)], LIGHTGRAY, 0.25)
    cm.txt(c, wx + ww, wy - 3.5, "t", 5.4, GRAY, "r")
    cm.txt(c, wx - 1, wy + wh + 1, "U", 5.4, GRAY, "l")
    hi, lo = wy + wh - 6, wy + 8
    p = [(wx + 4, lo), (wx + 10, lo), (wx + 10, hi), (wx + 42, hi), (wx + 42, lo),
         (wx + 48, lo), (wx + 48, hi), (wx + 80, hi), (wx + 80, lo), (wx + 86, lo)]
    cm.line(c, p, BLUE, 0.5)
    cm.txt(c, wx + 26, hi + 2.0, "T高≈0.50s", 5.2, BLUE, "c")
    cm.txt(c, wx + 66, lo - 3.0, "T低≈0.50s", 5.2, BLUE, "c")
    cm.txt(c, wx + 2, wy - 3.5, "3 脚输出", 5.0, GRAY, "l")
    cm.line(c, [(wx, hi), (wx + ww, hi)], LIGHTGRAY, 0.15, dash=[1, 1])
    cm.line(c, [(wx, lo), (wx + ww, lo)], LIGHTGRAY, 0.15, dash=[1, 1])
    cm.txt(c, wx + ww - 2, hi + 1.0, "+5V", 4.8, GRAY, "r")
    cm.txt(c, wx + ww - 2, lo + 1.0, "0V", 4.8, GRAY, "r")

    # right panel
    right_panel(c)
    cm.txt(c, 310, 262, "NE555 引脚与外围", 9.2, INK, "l", bold=True)
    cm.txt(c, 310, 254, "IC11  DIP-8", 6.4, BLUE, "l", bold=True)
    rows = [("1", "GND", "接地"), ("2", "TRIG", "接 TH 节点（C1 正极）"),
            ("3", "OUT", "OSC_OUT 1Hz 输出"),
            ("4", "RESET", "接 +5V，禁止复位"),
            ("5", "CTRL", "经 C2 10nF 接地"),
            ("6", "THRES", "接 TH 节点（C1 正极）"),
            ("7", "DISCH", "接 R_A 与 RP1 之间"),
            ("8", "VCC", "接 +5V")]
    yy = 247
    for pin, nm, desc in rows:
        cm.txt(c, 310, yy, pin, 5.6, GRAY, "l")
        cm.txt(c, 317, yy, nm, 5.8, INK, "l", bold=True)
        cm.txt(c, 340, yy, desc, 5.2, GRAY, "l")
        yy -= 5.2
    cm.txt(c, 310, 202, "元件清单", 7.4, INK, "l", bold=True)
    for i, t in enumerate(["IC11 NE555 ×1", "R_A 220Ω ×1（定时电阻）",
                           "RP1 100K 电位器 ×1（校准）", "C1 10µF 电解 ×1（定时电容）",
                           "C2 10nF 瓷片 ×1（5 脚退耦）"]):
        cm.txt(c, 310, 194 - i * 5.6, "· " + t, 5.4, GRAY, "l")
    cm.txt(c, 310, 158, "调试要点", 7.4, INK, "l", bold=True)
    for i, t in enumerate(["1. 先不接负载，测 3 脚应有 1Hz 方波；",
                           "2. 若停振，查 4 脚是否接高、C1 极性；",
                           "3. 周期偏长调小 RP1，偏短调大 RP1；",
                           "4. 校准后再接入 CD4081 D 门（图3）；",
                           "5. 冒号 LED 也接 OSC_OUT，可直观",
                           "   看到 1Hz 闪烁，兼作秒指示。"]):
        cm.txt(c, 310, 150 - i * 5.8, t, 5.3, GRAY, "l")
    cm.txt(c, 310, 98, "与框图对应", 7.4, INK, "l", bold=True)
    cm.txt(c, 310, 90, "框图底部“秒信号发生器”方框；", 5.3, GRAY, "l")
    cm.txt(c, 310, 84, "原图由石英晶体分频得到 1Hz，", 5.3, GRAY, "l")
    cm.txt(c, 310, 78, "本设计按任务书给定器件改用", 5.3, GRAY, "l")
    cm.txt(c, 310, 72, "NE555 多谐振荡器实现 1Hz。", 5.3, GRAY, "l")
    cm.txt(c, 12, 3.2, "秒信号发生器 2/8：IC11 NE555 1Hz 振荡电路", 5.8, GRAY, "l")
    cm.txt(c, PW - 12, 3.2, "数字电子钟 · 图2", 5.8, GRAY, "r")


# ---------------------------------------------------------------------
# Page 3: setting / pause / colon LEDs
# ---------------------------------------------------------------------
def draw_setting_page(c):
    cm.page_border(c, "数字电子钟  校时电路（CD4081 四与门 + 按键 + 暂停 + 冒号 LED）",
                   "对应整机框图“校时电路”  |  IC10 CD4081  |  K1 秒+ / K2 分+ / K3 时+ / K4 暂停  |  4 只 LED 冒号",
                   3, 8)
    # gate box
    cm.rect(c, 12, 150, 288, 112, stroke=INK, fill=WHITE, lw=0.4, r=1.0)
    cm.txt(c, 16, 256, "IC10  CD4081  四 2 输入与门（DIP-14：14 脚 +5V，7 脚 GND）", 7.6, INK, "l", bold=True)
    gates = [
        (60, 216, ["S2_B", "S2_C"], "RST_S", "A  60 秒复位", "1,2→3"),
        (208, 216, ["M2_B", "M2_C"], "RST_M", "B  60 分复位", "4,5→6"),
        (60, 170, ["H2_B", "H1_C"], "RST_H", "C  24 时复位", "8,9→10"),
        (208, 170, ["OSC_OUT", "PAUSE_EN"], "SEC_CLK", "D  暂停门控", "11,12→13"),
    ]
    for gx, gy, ins, out, name, pins in gates:
        cm.and_gate(c, gx, gy, 22, 18)
        for k, (yy, nn) in enumerate(zip([gy + 4.5, gy + 13.5], ins)):
            cm.line(c, [(gx, yy), (gx - 30, yy)], INK, 0.35)
            cm.net(c, gx - 30, yy, nn, "l", BLUE, 5.8)
            cm.txt(c, gx + 2, yy - 0.9, str(k + 1), 5.0, GRAY, "l")
        cm.line(c, [(gx + 22, gy + 9), (gx + 36, gy + 9)], INK, 0.35)
        cm.net(c, gx + 36, gy + 9, out, "r", BLUE, 6.0)
        cm.txt(c, gx + 11, gy + 21.0, name, 5.8, GRAY, "c")
        cm.txt(c, gx + 11, gy - 4.5, pins, 5.0, LIGHTGRAY, "c")
    cm.txt(c, 16, 155, "A/B/C 分别检测 S2=6、M2=6、H2=2 且 H1=4，输出高电平清零；D 门用 PAUSE_EN 门控 1Hz 时钟。",
           5.5, GRAY, "l")

    # K1 box
    cm.rect(c, 12, 102, 140, 42, stroke=INK, fill=WHITE, lw=0.35, r=0.8)
    cm.txt(c, 16, 139.5, "K1  校秒（暂停后按）", 6.8, INK, "l", bold=True)
    yb = 124
    cm.net(c, 16, yb, "SEC_CLK", "l", BLUE, 5.8)
    cm.line(c, [(16, yb), (24, yb)], INK, 0.35)
    cm.resistor_h(c, 38, yb, 16, 3.2, "", "R_S1 100K")
    cm.line(c, [(46, yb), (74, yb)], INK, 0.35)
    cm.dot(c, 74, yb)
    cm.net(c, 74, yb, "SEC_CP", "u", BLUE, 5.8)
    cm.line(c, [(74, yb), (96, yb)], INK, 0.35)
    cm.button_h(c, 103, yb, "K1 秒+", "")
    cm.line(c, [(108, yb), (124, yb)], RED, 0.35)
    cm.txt(c, 127, yb - 0.9, "+5V", 5.8, RED, "l")
    cm.txt(c, 16, 107.5, "R_S1 把 1Hz 时钟送入 S1 的 CP0；K1 将 SEC_CP 拉高，松开产生下降沿，秒 +1。",
           5.0, GRAY, "l")

    # K2 box
    cm.rect(c, 156, 102, 144, 42, stroke=INK, fill=WHITE, lw=0.35, r=0.8)
    cm.txt(c, 160, 139.5, "K2  校分（兼分进位）", 6.8, INK, "l", bold=True)
    yb = 124
    cm.net(c, 160, yb, "RST_S", "l", BLUE, 5.8)
    cm.line(c, [(160, yb), (168, yb)], INK, 0.35)
    cm.diode_h(c, 178, yb, "", "D3 1N4148")
    cm.line(c, [(182.2, yb), (212, yb)], INK, 0.35)
    cm.dot(c, 212, yb)
    cm.net(c, 212, yb, "M1_CP", "u", BLUE, 5.8)
    cm.line(c, [(212, yb), (212, 118)], INK, 0.35)
    cm.resistor_v(c, 212, 113.5, 6.0, 3.0, "", "")
    cm.txt(c, 216, 112.5, "R_M1 100K", 5.2, INK, "l")
    cm.line(c, [(212, 110.5), (212, 108)], INK, 0.35)
    cm.gnd_symbol(c, 212, 108, label=False)
    cm.line(c, [(212, yb), (238, yb)], INK, 0.35)
    cm.button_h(c, 245, yb, "K2 分+", "")
    cm.line(c, [(250, yb), (264, yb)], RED, 0.35)
    cm.txt(c, 267, yb - 0.9, "+5V", 5.8, RED, "l")
    cm.txt(c, 160, 133.0, "RST_S 下降沿经 D3 使 M1_CP 下降沿 → 分 +1；R_M1 下拉，K2 拉高再松开。",
           5.0, GRAY, "l")

    # K3 box
    cm.rect(c, 12, 56, 140, 42, stroke=INK, fill=WHITE, lw=0.35, r=0.8)
    cm.txt(c, 16, 93.5, "K3  校时（兼时进位）", 6.8, INK, "l", bold=True)
    yb = 78
    cm.net(c, 16, yb, "RST_M", "l", BLUE, 5.8)
    cm.line(c, [(16, yb), (24, yb)], INK, 0.35)
    cm.diode_h(c, 34, yb, "", "D4 1N4148")
    cm.line(c, [(38.2, yb), (68, yb)], INK, 0.35)
    cm.dot(c, 68, yb)
    cm.net(c, 68, yb, "H1_CP", "u", BLUE, 5.8)
    cm.line(c, [(68, yb), (68, 72)], INK, 0.35)
    cm.resistor_v(c, 68, 67.5, 6.0, 3.0, "", "")
    cm.txt(c, 72, 66.5, "R_H1 220K", 5.2, INK, "l")
    cm.line(c, [(68, 64.5), (68, 62)], INK, 0.35)
    cm.gnd_symbol(c, 68, 62, label=False)
    cm.line(c, [(68, yb), (96, yb)], INK, 0.35)
    cm.button_h(c, 103, yb, "K3 时+", "")
    cm.line(c, [(108, yb), (124, yb)], RED, 0.35)
    cm.txt(c, 127, yb - 0.9, "+5V", 5.8, RED, "l")
    cm.txt(c, 16, 88.0, "RST_M 下降沿经 D4 使 H1_CP 下降沿 → 时 +1；R_H1 取 220K 减小负载。",
           5.0, GRAY, "l")

    # pause + LEDs
    cm.rect(c, 156, 56, 144, 42, stroke=INK, fill=WHITE, lw=0.35, r=0.8)
    cm.txt(c, 160, 93.5, "K4 暂停与 PAUSE_EN", 6.8, INK, "l", bold=True)
    yb = 78
    cm.txt(c, 160, yb + 2.2, "+5V", 5.4, RED, "l")
    cm.line(c, [(160, yb), (164, yb)], RED, 0.35)
    cm.resistor_h(c, 174, yb, 12, 3.0, "", "1K")
    cm.line(c, [(180, yb), (208, yb)], INK, 0.35)
    cm.dot(c, 208, yb)
    cm.net(c, 208, yb, "PAUSE_EN", "u", BLUE, 5.8)
    cm.line(c, [(208, yb), (232, yb)], INK, 0.35)
    cm.button_h(c, 239, yb, "K4 暂停", "")
    cm.line(c, [(244, yb), (258, yb)], INK, 0.35)
    cm.gnd_symbol(c, 258, yb, label=False)
    cm.txt(c, 160, 67.0, "常态 PAUSE_EN=1（高），时钟正常通过；", 5.0, GRAY, "l")
    cm.txt(c, 160, 61.5, "按住 K4 → 低电平，D 门关闭，SEC_CLK 停 → 暂停。", 5.0, GRAY, "l")

    # LED box
    cm.rect(c, 12, 14, 288, 36, stroke=INK, fill=WHITE, lw=0.35, r=0.8)
    cm.txt(c, 16, 45.5, "冒号指示：4 只红色 LED（时-分、分-秒两处各 2 只），随 1Hz 闪烁", 6.8, INK, "l", bold=True)
    ytop = 38
    cm.txt(c, 18, ytop + 1.0, "+5V", 5.4, RED, "l")
    cm.line(c, [(18, ytop), (150, ytop)], RED, 0.35)
    for k in range(4):
        xx = 40 + k * 30
        cm.line(c, [(xx, ytop), (xx, 35)], RED, 0.25)
        cm.rect(c, xx - 1.3, 28, 2.6, 7, stroke=INK, fill=WHITE, lw=0.25)
        cm.txt(c, xx + 2.6, 30.0, "220Ω", 4.6, GRAY, "l")
        cm.line(c, [(xx, 28), (xx, 25.5)], INK, 0.25)
        cm.led_v(c, xx, 21.5, color=RED)
        cm.line(c, [(xx, 18.3), (xx, 16.5)], INK, 0.25)
    cm.line(c, [(40, 16.5), (130, 16.5)], INK, 0.35)
    cm.net(c, 85, 16.5, "OSC_OUT", "d", BLUE, 5.2)
    cm.txt(c, 160, 30.0, "每只 LED 串 1 只 220Ω 限流，阴极并接 OSC_OUT；", 5.2, GRAY, "l")
    cm.txt(c, 160, 24.5, "OSC_OUT 为 1Hz 方波，冒号按秒闪烁；", 5.2, GRAY, "l")
    cm.txt(c, 160, 19.0, "暂停时 OSC_OUT 仍输出（D 门只关 SEC_CLK），冒号继续闪。", 5.2, GRAY, "l")

    # right panel
    right_panel(c)
    cm.txt(c, 310, 262, "四门分配（IC10 CD4081）", 8.6, INK, "l", bold=True)
    rows = [("门", "输入", "输出", "作用"),
            ("A", "1,2", "3", "RST_S"), ("B", "4,5", "6", "RST_M"),
            ("C", "8,9", "10", "RST_H"), ("D", "11,12", "13", "SEC_CLK")]
    table(c, 310, 255, [8, 14, 12, 30], rows, size=5.4, rh=4.4)
    cm.txt(c, 310, 224, "暂停真值表", 7.4, INK, "l", bold=True)
    rows = [("PAUSE_EN", "OSC_OUT", "SEC_CLK", "状态"),
            ("1", "1Hz", "1Hz", "走时"), ("1", "0", "0", "正常"),
            ("0", "1Hz", "0", "暂停"), ("0", "0", "0", "暂停")]
    table(c, 310, 217, [20, 16, 16, 14], rows, size=5.2, rh=4.4)
    cm.txt(c, 310, 190, "校时操作步骤", 7.4, INK, "l", bold=True)
    steps = ["1. 按住 K4 暂停（SEC_CLK=0，秒停走）；",
             "2. 按 K1 调秒：每松一次 +1 秒；",
             "3. 按 K2 调分：每松一次 +1 分，",
             "   同时经 RST_S 进位（分满 60 自动清零）；",
             "4. 按 K3 调时：每松一次 +1 时，",
             "   24 进制自动复位；",
             "5. 松开 K4，时钟从当前时刻继续走。"]
    for i, t in enumerate(steps):
        cm.txt(c, 310, 182 - i * 5.6, t, 5.2, GRAY, "l")
    cm.txt(c, 310, 138, "按键说明", 7.4, INK, "l", bold=True)
    for i, t in enumerate(["K1~K4 为轻触按键，一端接 +5V、",
                           "另一端接网络节点，按下为高；",
                           "K1 的 R_S1、K2 的 R_M1 同时起下拉",
                           "作用，保证松开时为低电平。",
                           "任务书 5 只按键中 K5 备用（未用），",
                           "可留作总清或背光开关。"]):
        cm.txt(c, 310, 130 - i * 5.6, t, 5.2, GRAY, "l")
    cm.txt(c, 310, 90, "与框图对应", 7.4, INK, "l", bold=True)
    for i, t in enumerate(["框图第 4 层“校时电路”方框；", "原图仅画“门电路和开关”，本页展开为",
                           "CD4081 四门 + 4 键 + 4 LED 的完整电路。"]):
        cm.txt(c, 310, 82 - i * 5.6, t, 5.2, GRAY, "l")
    cm.txt(c, 12, 3.2, "校时电路 3/8：IC10 CD4081 四门 + K1~K4 + 冒号 LED", 5.8, GRAY, "l")
    cm.txt(c, PW - 12, 3.2, "数字电子钟 · 图3", 5.8, GRAY, "r")


# ---------------------------------------------------------------------
# Pages 4-6: counters
# ---------------------------------------------------------------------
def draw_counter_page(c, key):
    mod = cm.MODULES[key]
    sheet = {"sec": 4, "min": 5, "hour": 6}[key]
    cm.page_border(c, mod["title"], mod["subtitle"], sheet, 8)
    cm.draw_channel_row(c, 196, mod["channels"][0])
    cm.draw_channel_row(c, 136, mod["channels"][1])
    cm.draw_counter_block(c, mod, y=64, h=66)
    cm.draw_gate_box(c, mod)
    cm.draw_setting_box(c, mod)
    # right panel
    right_panel(c)
    cm.txt(c, 310, 262, "模块接口与说明", 9.0, INK, "l", bold=True)
    cm.txt(c, 310, 254, f'{mod["short"]}  {mod["range"]}  |  连接器 {mod["gate"]["conn"]}', 6.4, BLUE, "l", bold=True)
    yy = 245
    for pin, sig, direction, desc in mod["iface"]:
        cm.rect(c, 310, yy - 10, 96, 10, stroke=HexFill("#D0D0D0"), fill=WHITE, lw=0.2)
        cm.txt(c, 312, yy - 4.0, pin, 5.6, GRAY, "l")
        cm.txt(c, 320, yy - 4.0, sig, 5.8, INK, "l", bold=True)
        cm.txt(c, 352, yy - 4.0, direction, 5.4, BLUE, "l")
        cm.txt(c, 368, yy - 4.0, desc, 4.7, GRAY, "l")
        yy -= 10
    cm.txt(c, 310, 176, "计数 / 复位说明", 7.2, INK, "l", bold=True)
    for i, t in enumerate(mod["notes"]):
        cm.txt(c, 310, 169 - i * 6.8, t, 5.4, GRAY, "l")
    # state / reset table
    cm.txt(c, 310, 112, "复位条件表", 7.2, INK, "l", bold=True)
    if key == "sec":
        rows = [("十位 S2", "复位", "RST_S"),
                ("6（0110）", "S2_B=S2_C=1", "清 S1/S2")]
    elif key == "min":
        rows = [("十位 M2", "复位", "RST_M"),
                ("6（0110）", "M2_B=M2_C=1", "清 M1/M2")]
    else:
        rows = [("H2=2 且 H1=4", "复位", "RST_H"),
                ("H2=2,H1=4", "H2_B=H1_C=1", "清 H1/H2")]
    table(c, 310, 105, [34, 34, 28], rows, size=5.2, rh=4.6)
    cm.txt(c, 310, 88, "计数序列", 7.2, INK, "l", bold=True)
    if key == "hour":
        seq = "00→01→…→09→10→…→19→20→21→22→23→00"
    else:
        seq = "00→01→…→09→10→…→59→00（60 进制）"
    cm.txt(c, 310, 80, seq, 5.2, GRAY, "l")
    cm.txt(c, 310, 66, "模块组成", 7.2, INK, "l", bold=True)
    comp = [f'{mod["ic"]} CD4518（A/B 两个计数器）',
            f'{mod["channels"][0]["ic"]}/{mod["channels"][1]["ic"]} CD4543 译码',
            f'{mod["channels"][0]["ds"]}/{mod["channels"][1]["ds"]} CL5011AH 数码管',
            "14 只 220Ω 段电阻",
            f'{mod["setting"]["button"]} 及校时网络']
    for i, t in enumerate(comp):
        cm.txt(c, 310, 59 - i * 6.0, "· " + t, 5.3, GRAY, "l")
    cm.txt(c, 310, 26, "CD4081 的四个门同片，实物集中在主控板；", 5.1, GRAY, "l")
    cm.txt(c, 310, 20, "本页虚线门为逻辑示意，经连接器往返。", 5.1, GRAY, "l")
    cm.txt(c, 12, 3.2, f'{mod["short"]} 电路图 {sheet}/8', 5.8, GRAY, "l")
    cm.txt(c, PW - 12, 3.2, f"数字电子钟 · 图{sheet}", 5.8, GRAY, "r")


# ---------------------------------------------------------------------
# Page 7: decoder + display
# ---------------------------------------------------------------------
def draw_decoder_page(c):
    cm.page_border(c, "数字电子钟  译码显示电路（CD4543 ×6 + CL5011AH ×6）",
                   "对应整机框图“译码器 + 数码管显示”  |  IC4~IC9 CD4543  |  DS1~DS6 CL5011AH 共阴  |  42 只 220Ω 限流",
                   7, 8)
    # detailed channel
    cm.rect(c, 12, 122, 288, 140, stroke=INK, fill=WHITE, lw=0.4, r=1.0)
    cm.txt(c, 16, 256, "单通道详细电路（以秒个位 DS6 / IC9 为例，其余 5 路相同）", 8.0, INK, "l", bold=True)
    # CD4543 box
    bx, by, bw, bh = 46, 150, 72, 92
    cm.rect(c, bx, by, bw, bh, stroke=INK, fill=PALE2, lw=0.45, r=0.8)
    cm.txt(c, bx + bw / 2, by + bh - 7, "IC9  CD4543", 8.6, INK, "c", bold=True)
    cm.txt(c, bx + bw / 2, by + bh - 13, "BCD—七段锁存/译码/驱动", 5.4, GRAY, "c")
    # inputs
    ins = [(5, "A", "S1_A", 236), (3, "B", "S1_B", 224), (2, "C", "S1_C", 212), (4, "D", "S1_D", 200)]
    for pin, nm, nn, yy in ins:
        cm.line(c, [(bx, yy), (bx - 10, yy)], INK, 0.35)
        cm.txt(c, bx + 2, yy - 0.9, f"{nm} {pin}", 6.2, INK, "l")
        cm.net(c, bx - 10, yy, nn, "l", BLUE, 6.2)
    # controls
    ctrls = [(1, "LE", "+5V", "透明"), (6, "PH", "GND", "共阴"), (7, "BL", "GND", "正常")]
    for pin, nm, nn, note in ctrls:
        yy = 174 - (pin == 6) * 10 - (pin == 7) * 20
        cm.line(c, [(bx, yy), (bx - 10, yy)], INK, 0.35)
        cm.txt(c, bx + 2, yy - 0.9, f"{nm} {pin}", 6.2, INK, "l")
        if nn in ("+5V", "GND"):
            cm.txt(c, bx - 11, yy - 0.9, f"{nn}（{note}）", 5.2, RED if nn == "+5V" else GRAY, "r")
        else:
            cm.net(c, bx - 10, yy, nn, "l", BLUE, 6.0)
    # outputs
    dx, dy, dw, dh = 180, 150, 62, 92
    segs = [("a", 9), ("b", 10), ("c", 11), ("d", 12), ("e", 13), ("g", 14), ("f", 15)]
    for k, (sn, pin) in enumerate(segs):
        yy = 236 - k * 12
        cm.line(c, [(bx + bw, yy), (bx + bw + 6, yy)], INK, 0.35)
        cm.txt(c, bx + bw - 2, yy - 0.9, f"{sn} {pin}", 6.0, INK, "r")
        # resistor
        cm.line(c, [(bx + bw + 6, yy), (128, yy)], INK, 0.35)
        cm.rect(c, 128, yy - 1.3, 14, 2.6, stroke=INK, fill=WHITE, lw=0.3)
        cm.line(c, [(142, yy), (dx, yy)], INK, 0.35)
    cm.txt(c, 126, 246, "7×220Ω", 5.6, GRAY, "c")
    # display
    dx, dy, dw, dh = 180, 150, 62, 92
    cm.rect(c, dx, dy, dw, dh, stroke=INK, fill=WHITE, lw=0.45, r=1.0)
    cm.txt(c, dx + dw / 2, dy + dh + 2.0, "DS6  CL5011AH", 7.4, INK, "c", bold=True)
    cm.draw_seven_seg(c, dx + 16, dy + 14, w=30, h=58)
    # display pins
    for k, (sn, pin) in enumerate(segs):
        yy = 236 - k * 12
        cm.txt(c, 176, yy + 1.5, sn, 5.0, BLUE, "c")
    cm.txt(c, dx + dw / 2, dy + 6.0, "3、8 脚 COM → GND", 5.2, GRAY, "c")
    cm.line(c, [(dx + 10, dy), (dx + 10, dy - 6)], GRAY, 0.3)
    cm.gnd_symbol(c, dx + 10, dy - 6, label=False)
    # notes inside detail
    cm.txt(c, 16, 140, "BCD 输入 A/B/C/D = 计数器 Q0/Q1/Q2/Q3；LE=1 时输出直通（透明模式），PH=0 选共阴，BL=0 正常显示；5 脚 DP 悬空。",
           5.4, GRAY, "l")
    cm.txt(c, 16, 132, "CD4543 每段输出串 1 只 220Ω 限流电阻后接数码管段脚；6 路共 6×7 = 42 只 220Ω，余 8 只备用。",
           5.4, GRAY, "l")

    # 6-channel table
    cm.rect(c, 12, 12, 288, 104, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    cm.txt(c, 16, 109.5, "6 路译码显示通道一览", 7.6, INK, "l", bold=True)
    rows = [("位", "计数器输出", "译码器", "数码管", "BCD 网络", "段电阻"),
            ("时十位", "IC3 H2：Q0~Q3", "IC4 CD4543", "DS1 CL5011AH", "H2_A~H2_D", "7×220Ω"),
            ("时个位", "IC3 H1：Q0~Q3", "IC5 CD4543", "DS2 CL5011AH", "H1_A~H1_D", "7×220Ω"),
            ("分十位", "IC2 M2：Q0~Q3", "IC6 CD4543", "DS3 CL5011AH", "M2_A~M2_D", "7×220Ω"),
            ("分个位", "IC2 M1：Q0~Q3", "IC7 CD4543", "DS4 CL5011AH", "M1_A~M1_D", "7×220Ω"),
            ("秒十位", "IC1 S2：Q0~Q3", "IC8 CD4543", "DS5 CL5011AH", "S2_A~S2_D", "7×220Ω"),
            ("秒个位", "IC1 S1：Q0~Q3", "IC9 CD4543", "DS6 CL5011AH", "S1_A~S1_D", "7×220Ω")]
    yy = 101.0
    for i, r in enumerate(rows):
        col = INK if i == 0 else GRAY
        for ci, val in enumerate(r):
            cm.txt(c, [16, 44, 84, 126, 176, 224][ci], yy, val, 5.4, col, "l", bold=(i == 0))
        if i:
            cm.line(c, [(12, yy + 1.7), (300, yy + 1.7)], HexFill("#DDDDDD"), 0.18)
        yy -= 6.2
    cm.txt(c, 16, 50, "排列：DS1 DS2 : DS3 DS4 : DS5 DS6 = 时十/时个 : 分十/分个 : 秒十/秒个；冒号 4 只 LED 分别放在两处冒号位。",
           5.3, GRAY, "l")
    cm.txt(c, 16, 42, "数码管公共端：CL5011AH 的 3、8 脚均为 COM，接 GND；5 脚 DP 不用；段脚 7=a、6=b、4=c、2=d、1=e、9=f、10=g。",
           5.3, GRAY, "l")
    cm.txt(c, 16, 34, "亮度：220Ω 限流下每段约 10mA（5V、LED 压降约 2V）；如偏亮可统一加大到 330Ω（不影响逻辑）。",
           5.3, GRAY, "l")
    cm.txt(c, 16, 24, "译码器供电：IC4~IC9 的 16 脚 VDD→+5V，8 脚 VSS→GND，每片就近加 0.1µF 去耦（可选）。",
           5.3, GRAY, "l")

    # right panel
    right_panel(c)
    cm.txt(c, 310, 262, "CD4543 引脚", 8.4, INK, "l", bold=True)
    rows = [("脚", "名称", "接法"), ("1", "LE", "+5V 透明"),
            ("2", "C", "Q2"), ("3", "B", "Q1"), ("4", "D", "Q3"),
            ("5", "A", "Q0"), ("6", "PH", "GND 共阴"),
            ("7", "BL", "GND 正常"), ("8", "VSS", "GND"),
            ("9", "Qa", "a 段"), ("10", "Qb", "b 段"), ("11", "Qc", "c 段"),
            ("12", "Qd", "d 段"), ("13", "Qe", "e 段"), ("14", "Qg", "g 段"),
            ("15", "Qf", "f 段"), ("16", "VDD", "+5V")]
    table(c, 310, 255, [8, 20, 40], rows, size=5.0, rh=4.2)
    cm.txt(c, 310, 170, "CL5011AH 引脚", 7.6, INK, "l", bold=True)
    rows = [("脚", "段", "脚", "段"), ("1", "e", "6", "b"), ("2", "d", "7", "a"),
            ("3", "COM", "8", "COM"), ("4", "c", "9", "f"), ("5", "dp", "10", "g")]
    table(c, 310, 163, [10, 22, 10, 22], rows, size=5.2, rh=4.4)
    cm.txt(c, 310, 128, "说明", 7.4, INK, "l", bold=True)
    for i, t in enumerate(["· 共阴数码管，COM(3、8) 接 GND；",
                           "· dp(5) 本设计不用，悬空；",
                           "· 每段串 220Ω，共 42 只；",
                           "· LE 接高电平，BCD 变化立即显示；",
                           "· PH 接低选共阴；BL 接低正常亮；",
                           "· 段电阻靠近数码管排布，走线短。"]):
        cm.txt(c, 310, 120 - i * 5.6, t, 5.2, GRAY, "l")
    cm.txt(c, 310, 78, "与框图对应", 7.4, INK, "l", bold=True)
    for i, t in enumerate(["框图第 2、3 层“译码器 + 数码管", "显示”，三组共 6 位；本页给出单通道",
                           "详细电路与 6 路对照表。"]):
        cm.txt(c, 310, 70 - i * 5.6, t, 5.2, GRAY, "l")
    cm.txt(c, 12, 3.2, "译码显示电路 7/8：IC4~IC9 CD4543 + DS1~DS6 CL5011AH", 5.8, GRAY, "l")
    cm.txt(c, PW - 12, 3.2, "数字电子钟 · 图7", 5.8, GRAY, "r")


# ---------------------------------------------------------------------
# Page 8: wiring
# ---------------------------------------------------------------------
def draw_wiring_page(c):
    cm.page_border(c, "数字电子钟  整机接线图（按框图模块分区）",
                   "主控/秒脉冲板（IC11 + IC10 + K4 + LED） ↔ 秒板 / 分板 / 时板  |  J1~J3 6 针连接器  |  J0 电源  |  板内 BCD / 七段排线",
                   8, 8)
    # main board
    cm.rect(c, 15, 185, 390, 82, stroke=INK, fill=WHITE, lw=0.45, r=1.0)
    cm.txt(c, 19, 262, "主控 / 秒脉冲板", 9.5, INK, "l", bold=True)
    cm.txt(c, 19, 256, "IC11 NE555 + IC10 CD4081 + K4 暂停 + 4 只冒号 LED + J0 电源", 6.0, GRAY, "l")
    blocks = [
        (22, "IC11 NE555", ["1Hz 振荡", "R_A 220Ω", "RP1 100K→72K", "C1 10µF / C2 10nF", "输出 OSC_OUT"]),
        (130, "IC10 CD4081（四门同片）", ["A: S2_B·S2_C→RST_S", "B: M2_B·M2_C→RST_M",
                                       "C: H2_B·H1_C→RST_H", "D: OSC_OUT·PAUSE_EN→SEC_CLK", "14→+5V，7→GND"]),
        (288, "暂停 / 冒号 LED", ["K4 + 1K 上拉", "PAUSE_EN：常态高", "按住 K4 → 低", "4×LED：+5V→220Ω→", "阳极，阴极→OSC_OUT"]),
    ]
    for bx, title, lines in blocks:
        cm.rect(c, bx, 194, 108, 55, stroke=GRAY, fill=PALE2, lw=0.3, r=0.6)
        cm.txt(c, bx + 54, 242, title, 6.4, INK, "c", bold=True)
        for i, t in enumerate(lines):
            cm.txt(c, bx + 54, 234 - i * 6.4, t, 5.2, GRAY, "c")
    # power entry J0
    cm.rect(c, 348, 250, 54, 11, stroke=RED, fill=WHITE, lw=0.35, r=0.5)
    cm.txt(c, 375, 254.0, "J0  +5V / GND", 5.8, RED, "c", bold=True)
    # modules
    mods = [
        ("秒模块", 15, "J1", "IC1 CD4518", "IC8/IC9 CD4543", "DS5/DS6", "K1 秒+ / R_S1 100K",
         ["J1-3 SEC_CLK", "J1-4 RST_S", "J1-5 S2_B", "J1-6 S2_C"]),
        ("分模块", 150, "J2", "IC2 CD4518", "IC6/IC7 CD4543", "DS3/DS4", "K2 分+ / D3 / R_M1 100K",
         ["J2-3 RST_S", "J2-4 RST_M", "J2-5 M2_B", "J2-6 M2_C"]),
        ("时模块", 285, "J3", "IC3 CD4518", "IC4/IC5 CD4543", "DS1/DS2", "K3 时+ / D4 / R_H1 220K",
         ["J3-3 RST_M", "J3-4 RST_H", "J3-5 H2_B", "J3-6 H1_C"]),
    ]
    for name, mx, j, ic, dec, ds, setn, nets in mods:
        cm.rect(c, mx, 78, 120, 80, stroke=INK, fill=WHITE, lw=0.45, r=1.0)
        cm.txt(c, mx + 60, 152, name, 9.0, INK, "c", bold=True)
        cm.txt(c, mx + 60, 146, ic, 6.0, GRAY, "c")
        cm.txt(c, mx + 60, 140, dec, 6.0, GRAY, "c")
        cm.txt(c, mx + 60, 134, ds, 6.0, GRAY, "c")
        cm.txt(c, mx + 60, 128, setn, 5.2, GRAY, "c")
        for i, t in enumerate(nets):
            cm.txt(c, mx + 60, 118 - i * 6.0, t, 5.2, BLUE if i < 2 else INK, "c")
        cm.draw_connector(c, mx + 60, 158, 6, 5.0, j, up=True)
    # control headers + wires
    for idx, cx in enumerate([75, 210, 345]):
        cm.draw_connector(c, cx, 185, 6, 5.0, f"J{idx + 1}", up=False)
        for k in range(6):
            px = cx - 12.5 + k * 5.0
            cm.line(c, [(px, 185), (px, 158)], GRAY, 0.35)
    # power bus
    cm.line(c, [(12, 70), (408, 70)], RED, 0.6)
    cm.txt(c, 14, 72.0, "+5V", 5.8, RED, "l")
    cm.line(c, [(12, 66), (408, 66)], INK, 0.6)
    cm.txt(c, 14, 62.0, "GND", 5.8, GRAY, "l")
    cm.txt(c, 210, 72.0, "J1/J2/J3 的 1 脚 +5V、2 脚 GND 均并联到电源母线；J0 为电源输入。", 5.2, GRAY, "c")
    # table
    cm.rect(c, 15, 10, 390, 48, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    cm.txt(c, 19, 53.0, "连接器引脚定义与板内连线", 7.2, INK, "l", bold=True)
    tables = [
        ("J1（主控↔秒板）", [("1", "+5V", "电源"), ("2", "GND", "地"),
                            ("3", "SEC_CLK", "主控→秒"), ("4", "RST_S", "主控→秒"),
                            ("5", "S2_B", "秒→主控"), ("6", "S2_C", "秒→主控")]),
        ("J2（主控↔分板）", [("1", "+5V", "电源"), ("2", "GND", "地"),
                            ("3", "RST_S", "主控→分（进位）"), ("4", "RST_M", "主控→分（清零）"),
                            ("5", "M2_B", "分→主控"), ("6", "M2_C", "分→主控")]),
        ("J3（主控↔时板）", [("1", "+5V", "电源"), ("2", "GND", "地"),
                            ("3", "RST_M", "主控→时（进位）"), ("4", "RST_H", "主控→时（清零）"),
                            ("5", "H2_B", "时→主控"), ("6", "H1_C", "时→主控")]),
    ]
    for ti, (title, rows) in enumerate(tables):
        tx = 19 + ti * 128
        cm.txt(c, tx, 45.0, title, 5.8, BLUE, "l", bold=True)
        yy = 39.0
        for pin, sig, desc in rows:
            cm.txt(c, tx, yy, pin, 5.0, GRAY, "l")
            cm.txt(c, tx + 7, yy, sig, 5.2, INK, "l", bold=True)
            cm.txt(c, tx + 38, yy, desc, 4.8, GRAY, "l")
            yy -= 4.5
    cm.txt(c, 19, 13.0, "板内：计数器 Q0~Q3 → 同板 CD4543 A~D（4 线）；CD4543 Qa~Qg → 220Ω → 数码管 a~g（7 线）；共阴 3、8 脚 → GND。",
           5.0, GRAY, "l")
    cm.txt(c, 12, 3.2, "整机接线图 8/8：按框图分区的板间与板内连接", 5.8, GRAY, "l")
    cm.txt(c, PW - 12, 3.2, "数字电子钟 · 图8", 5.8, GRAY, "r")


def main():
    out = "/workspace/out/数字电子钟_按框图展开.pdf"
    c = cv.Canvas(out, pagesize=landscape(A3))
    c.setTitle("数字电子钟 按整机框图展开的 8 页电路图")
    c.setAuthor("数字电子技术课程设计")
    pages = [draw_block_page, draw_555_page, draw_setting_page,
             lambda cc: draw_counter_page(cc, "sec"),
             lambda cc: draw_counter_page(cc, "min"),
             lambda cc: draw_counter_page(cc, "hour"),
             draw_decoder_page, draw_wiring_page]
    for fn in pages:
        fn(c)
        c.showPage()
    c.save()
    print("wrote", out)


if __name__ == "__main__":
    main()
