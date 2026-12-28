# -*- coding: utf-8 -*-
"""Pages for the digital clock schematic/wiring PDF."""
import sys
sys.path.insert(0, "/workspace/.build")
from clock_helpers import *  # noqa
from clock_helpers import (mm, W, H, PW, PH, INK, DARK, GRAY, LIGHTGRAY, PALE, PALE2,
                           RED, BLUE, GREEN, ORANGE, PURPLE, WHITE,
                           txt, line, rect, dot, net, resistor_h, resistor_v, cap_v,
                           diode_h, led_v, button_h, gnd_symbol, vcc_symbol, and_gate,
                           page_border, section_title, FONT, pdfmetrics)


def draw_seven_seg(c, x, y, w=14, h=21, color=DARK, lw=1.15):
    def seg(pts):
        line(c, pts, color, lw, cap=1)
    xl, xr = x + 1.0, x + w - 1.0
    yb, ym, yt = y + 1.0, y + h / 2, y + h - 1.0
    seg([(xl + 1.2, yt), (xr - 1.2, yt)])
    seg([(xr, yt - 1.2), (xr, ym + 0.8)])
    seg([(xr, ym - 0.8), (xr, yb + 1.2)])
    seg([(xl + 1.2, yb), (xr - 1.2, yb)])
    seg([(xl, yb + 1.2), (xl, ym - 0.8)])
    seg([(xl, ym + 0.8), (xl, yt - 1.2)])
    seg([(xl + 1.2, ym), (xr - 1.2, ym)])
    txt(c, x + w / 2, yt + 0.5, "a", 4.8, GRAY, "c")
    txt(c, xr + 1.0, yt - 4.2, "b", 4.8, GRAY, "l")
    txt(c, xr + 1.0, yb + 3.0, "c", 4.8, GRAY, "l")
    txt(c, xl - 1.0, yb + 3.0, "e", 4.8, GRAY, "r")
    txt(c, xl - 1.0, yt - 4.2, "f", 4.8, GRAY, "r")
    txt(c, x + w / 2 + 2.0, ym + 0.6, "g", 4.8, GRAY, "l")


def draw_display_column(c, col):
    x = col["x"]
    w = 58
    dx, dy, dw, dh = x + 17, 240, 24, 24
    rect(c, dx, dy, dw, dh, stroke=INK, fill=WHITE, lw=0.35, r=1.2)
    draw_seven_seg(c, dx + 5, dy + 1.8, w=14, h=20.4)
    txt(c, x + w / 2, 266.8, f'{col["ds"]}  {col["digit"]}', 8.2, INK, "c", bold=True)
    seg_names = ["a", "b", "c", "d", "e", "f", "g"]
    seg_pins = [7, 6, 4, 2, 1, 9, 10]
    xs = [x + 6.5 + j * 7.2 for j in range(7)]
    for j, (sn, sp) in enumerate(zip(seg_names, seg_pins)):
        xx = xs[j]
        line(c, [(xx, dy), (xx, 232.0)], INK, 0.3)
        txt(c, xx, dy + 1.6, str(sp), 5.0, GRAY, "c")
        # resistor body 222..230
        rect(c, xx - 1.3, 222.0, 2.6, 7.0, stroke=INK, fill=WHITE, lw=0.3)
        line(c, [(xx, 229.0), (xx, 232.0)], INK, 0.3)
        line(c, [(xx, 222.0), (xx, 218.0)], INK, 0.3)
    # common pins label at right side
    txt(c, dx + dw + 1.5, 247.0, "3,8", 5.2, GRAY, "l")
    txt(c, dx + dw + 1.5, 243.2, "→GND", 5.2, GRAY, "l")
    # decoder block
    bx, by, bw, bh = x + 1.5, 188, 55, 32
    rect(c, bx, by, bw, bh, stroke=INK, fill=PALE2, lw=0.45, r=1.0)
    txt(c, bx + bw / 2, by + bh - 9.0, f'{col["ic"]}  CD4543', 7.8, INK, "c", bold=True)
    txt(c, bx + bw / 2, by + bh - 12.8, f'{col["digit"]} 译码', 5.8, GRAY, "c")
    for j, (sn, sp) in enumerate(zip(seg_names, seg_pins)):
        xx = xs[j]
        qpin = [9, 10, 11, 12, 13, 15, 14][j]
        txt(c, xx, by + bh - 3.4, sn, 5.2, BLUE, "c")
        txt(c, xx, by + bh - 6.8, str(qpin), 4.9, GRAY, "c")
    in_labels = [("A", 5, col["nets"][0]), ("B", 3, col["nets"][1]),
                 ("C", 2, col["nets"][2]), ("D", 4, col["nets"][3])]
    in_xs = [x + 10, x + 22, x + 34, x + 46]
    for (letter, pin, nn), xx in zip(in_labels, in_xs):
        line(c, [(xx, by), (xx, by - 5.0)], INK, 0.3)
        txt(c, xx, by + 2.2, f"{letter} {pin}", 5.6, INK, "c")
        net(c, xx, by - 5.0, nn, "d", BLUE, 6.0)


def draw_schematic_page1(c):
    page_border(c, "数字电子钟  电路原理图（1/2）",
                "译码显示电路与计数电路  |  CD4543×6 + CL5011AH×6  |  CD4518×3  |  +5V 供电  |  24 小时制",
                1, 4)
    # ---------------- display ----------------
    section_title(c, 10, 272.5, "一、译码显示电路（IC4~IC9：CD4543×6；DS1~DS6：CL5011AH×6，共阴）")
    cols = [
        {"x": 10,  "ic": "IC4", "ds": "DS1", "digit": "H2", "label": "时十位", "nets": ["H2_A", "H2_B", "H2_C", "H2_D"]},
        {"x": 70,  "ic": "IC5", "ds": "DS2", "digit": "H1", "label": "时个位", "nets": ["H1_A", "H1_B", "H1_C", "H1_D"]},
        {"x": 144, "ic": "IC6", "ds": "DS3", "digit": "M2", "label": "分十位", "nets": ["M2_A", "M2_B", "M2_C", "M2_D"]},
        {"x": 204, "ic": "IC7", "ds": "DS4", "digit": "M1", "label": "分个位", "nets": ["M1_A", "M1_B", "M1_C", "M1_D"]},
        {"x": 278, "ic": "IC8", "ds": "DS5", "digit": "S2", "label": "秒十位", "nets": ["S2_A", "S2_B", "S2_C", "S2_D"]},
        {"x": 338, "ic": "IC9", "ds": "DS6", "digit": "S1", "label": "秒个位", "nets": ["S1_A", "S1_B", "S1_C", "S1_D"]},
    ]
    for col in cols:
        draw_display_column(c, col)

    # colon LEDs in gaps
    for idx, cx in enumerate([136, 270], start=1):
        txt(c, cx, 266.0, f"冒号{idx}", 6.0, GRAY, "c")
        txt(c, cx, 260.5, "+5V", 5.2, RED, "c")
        line(c, [(cx - 5, 258.8), (cx + 5, 258.8)], RED, 0.35)
        for xx in [cx - 4.0, cx + 4.0]:
            line(c, [(xx, 258.8), (xx, 256.0)], RED, 0.3)
            rect(c, xx - 1.2, 249.0, 2.4, 7.0, stroke=INK, fill=WHITE, lw=0.3)
            line(c, [(xx, 256.0), (xx, 256.0)], RED, 0.3)
            line(c, [(xx, 249.0), (xx, 246.5)], INK, 0.3)
            led_v(c, xx, 242.5, color=RED)
            line(c, [(xx, 239.3), (xx, 235.5)], INK, 0.3)
        line(c, [(cx - 4, 235.5), (cx + 4, 235.5)], INK, 0.3)
        net(c, cx, 235.5, "OSC_OUT", "d", BLUE, 5.8)
    # notes
    txt(c, 10, 174.5,
        "CD4543 控制端（IC4~IC9 相同）：1脚 LE→+5V（透明）；6脚 PH→GND（共阴）；7脚 BL→GND（不消隐）；16脚 VDD→+5V；8脚 VSS→GND。",
        6.3, GRAY, "l")
    txt(c, 10, 169.5,
        "每位数码管 a~g 七段各串 1 只 220Ω（共 42 只）；数码管 3、8 脚为公共阴极→GND；5 脚 DP 不用。冒号 LED：+5V→220Ω→LED阳极，阴极→OSC_OUT。",
        6.3, GRAY, "l")

    # ---------------- counters ----------------
    section_title(c, 10, 162.5, "二、计数电路（IC1~IC3：CD4518×3；每片含 A/B 两个同步 BCD 加计数器）")
    counter_blocks = [
        {"x": 14, "ic": "IC3", "name": "时计数器（24进制）",
         "A": {"title": "A 时个位 H1", "cp0": "GND", "cp1": "H1_CP", "mr": "RST_H",
               "q": ["H1_A", "H1_B", "H1_C", "H1_D"]},
         "B": {"title": "B 时十位 H2", "cp0": "GND", "cp1": "H1_D", "mr": "RST_H",
               "q": ["H2_A", "H2_B", "H2_C", "NC"]}},
        {"x": 148, "ic": "IC2", "name": "分计数器（60进制）",
         "A": {"title": "A 分个位 M1", "cp0": "GND", "cp1": "M1_CP", "mr": "RST_M",
               "q": ["M1_A", "M1_B", "M1_C", "M1_D"]},
         "B": {"title": "B 分十位 M2", "cp0": "GND", "cp1": "M1_D", "mr": "RST_M",
               "q": ["M2_A", "M2_B", "M2_C", "NC"]}},
        {"x": 282, "ic": "IC1", "name": "秒计数器（60进制）",
         "A": {"title": "A 秒个位 S1", "cp0": "SEC_CP", "cp1": "+5V", "mr": "RST_S",
               "q": ["S1_A", "S1_B", "S1_C", "S1_D"]},
         "B": {"title": "B 秒十位 S2", "cp0": "GND", "cp1": "S1_D", "mr": "RST_S",
               "q": ["S2_A", "S2_B", "S2_C", "NC"]}},
    ]
    for cb in counter_blocks:
        x = cb["x"]
        rect(c, x, 69, 120, 88, stroke=INK, fill=WHITE, lw=0.45, r=1.2)
        txt(c, x + 60, 151.0, f'{cb["ic"]}  CD4518  {cb["name"]}', 8.0, INK, "c", bold=True)
        txt(c, x + 116, 146.0, "VDD 16→+5V   VSS 8→GND", 5.2, GRAY, "r")
        for key, yy, hh in [("A", 113, 32), ("B", 73, 32)]:
            sub = cb[key]
            rect(c, x + 4, yy, 112, hh, stroke=GRAY, fill=PALE, lw=0.3, r=0.8)
            txt(c, x + 7, yy + hh - 4.8, sub["title"], 6.3, BLUE, "l", bold=True)
            # vertical divider
            line(c, [(x + 57, yy + 2), (x + 57, yy + hh - 2)], LIGHTGRAY, 0.2)
            if key == "A":
                in_ys = [yy + hh - 10.5, yy + hh - 17.0, yy + hh - 23.5]
                out_ys = [yy + hh - 9.5, yy + hh - 15.5, yy + hh - 21.5, yy + hh - 27.5]
            else:
                in_ys = [yy + hh - 10.5, yy + hh - 17.0, yy + hh - 23.5]
                out_ys = [yy + hh - 9.5, yy + hh - 15.5, yy + hh - 21.5, yy + hh - 27.5]
            in_rows = [(1, "CP0", sub["cp0"]), (2, "CP1", sub["cp1"]),
                       (7 if key == "A" else 15, "MR", sub["mr"])]
            for (pin, nm, nn), yy2 in zip(in_rows, in_ys):
                txt(c, x + 7, yy2 - 0.7, f"{pin}  {nm}", 5.8, INK, "l")
                line(c, [(x + 23, yy2), (x + 27, yy2)], INK, 0.25)
                net(c, x + 27, yy2, nn, "r", BLUE, 6.0)
            qpins = [3, 4, 5, 6] if key == "A" else [11, 12, 13, 14]
            for j, ((pin, nn), yy2) in enumerate(zip(zip(qpins, sub["q"]), out_ys)):
                txt(c, x + 62, yy2 - 0.7, f"Q{j}  {pin}", 5.8, INK, "l")
                line(c, [(x + 78, yy2), (x + 82, yy2)], INK, 0.25)
                if nn == "NC":
                    txt(c, x + 84, yy2 - 0.7, "NC", 5.8, LIGHTGRAY, "l")
                else:
                    net(c, x + 82, yy2, nn, "r", BLUE, 6.0)
    txt(c, 12, 63.0,
        "级联关系：A 的 Q3（8/9 位输出）→ B 的 CP1；B 的 Q3 不用（NC）。A/B 的 MR 同接本组复位网络；Q0~Q3 对应 BCD 码 A~D（Q0 为最低位）。",
        6.3, GRAY, "l")
    txt(c, 12, 57.5,
        "同名蓝色网络标号表示电气连接；IC1 秒个位 CP0=SEC_CP、CP1=+5V；其余个位/十位 CP0=GND，用 CP1 下降沿计数。",
        6.3, GRAY, "l")
    # bottom info panel
    rect(c, 10, 9, 398, 44, stroke=INK, fill=WHITE, lw=0.3, r=1.0)
    txt(c, 14, 48.0, "计数/复位关系表", 7.0, INK, "l", bold=True)
    # table header
    cols = [14, 48, 92, 170, 270]
    headers = ["位", "计数范围", "进位 / 复位条件", "说明"]
    for xx, hh in zip(cols, headers):
        txt(c, xx, 42.5, hh, 6.0, BLUE, "l", bold=True)
    rows = [
        ("S1 秒个位", "0 ~ 9", "Q3 由 1→0（9→0）", "Q3 下降沿送入 S2 的 CP1，秒十位 +1"),
        ("S2 秒十位", "0 ~ 5", "S2=6（Q2=1、Q1=1）→ RST_S", "RST_S 清 S1/S2；RST_S↓ 经 D3 使分个位 +1"),
        ("M1 分个位", "0 ~ 9", "Q3 由 1→0（9→0）", "Q3 下降沿送入 M2 的 CP1，分十位 +1"),
        ("M2 分十位", "0 ~ 5", "M2=6（Q2=1、Q1=1）→ RST_M", "RST_M 清 M1/M2；RST_M↓ 经 D4 使时个位 +1"),
        ("H1 时个位", "0 ~ 9", "Q3 由 1→0（9→0）", "Q3 下降沿送入 H2 的 CP1，时十位 +1"),
        ("H2 时十位", "0 ~ 2", "H2=2（Q1=1）且 H1=4（Q2=1）→ RST_H", "RST_H 清 H1/H2，实现 24 小时制回 00"),
    ]
    for i, (a, b, cnd, d) in enumerate(rows):
        yy = 36.5 - i * 4.8
        txt(c, cols[0], yy, a, 5.5, INK, "l")
        txt(c, cols[1], yy, b, 5.5, INK, "l")
        txt(c, cols[2], yy, cnd, 5.5, INK, "l")
        txt(c, cols[3], yy, d, 5.5, GRAY, "l")
    # right function table
    line(c, [(352, 13), (352, 49)], LIGHTGRAY, 0.25)
    txt(c, 358, 48.0, "CD4518 功能表", 6.8, INK, "l", bold=True)
    txt(c, 358, 42.0, "CP0↑ 且 CP1=H：计数", 5.5, INK, "l")
    txt(c, 358, 37.0, "CP1↓ 且 CP0=L：计数", 5.5, INK, "l")
    txt(c, 358, 32.0, "MR=H：异步清零", 5.5, INK, "l")
    txt(c, 358, 27.0, "Q0~Q3：8421 BCD 输出", 5.5, GRAY, "l")
    txt(c, 358, 22.0, "Q3 为最高位（权 8）", 5.5, GRAY, "l")
    txt(c, 358, 17.0, "B/C 为 Q1/Q2（权 2/4）", 5.5, GRAY, "l")
    txt(c, 12, 3.2, "原理图 1/2：显示与计数", 5.8, GRAY, "l")
    txt(c, PW - 12, 3.2, "数字电子钟 · 图1", 5.8, GRAY, "r")


def draw_schematic_page2(c):
    page_border(c, "数字电子钟  电路原理图（2/2）",
                "秒脉冲发生器、复位/门控逻辑与校时/暂停电路  |  NE555×1  |  CD4081×1  |  1N4148×2  |  按键×4（K5备用）",
                2, 4)
    # ================= 555 =================
    section_title(c, 10, 272.5, "三、秒脉冲发生器（IC11：NE555 多谐振荡器，输出 1Hz）")
    rect(c, 10, 100, 190, 166, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    # rails
    line(c, [(20, 258), (190, 258)], RED, 0.6)
    txt(c, 22, 259.3, "+5V", 6.2, RED, "l")
    line(c, [(20, 112), (190, 112)], INK, 0.6)
    txt(c, 22, 108.5, "GND", 6.2, GRAY, "l")
    # IC box
    ix, iy, iw, ih = 70, 160, 60, 60
    rect(c, ix, iy, iw, ih, stroke=INK, fill=PALE2, lw=0.5, r=1.2)
    txt(c, ix + iw / 2, iy + ih - 7.0, "NE555", 10, INK, "c", bold=True)
    txt(c, ix + iw / 2, iy + ih - 12.0, "IC11", 6.0, GRAY, "c")
    # left pins 1-4
    for ypin, pin, nm in [(170, 1, "GND"), (185, 2, "TRIG"), (200, 3, "OUT"), (215, 4, "RESET")]:
        line(c, [(ix, ypin), (ix - 10.0, ypin)], INK, 0.35)
        txt(c, ix + 2.0, ypin - 0.8, f"{pin}  {nm}", 6.4, INK, "l")
    # right pins 5-8
    for ypin, pin, nm in [(170, 5, "CTRL"), (185, 6, "THRES"), (200, 7, "DISCH"), (215, 8, "VCC")]:
        line(c, [(ix + iw, ypin), (ix + iw + 10.0, ypin)], INK, 0.35)
        txt(c, ix + iw - 2.0, ypin - 0.8, f"{nm}  {pin}", 6.4, INK, "r")
    # pin1 GND
    line(c, [(ix - 10, 170), (48, 170), (48, 112)], INK, 0.35)
    dot(c, 48, 112)
    # pin4 RESET to +5V
    line(c, [(ix - 10, 215), (48, 215), (48, 258)], INK, 0.35)
    dot(c, 48, 258)
    # pin3 OUT
    line(c, [(ix - 10, 200), (36, 200)], INK, 0.35)
    net(c, 36, 200, "OSC_OUT", "l", BLUE, 7.0)
    txt(c, 22, 195.0, "1Hz 输出", 5.8, GRAY, "l")
    # pin8 VCC
    line(c, [(ix + iw + 10, 215), (184, 215), (184, 258)], INK, 0.35)
    dot(c, 184, 258)
    # R_A 220 between +5V and DISCH node
    ra_x = 150
    line(c, [(ra_x, 258), (ra_x, 245)], INK, 0.35)
    rect(c, ra_x - 2.0, 226, 4.0, 19, stroke=INK, fill=WHITE, lw=0.35)
    txt(c, ra_x + 4.0, 238, "R_A", 6.4, GRAY, "l")
    txt(c, ra_x + 4.0, 233, "220Ω", 6.4, INK, "l")
    line(c, [(ra_x, 226), (ra_x, 210)], INK, 0.35)
    dot(c, ra_x, 210)
    line(c, [(ix + iw + 10, 200), (ra_x, 200), (ra_x, 210)], INK, 0.35)
    # R_B pot between node 210 and node 175
    rect(c, ra_x - 2.2, 180, 4.4, 22, stroke=INK, fill=WHITE, lw=0.35)
    line(c, [(ra_x, 210), (ra_x, 202)], INK, 0.35)
    line(c, [(ra_x, 180), (ra_x, 175)], INK, 0.35)
    # pot arrow
    line(c, [(ra_x + 10, 191), (ra_x + 2.5, 191)], INK, 0.35)
    line(c, [(ra_x + 2.5, 191), (ra_x + 5.0, 193.0)], INK, 0.35)
    line(c, [(ra_x + 2.5, 191), (ra_x + 5.0, 189.0)], INK, 0.35)
    txt(c, ra_x + 12, 194.5, "RP1 100K 电位器", 6.4, INK, "l")
    txt(c, ra_x + 12, 189.0, "调至 R_B≈72K（1Hz）", 6.0, GRAY, "l")
    dot(c, ra_x, 175)
    # pin6 THRES to node 175 (route below R_B)
    line(c, [(ix + iw + 10, 185), (140, 185), (140, 175), (ra_x, 175)], INK, 0.35)
    # pin2 TRIG tie to TH via net label
    line(c, [(ix - 10, 185), (56, 185)], INK, 0.35)
    net(c, 56, 185, "TH", "l", BLUE, 6.2)
    net(c, ra_x, 175, "TH", "d", BLUE, 6.2)
    # C1 10uF from node 175 to GND
    c1x = 172
    line(c, [(ra_x, 175), (c1x, 175), (c1x, 158)], INK, 0.35)
    cap_v(c, c1x, 148, "C1", "10µF", polar=True)
    line(c, [(c1x, 143.8), (c1x, 112)], INK, 0.35)
    dot(c, c1x, 112)
    # pin5 CTRL to C2 10nF to GND
    c2x = 184
    line(c, [(ix + iw + 10, 170), (c2x, 170), (c2x, 146)], INK, 0.35)
    cap_v(c, c2x, 138, "C2", "10nF")
    line(c, [(c2x, 133.8), (c2x, 112)], INK, 0.35)
    dot(c, c2x, 112)
    # notes
    txt(c, 16, 158, "T = 0.693 × (R_A + 2R_P) × C1", 6.6, INK, "l", bold=True)
    txt(c, 16, 151, "= 0.693 × (220Ω + 2×72K) × 10µF ≈ 1.00 s", 6.2, GRAY, "l")
    txt(c, 16, 143, "占空比 ≈ (R_A+R_P)/(R_A+2R_P) ≈ 50%", 6.0, GRAY, "l")
    txt(c, 16, 135, "C2 接 5 脚与地，稳定内部比较器基准；", 5.8, GRAY, "l")
    txt(c, 16, 130, "R_A 用 220Ω 可避免电位器调到 0 时放电电流过大。", 5.8, GRAY, "l")

    # ================= CD4081 =================
    section_title(c, 208, 272.5, "四、复位与门控逻辑（IC10：CD4081 四 2 输入与门）")
    rect(c, 208, 100, 200, 166, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 212, 258, "CD4081 引脚：14→+5V，7→GND；每个门 Y = A · B", 6.2, GRAY, "l")
    gates = [
        {"y": 226, "ins": ["S2_B", "S2_C"], "out": "RST_S", "pins": ("1", "2", "3"), "name": "60 秒复位：S2=6（0110）→ 清秒"},
        {"y": 191, "ins": ["M2_B", "M2_C"], "out": "RST_M", "pins": ("4", "5", "6"), "name": "60 分复位：M2=6（0110）→ 清分"},
        {"y": 156, "ins": ["H2_B", "H1_C"], "out": "RST_H", "pins": ("8", "9", "10"), "name": "24 时复位：H2=2、H1=4 → 清时"},
        {"y": 121, "ins": ["OSC_OUT", "PAUSE_EN"], "out": "SEC_CLK", "pins": ("11", "12", "13"), "name": "暂停门控：OSC_OUT · PAUSE_EN → 秒时钟"},
    ]
    for g in gates:
        gy = g["y"]
        gx = 300
        and_gate(c, gx, gy, 24, 18)
        # inputs
        for k, (yy, nn, pn) in enumerate(zip([gy + 4.5, gy + 13.5], g["ins"], g["pins"][:2])):
            line(c, [(gx, yy), (gx - 28, yy)], INK, 0.35)
            net(c, gx - 28, yy, nn, "l", BLUE, 6.8)
            txt(c, gx + 2, yy - 0.8, pn, 5.6, GRAY, "l")
        line(c, [(gx + 24, gy + 9), (gx + 34, gy + 9)], INK, 0.35)
        net(c, gx + 34, gy + 9, g["out"], "r", BLUE, 7.0)
        txt(c, gx + 12, gy + 20.5, g["name"], 6.2, GRAY, "c")
        txt(c, gx + 12, gy - 5.5, f'{g["pins"][0]},{g["pins"][1]} → {g["pins"][2]}', 5.4, LIGHTGRAY, "c")
    txt(c, 212, 108.0, "复位脉冲同时送入本组两个计数器的 MR；RST_S、RST_M 的下降沿还分别经 D3、D4 作为分、时的进位。", 6.0, GRAY, "l")

    # ================= setting / pause =================
    section_title(c, 10, 95, "五、校时与暂停网络（K1 秒+，K2 分+，K3 时+，K4 暂停；K5 备用）")
    rect(c, 10, 14, 398, 78, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    # Row 1 pause
    y1 = 80
    txt(c, 16, y1 + 3.0, "+5V", 6.0, RED, "l")
    line(c, [(16, y1), (22, y1)], RED, 0.35)
    resistor_h(c, 29, y1, 12, 3.2, "", "1K")
    line(c, [(35, y1), (55, y1)], INK, 0.35)
    dot(c, 55, y1)
    net(c, 55, y1, "PAUSE_EN", "u", BLUE, 6.4)
    line(c, [(55, y1), (80, y1)], INK, 0.35)
    button_h(c, 87, y1, "K4 暂停", "按住：秒停止")
    line(c, [(94, y1), (108, y1)], INK, 0.35)
    gnd_symbol(c, 108, y1, label=False)
    txt(c, 108, y1 - 6.5, "GND", 5.4, GRAY, "c")
    # K5 spare
    rect(c, 340, y1 - 7, 58, 15, stroke=LIGHTGRAY, fill=None, lw=0.25, dash=[2, 2], r=1)
    txt(c, 369, y1 + 0.2, "K5 备用（清单多配 1 只）", 5.8, LIGHTGRAY, "c")
    # Row 2 seconds set
    y2 = 62
    net(c, 16, y2, "SEC_CLK", "l", BLUE, 6.4)
    line(c, [(16, y2), (20, y2)], INK, 0.35)
    resistor_h(c, 29, y2, 12, 3.2, "", "100K")
    line(c, [(35, y2), (60, y2)], INK, 0.35)
    dot(c, 60, y2)
    net(c, 60, y2, "SEC_CP", "u", BLUE, 6.4)
    line(c, [(60, y2), (80, y2)], INK, 0.35)
    button_h(c, 87, y2, "K1 秒+", "暂停后按")
    line(c, [(94, y2), (108, y2)], RED, 0.35)
    txt(c, 111, y2 - 0.8, "+5V", 6.0, RED, "l")
    # Row 3 minutes set
    y3 = 42
    net(c, 16, y3, "RST_S", "l", BLUE, 6.4)
    line(c, [(16, y3), (19, y3)], INK, 0.35)
    diode_h(c, 26, y3, "", "1N4148")
    line(c, [(30.2, y3), (60, y3)], INK, 0.35)
    dot(c, 60, y3)
    net(c, 60, y3, "M1_CP", "u", BLUE, 6.4)
    line(c, [(60, y3), (63, y3)], INK, 0.35)
    resistor_h(c, 69, y3, 8, 2.8, "", "100K")
    line(c, [(73, y3), (78, y3)], INK, 0.35)
    gnd_symbol(c, 78, y3, label=False)
    txt(c, 78, y3 - 6.2, "GND", 5.2, GRAY, "c")
    line(c, [(60, y3), (80, y3)], INK, 0.35)
    button_h(c, 87, y3, "K2 分+", "")
    line(c, [(94, y3), (108, y3)], RED, 0.35)
    txt(c, 111, y3 - 0.8, "+5V", 6.0, RED, "l")
    # Row 4 hours set
    y4 = 24
    net(c, 16, y4, "RST_M", "l", BLUE, 6.4)
    line(c, [(16, y4), (19, y4)], INK, 0.35)
    diode_h(c, 26, y4, "", "1N4148")
    line(c, [(30.2, y4), (60, y4)], INK, 0.35)
    dot(c, 60, y4)
    net(c, 60, y4, "H1_CP", "u", BLUE, 6.4)
    line(c, [(60, y4), (63, y4)], INK, 0.35)
    resistor_h(c, 69, y4, 8, 2.8, "", "220K")
    line(c, [(73, y4), (78, y4)], INK, 0.35)
    gnd_symbol(c, 78, y4, label=False)
    txt(c, 78, y4 - 6.2, "GND", 5.2, GRAY, "c")
    line(c, [(60, y4), (80, y4)], INK, 0.35)
    button_h(c, 87, y4, "K3 时+", "")
    line(c, [(94, y4), (108, y4)], RED, 0.35)
    txt(c, 111, y4 - 0.8, "+5V", 6.0, RED, "l")
    # notes
    txt(c, 135, 80, "校时方法：", 6.6, INK, "l", bold=True)
    txt(c, 135, 73, "① 按住 K4（暂停），秒计数停止；", 6.0, GRAY, "l")
    txt(c, 135, 67, "② 按 K1 / K2 / K3，对应位每次 +1；", 6.0, GRAY, "l")
    txt(c, 135, 61, "③ 松开 K4，恢复计时。", 6.0, GRAY, "l")
    txt(c, 135, 52, "K2、K3 也可在计时中直接按；", 5.8, GRAY, "l")
    txt(c, 135, 46, "K1 建议暂停后按，确保只加 1 秒。", 5.8, GRAY, "l")
    txt(c, 135, 37, "D3、D4 为隔离二极管：自动进位时 RST_S / RST_M", 5.8, GRAY, "l")
    txt(c, 135, 32, "的下降沿经二极管使 M1 / H1 计数；", 5.8, GRAY, "l")
    txt(c, 135, 27, "手动按键时二极管反偏，避免高电平倒灌。", 5.8, GRAY, "l")
    txt(c, 135, 18, "R 100K/220K 为下拉电阻，保证 CP1 在无脉冲时为低。", 5.8, GRAY, "l")
    # colon LED detail
    rect(c, 228, 18, 102, 54, stroke=INK, fill=WHITE, lw=0.3, r=1.0)
    txt(c, 232, 67.0, "冒号 LED 接法（共 4 只）", 6.8, INK, "l", bold=True)
    txt(c, 232, 61.0, "+5V", 5.8, RED, "l")
    line(c, [(237, 59.0), (283, 59.0)], RED, 0.35)
    for xx in [245, 265]:
        line(c, [(xx, 59.0), (xx, 56.0)], RED, 0.3)
        rect(c, xx - 1.3, 48.0, 2.6, 8.0, stroke=INK, fill=WHITE, lw=0.3)
        line(c, [(xx, 48.0), (xx, 45.5)], INK, 0.3)
        led_v(c, xx, 41.5, color=RED)
        line(c, [(xx, 38.3), (xx, 34.0)], INK, 0.3)
        txt(c, xx + 2.0, 51.0, "220Ω", 5.2, GRAY, "l")
    line(c, [(245, 34.0), (265, 34.0)], INK, 0.35)
    net(c, 255, 34.0, "OSC_OUT", "d", BLUE, 6.0)
    txt(c, 232, 27.0, "555 输出低电平时 LED 点亮；", 5.6, GRAY, "l")
    txt(c, 232, 22.5, "4 只并联，每只各串 1 只 220Ω。", 5.6, GRAY, "l")
    txt(c, 12, 3.2, "原理图 2/2：秒脉冲、复位与校时", 5.8, GRAY, "l")
    txt(c, PW - 12, 3.2, "数字电子钟 · 图1", 5.8, GRAY, "r")


def main():
    from reportlab.pdfgen import canvas as cv
    out_pdf = "/workspace/out/数字电子钟_原理图与接线图.pdf"
    c = cv.Canvas(out_pdf, pagesize=landscape(A3))
    c.setTitle("数字电子钟 电路原理图与接线图")
    c.setAuthor("数字电子技术课程设计")
    draw_schematic_page1(c)
    c.showPage()
    draw_schematic_page2(c)
    c.showPage()
    c.save()
    print("wrote", out_pdf)


if __name__ == "__main__":
    main()


# =====================================================================
# PAGE 3 : WIRING / BOARD LAYOUT
# =====================================================================
def draw_wiring_page(c):
    page_border(c, "数字电子钟  万能板接线图（15cm×20cm）",
                "元件布置 + 网络标号接线  |  6位共阴数码管  |  CD4518×3 / CD4543×6 / CD4081×1 / NE555×1  |  俯视图",
                3, 4)
    BX, BY = 18, 95

    def X(x):
        return BX + x

    def Y(y):
        return BY + y

    # board outline and grid
    rect(c, X(0), Y(0), 200, 150, stroke=INK, fill=WHITE, lw=0.6, r=1.2)
    for gx in range(10, 200, 10):
        line(c, [(X(gx), Y(0)), (X(gx), Y(150))], HexColor("#E6E6E6"), 0.18)
    for gy in range(10, 150, 10):
        line(c, [(X(0), Y(gy)), (X(200), Y(gy))], HexColor("#E6E6E6"), 0.18)
    # dimensions
    line(c, [(X(0), Y(153)), (X(200), Y(153))], GRAY, 0.25)
    line(c, [(X(0), Y(152)), (X(0), Y(154))], GRAY, 0.25)
    line(c, [(X(200), Y(152)), (X(200), Y(154))], GRAY, 0.25)
    txt(c, X(100), Y(154.5), "200 mm（20 cm）", 5.6, GRAY, "c")
    line(c, [(X(-3), Y(0)), (X(-3), Y(150))], GRAY, 0.25)
    line(c, [(X(-4), Y(0)), (X(-2), Y(0))], GRAY, 0.25)
    line(c, [(X(-4), Y(150)), (X(-2), Y(150))], GRAY, 0.25)
    txt(c, X(-5), Y(75), "150 mm", 5.6, GRAY, "c")

    # ---------------- displays ----------------
    displays = [
        (30, "DS1", "H2"), (52, "DS2", "H1"),
        (95, "DS3", "M2"), (117, "DS4", "M1"),
        (160, "DS5", "S2"), (182, "DS6", "S1"),
    ]
    for cx, ds, digit in displays:
        rect(c, X(cx - 6.5), Y(118), 13, 19, stroke=INK, fill=WHITE, lw=0.4, r=0.8)
        # simple digit outline
        rect(c, X(cx - 3.2), Y(122), 6.4, 11, stroke=HexColor("#CCCCCC"), fill=None, lw=0.25)
        txt(c, X(cx), Y(132.0), ds, 5.8, INK, "c", bold=True)
        txt(c, X(cx), Y(127.5), digit, 6.0, BLUE, "c", bold=True)
        # pins bottom 1-5, top 6-10
        for k in range(5):
            px = cx - 5.0 + k * 2.5
            line(c, [(X(px), Y(118)), (X(px), Y(115.5))], GRAY, 0.25)
            txt(c, X(px), Y(113.3), str(k + 1), 4.2, GRAY, "c")
            line(c, [(X(px), Y(137)), (X(px), Y(139.5))], GRAY, 0.25)
            txt(c, X(px), Y(140.2), str(k + 6), 4.2, GRAY, "c")
        # common to GND
        line(c, [(X(cx + 6.5), Y(121)), (X(cx + 8.0), Y(121))], GRAY, 0.25)
        txt(c, X(cx + 8.3), Y(120.0), "GND", 4.5, GRAY, "l")
    # colon LEDs
    for idx, cx in enumerate([73.5, 138.5], start=1):
        txt(c, X(cx), Y(140.5), f"冒号{idx}", 5.0, GRAY, "c")
        for yy in [128.0, 122.0]:
            led_v(c, X(cx), Y(yy), color=RED)
        line(c, [(X(cx), Y(125.0)), (X(cx), Y(125.0))], INK, 0.3)
        txt(c, X(cx), Y(118.0), "OSC_OUT", 4.5, BLUE, "c")
        txt(c, X(cx), Y(143.0), "+5V", 4.5, RED, "c")

    # ---------------- decoders + resistor banks ----------------
    decoders = [
        (30, "IC4", "DS1"), (52, "IC5", "DS2"),
        (95, "IC6", "DS3"), (117, "IC7", "DS4"),
        (160, "IC8", "DS5"), (182, "IC9", "DS6"),
    ]
    for cx, ic, ds in decoders:
        # vertical DIP16
        rect(c, X(cx - 4), Y(72), 8, 20, stroke=INK, fill=PALE2, lw=0.4, r=0.6)
        # notch
        c.saveState()
        c.setFillColor(WHITE)
        c.circle((X(cx) * mm), (Y(92) * mm), 1.3 * mm, stroke=1, fill=1)
        c.restoreState()
        dot(c, X(cx - 2.8), Y(90.0), 0.45, INK)
        txt(c, X(cx), Y(68.5), f"{ic} CD4543", 5.0, INK, "c", bold=True)
        # pins left/right 2.54 pitch
        for k in range(8):
            yy = 89.5 - k * 2.54
            line(c, [(X(cx - 4), Y(yy)), (X(cx - 6.5), Y(yy))], GRAY, 0.22)
            line(c, [(X(cx + 4), Y(yy)), (X(cx + 6.5), Y(yy))], GRAY, 0.22)
            # pin numbers omitted here; see page 4 pin table
        # labels outputs on right pins 9-15 (bottom to top): a..g
        out_names = ["a", "b", "c", "d", "e", "g", "f"]
        for k, nm in enumerate(out_names):
            yy = 71.72 + k * 2.54
            txt(c, X(cx + 6.8), Y(yy - 0.5), nm, 4.0, BLUE, "l")
        # resistor bank
        rect(c, X(cx - 6), Y(98), 12, 18, stroke=INK, fill=WHITE, lw=0.35, r=0.6)
        txt(c, X(cx), Y(113.5), "7×220Ω", 4.8, INK, "c")
        for k in range(7):
            ry = 100.5 + k * 2.2
            line(c, [(X(cx - 4), Y(ry)), (X(cx + 4), Y(ry))], GRAY, 0.25)
            rect(c, X(cx - 1.5), Y(ry - 0.8), 3.0, 1.6, stroke=INK, fill=WHITE, lw=0.22)
        # 7 lines from bank top to display bottom
        for k in range(7):
            px = cx - 5.0 + k * 1.666
            line(c, [(X(px), Y(116)), (X(px), Y(118))], HexColor("#888888"), 0.2)
        # note BCD inputs
        txt(c, X(cx), Y(64.5), "A/B/C/D ← Q0/Q1/Q2/Q3", 4.2, GRAY, "c")

    # ---------------- counters ----------------
    counters = [
        (40, "IC3", "时计数"), (100, "IC2", "分计数"), (160, "IC1", "秒计数"),
    ]
    for cx, ic, name in counters:
        rect(c, X(cx - 10), Y(46), 20, 8, stroke=INK, fill=PALE2, lw=0.4, r=0.6)
        # notch left
        c.saveState()
        c.setFillColor(WHITE)
        c.circle((X(cx - 10) * mm), (Y(50) * mm), 1.3 * mm, stroke=1, fill=1)
        c.restoreState()
        dot(c, X(cx - 9.0), Y(47.2), 0.45, INK)
        txt(c, X(cx), Y(57.0), f"{ic}  CD4518", 5.2, INK, "c", bold=True)
        txt(c, X(cx), Y(43.0), name, 4.8, GRAY, "c")
        # pin numbers 1,8 bottom; 9,16 top
        # 引脚号与电源脚见第 4 页接线表

    # CD4081
    rect(c, X(126), Y(34), 8, 18, stroke=INK, fill=PALE2, lw=0.4, r=0.6)
    c.saveState()
    c.setFillColor(WHITE)
    c.circle((X(130) * mm), (Y(52) * mm), 1.3 * mm, stroke=1, fill=1)
    c.restoreState()
    dot(c, X(127.2), Y(50.0), 0.45, INK)
    txt(c, X(130), Y(58.5), "IC10 CD4081", 4.8, INK, "c", bold=True)
    txt(c, X(130), Y(55.0), "DIP14 插座", 4.2, ORANGE, "c")
    # 555
    rect(c, X(24), Y(18), 10, 8, stroke=INK, fill=PALE2, lw=0.4, r=0.6)
    txt(c, X(29), Y(22.0), "IC11", 4.8, INK, "c", bold=True)
    txt(c, X(29), Y(14.5), "NE555", 4.8, INK, "c", bold=True)
    # 555 passives area
    rect(c, X(10), Y(9), 62, 30, stroke=LIGHTGRAY, fill=None, lw=0.25, dash=[2, 2], r=1)
    txt(c, X(12), Y(37.0), "秒脉冲区（R_A 220Ω、RP1 100K、C1 10µF、C2 10nF）", 4.6, GRAY, "l")
    # small component blocks
    for (px, py, w, h, lab) in [(46, 26, 6, 8, "R_A"), (46, 15, 6, 8, "RP1"),
                                 (56, 22, 4, 8, "C1"), (62, 22, 4, 8, "C2")]:
        rect(c, X(px), Y(py), w, h, stroke=INK, fill=WHITE, lw=0.3, r=0.4)
        txt(c, X(px + w / 2), Y(py - 2.5), lab, 4.2, GRAY, "c")
    # buttons
    buttons = [(92, "K1 秒+"), (112, "K2 分+"), (132, "K3 时+"), (152, "K4 暂停"), (174, "K5 备用")]
    for cx, lab in buttons:
        rect(c, X(cx - 3), Y(19), 6, 6, stroke=INK, fill=WHITE, lw=0.35, r=0.5)
        for dx, dy in [(-2, -2), (2, -2), (-2, 2), (2, 2)]:
            dot(c, X(cx + dx), Y(22 + dy), 0.4, GRAY)
        txt(c, X(cx), Y(27.0), lab, 4.8, INK, "c")
        txt(c, X(cx), Y(14.0), "轻触键", 4.2, GRAY, "c")
    # power rails
    line(c, [(X(8), Y(7)), (X(192), Y(7))], RED, 0.7)
    txt(c, X(10), Y(8.2), "+5V 母线", 5.0, RED, "l")
    line(c, [(X(8), Y(4)), (X(192), Y(4))], INK, 0.7)
    txt(c, X(10), Y(1.2), "GND 母线", 5.0, GRAY, "l")
    # power input
    rect(c, X(184), Y(10), 10, 8, stroke=INK, fill=WHITE, lw=0.3, r=0.5)
    txt(c, X(189), Y(14.5), "5V", 4.6, RED, "c")
    txt(c, X(189), Y(11.2), "GND", 4.2, GRAY, "c")
    txt(c, X(189), Y(20.0), "电源输入", 4.4, GRAY, "c")

    # ---------------- right panel ----------------
    rect(c, 230, 95, 178, 175, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 234, 265.0, "接线说明与引脚速查", 10, INK, "l", bold=True)
    txt(c, 234, 257.0, "接线规则", 6.6, BLUE, "l", bold=True)
    rules = [
        "1. 本图采用“网络标号法”：同一蓝色标号的所有焊点用导线连接。",
        "2. 红色 +5V、黑色 GND 沿板底母线走线；每个 IC 的 16/14/8 脚就近接母线。",
        "3. 所有 IC 插座缺口朝上（本图俯视）；1 脚圆点/缺口端为 1 脚。",
        "4. CD4543 的 1 脚 LE→+5V，6 脚 PH→GND，7 脚 BL→GND。",
        "5. 数码管 3、8 脚为公共阴极，接 GND；5 脚 DP 不用。",
        "6. 轻触按键用对角两脚（如 1、3 脚），不要接成常闭对。",
        "7. CD4081 为 DIP14；清单只列 DIP16 座，可向实验室领 DIP14 座，",
        "   或用 DIP16 座让 1 脚对齐 1 脚（空出插座 8、16 脚）并核对引脚号。",
        "8. 先焊 IC 座、电阻、按键，再焊导线；IC 最后插，注意方向。",
    ]
    for i, t in enumerate(rules):
        txt(c, 234, 250.0 - i * 5.2, t, 5.5, GRAY, "l")
    # pinout tables
    line(c, [(234, 198), (404, 198)], LIGHTGRAY, 0.25)
    txt(c, 234, 192.0, "CD4518（DIP16）", 6.4, INK, "l", bold=True)
    txt(c, 234, 186.0, "1 CP0A   2 CP1A   3 Q0A   4 Q1A", 5.2, GRAY, "l")
    txt(c, 234, 181.0, "5 Q2A    6 Q3A    7 MRA   8 VSS", 5.2, GRAY, "l")
    txt(c, 234, 176.0, "9 CP0B  10 CP1B  11 Q0B  12 Q1B", 5.2, GRAY, "l")
    txt(c, 234, 171.0, "13 Q2B  14 Q3B  15 MRB  16 VDD", 5.2, GRAY, "l")
    txt(c, 320, 192.0, "CD4543（DIP16）", 6.4, INK, "l", bold=True)
    txt(c, 320, 186.0, "1 LE     2 C      3 B      4 D", 5.2, GRAY, "l")
    txt(c, 320, 181.0, "5 A      6 PH     7 BL     8 VSS", 5.2, GRAY, "l")
    txt(c, 320, 176.0, "9 Qa    10 Qb    11 Qc    12 Qd", 5.2, GRAY, "l")
    txt(c, 320, 171.0, "13 Qe   14 Qg    15 Qf    16 VDD", 5.2, GRAY, "l")
    # display pinout
    line(c, [(234, 164), (404, 164)], LIGHTGRAY, 0.25)
    txt(c, 234, 158.0, "CL5011AH 数码管（共阴）", 6.4, INK, "l", bold=True)
    txt(c, 234, 152.0, "1=e   2=d   3=COM   4=c   5=dp", 5.2, GRAY, "l")
    txt(c, 234, 147.0, "6=b   7=a   8=COM   9=f   10=g", 5.2, GRAY, "l")
    txt(c, 234, 141.0, "3、8 脚接 GND；5 脚 DP 悬空。", 5.2, GRAY, "l")
    txt(c, 234, 135.0, "段序：a 上，b 右上，c 右下，d 下，e 左下，f 左上，g 中。", 5.2, GRAY, "l")
    # CD4081 pinout
    txt(c, 234, 126.0, "CD4081（DIP14）", 6.4, INK, "l", bold=True)
    txt(c, 234, 120.0, "1A=1 1B=2 1Y=3 | 2A=4 2B=5 2Y=6 | GND=7", 5.0, GRAY, "l")
    txt(c, 234, 115.0, "3A=8 3B=9 3Y=10 | 4A=11 4B=12 4Y=13 | VDD=14", 5.0, GRAY, "l")
    txt(c, 234, 108.0, "本设计：1/2/3=60秒复位，4/5/6=60分复位，8/9/10=24时复位，11/12/13=暂停门控。", 4.9, GRAY, "l")
    # board legend
    txt(c, 234, 99.0, "图例：□ IC 座   ▭ 电阻   ○ 焊点   ▲ LED   ◇ 按键   ─ 导线", 4.9, LIGHTGRAY, "l")

    # ---------------- bottom panel ----------------
    rect(c, 18, 10, 390, 72, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 22, 77.0, "焊接与接线顺序", 7.0, INK, "l", bold=True)
    steps = [
        "① 先核对 15cm×20cm 万能板，按本图用铅笔标出 6 只数码管、6 只 DIP16 座、3 只 DIP16 座、1 只 DIP14 座、1 只 DIP8 座的位置。",
        "② 先焊 IC 座（缺口方向一致）、6 只数码管、42 只 220Ω 段电阻、4 只冒号 LED 及 4 只 220Ω、按键、电源端子。",
        "③ 焊 +5V（红）与 GND（黑）两条板底母线；先不插 IC，通电用万用表查 +5V/GND 无短路。",
        "④ 按第 4 页接线表逐点焊线：先焊电源、地，再焊 555 秒脉冲，再焊 CD4518 级联与 CD4081 复位，最后焊 CD4543 段线。",
        "⑤ 每焊完一个模块就用万用表通断档检查；导线沿板边走直角，避免跨 IC 座和数码管底部。",
        "⑥ 断电插 IC（缺口对齐），再通电：先调 RP1 使 555 输出 1Hz，再测秒、分、时进位与校时/暂停。",
    ]
    for i, t in enumerate(steps):
        txt(c, 22, 70.0 - i * 6.0, t, 5.5, GRAY, "l")
    txt(c, 200, 77.0, "位选与段线映射", 7.0, INK, "l", bold=True)
    map_lines = [
        "IC4→DS1(H2)  IC5→DS2(H1)  IC6→DS3(M2)",
        "IC7→DS4(M1)  IC8→DS5(S2)  IC9→DS6(S1)",
        "IC3→时计数   IC2→分计数   IC1→秒计数",
        "BCD：Q0→A，Q1→B，Q2→C，Q3→D",
        "段：Qa→a、Qb→b … Qg→g，各串 220Ω",
        "冒号：4 只 LED，阴极接 OSC_OUT",
    ]
    for i, t in enumerate(map_lines):
        txt(c, 200, 70.0 - i * 5.4, t, 4.9, GRAY, "l")
    txt(c, 300, 77.0, "上电前检查", 7.0, INK, "l", bold=True)
    checks = [
        "□ +5V 与 GND 之间电阻不短路（>100Ω）",
        "□ 所有 IC 方向正确，1 脚对齐",
        "□ CD4543 1→+5V，6/7→GND",
        "□ 数码管 3、8→GND，5 脚悬空",
        "□ 按键用对角脚，不常闭",
        "□ 555 的 C1 电解电容极性正确",
        "□ 先不插 IC 上电，测 +5V 正常",
    ]
    for i, t in enumerate(checks):
        txt(c, 300, 70.0 - i * 6.0, t, 5.3, GRAY, "l")
    txt(c, 18, 3.2, "接线图 3/4：元件布置（俯视，未按 1:1 绘制，尺寸以标注为准）", 5.8, GRAY, "l")
    txt(c, PW - 12, 3.2, "数字电子钟 · 图2", 5.8, GRAY, "r")


# =====================================================================
# PAGE 4 : CONNECTION TABLE / DEBUG
# =====================================================================
def draw_table(c, x, y_top, widths, rows, header=None, row_h=5.0, font=5.0,
               header_font=5.4, aligns=None, header_fill=PALE2):
    """Draw a simple table. widths in mm, rows list of strings."""
    w = sum(widths)
    yy = y_top
    if header:
        rect(c, x, yy - row_h, w, row_h, stroke=INK, fill=header_fill, lw=0.25)
        cx = x
        for j, (wd, htxt) in enumerate(zip(widths, header)):
            txt(c, cx + 1.2, yy - row_h + 1.4, htxt, header_font, BLUE, "l", bold=True)
            cx += wd
        yy -= row_h
    for row in rows:
        rect(c, x, yy - row_h, w, row_h, stroke=HexColor("#D0D0D0"), fill=WHITE, lw=0.15)
        cx = x
        for j, (wd, cell) in enumerate(zip(widths, row)):
            al = "l" if aligns is None else aligns[j]
            if al == "c":
                txt(c, cx + wd / 2, yy - row_h + 1.4, cell, font, INK, "c")
            else:
                txt(c, cx + 1.2, yy - row_h + 1.4, cell, font, INK, "l")
            cx += wd
        yy -= row_h
    # vertical lines
    cx = x
    for wd in widths[:-1]:
        cx += wd
        line(c, [(cx, yy), (cx, y_top)], HexColor("#D0D0D0"), 0.15)
    return yy


def draw_table_page(c):
    page_border(c, "数字电子钟  接线表与调试说明",
                "逐点接线表  |  网络标号法  |  CD4518 / CD4543 / CD4081 / NE555  |  建议打印 A3 后对照焊接",
                4, 4)
    # ============ column 1 ============
    txt(c, 10, 266, "A. CD4518 引脚连接（IC1 秒 / IC2 分 / IC3 时）", 7.2, INK, "l", bold=True)
    rows = [
        ("1", "CP0A", "SEC_CP", "GND", "GND"),
        ("2", "CP1A", "+5V", "M1_CP", "H1_CP"),
        ("3", "Q0A", "S1_A", "M1_A", "H1_A"),
        ("4", "Q1A", "S1_B", "M1_B", "H1_B"),
        ("5", "Q2A", "S1_C", "M1_C", "H1_C"),
        ("6", "Q3A", "S1_D", "M1_D", "H1_D"),
        ("7", "MRA", "RST_S", "RST_M", "RST_H"),
        ("8", "VSS", "GND", "GND", "GND"),
        ("9", "CP0B", "GND", "GND", "GND"),
        ("10", "CP1B", "S1_D", "M1_D", "H1_D"),
        ("11", "Q0B", "S2_A", "M2_A", "H2_A"),
        ("12", "Q1B", "S2_B", "M2_B", "H2_B"),
        ("13", "Q2B", "S2_C", "M2_C", "H2_C"),
        ("14", "Q3B", "NC", "NC", "NC"),
        ("15", "MRB", "RST_S", "RST_M", "RST_H"),
        ("16", "VDD", "+5V", "+5V", "+5V"),
    ]
    y = draw_table(c, 10, 260, [10, 14, 34, 34, 34],
                   rows,
                   header=["脚", "名称", "IC1 秒", "IC2 分", "IC3 时"],
                   row_h=5.0, font=5.0)
    # 555 table
    txt(c, 10, 166, "C1. NE555 秒脉冲（IC11）", 7.2, INK, "l", bold=True)
    rows555 = [
        ("1", "GND", "接地"),
        ("2", "TRIG", "TH（与 6 脚相连）"),
        ("3", "OUT", "OSC_OUT（1Hz 输出）"),
        ("4", "RESET", "+5V"),
        ("5", "CTRL", "C2 10nF → GND"),
        ("6", "THRES", "TH（与 2 脚相连）"),
        ("7", "DISCH", "R_A 下端 / RP1 上端"),
        ("8", "VCC", "+5V"),
        ("R_A", "220Ω", "+5V → 7 脚"),
        ("RP1", "100K 电位器", "1脚→7脚，2/3脚→6脚，调至≈72K"),
        ("C1", "10µF 电解", "6 脚 → GND（正极接 6 脚）"),
        ("C2", "10nF 瓷片", "5 脚 → GND"),
    ]
    y = draw_table(c, 10, 160, [14, 26, 86],
                   rows555,
                   header=["脚/件", "名称/值", "连接"], row_h=5.0, font=5.0)
    # reset nets
    txt(c, 10, 87, "E. 复位 / 进位 / 校时网络", 7.2, INK, "l", bold=True)
    rowsE = [
        ("RST_S", "IC10 1,2→3：S2_B·S2_C；接 IC1 7、15；D3 阳极"),
        ("RST_M", "IC10 4,5→6：M2_B·M2_C；接 IC2 7、15；D4 阳极"),
        ("RST_H", "IC10 8,9→10：H2_B·H1_C；接 IC3 7、15"),
        ("SEC_CLK", "IC10 11,12→13：OSC_OUT·PAUSE_EN"),
        ("SEC_CP", "R_S1 100K 从 SEC_CLK；K1 到 +5V；接 IC1 1 脚"),
        ("M1_CP", "D3 阴极、R_M1 100K 到 GND、K2 到 +5V；接 IC2 2 脚"),
        ("H1_CP", "D4 阴极、R_H1 220K 到 GND、K3 到 +5V；接 IC3 2 脚"),
        ("PAUSE_EN", "R_pause 1K 到 +5V；K4 到 GND"),
    ]
    y = draw_table(c, 10, 81, [18, 108],
                   rowsE,
                   header=["网络", "连接关系"], row_h=5.2, font=4.9)

    # ============ column 2 ============
    x2 = 142
    txt(c, x2, 266, "B. CD4543 译码器与显示（IC4~IC9）", 7.2, INK, "l", bold=True)
    rowsB = [
        ("1", "LE", "+5V（透明）"),
        ("2", "C", "本组 BCD 的 C（Q2）"),
        ("3", "B", "本组 BCD 的 B（Q1）"),
        ("4", "D", "本组 BCD 的 D（Q3）"),
        ("5", "A", "本组 BCD 的 A（Q0）"),
        ("6", "PH", "GND（共阴）"),
        ("7", "BL", "GND（不消隐）"),
        ("8", "VSS", "GND"),
        ("9", "Qa", "220Ω → 数码管 7 脚（a）"),
        ("10", "Qb", "220Ω → 数码管 6 脚（b）"),
        ("11", "Qc", "220Ω → 数码管 4 脚（c）"),
        ("12", "Qd", "220Ω → 数码管 2 脚（d）"),
        ("13", "Qe", "220Ω → 数码管 1 脚（e）"),
        ("14", "Qg", "220Ω → 数码管 10 脚（g）"),
        ("15", "Qf", "220Ω → 数码管 9 脚（f）"),
        ("16", "VDD", "+5V"),
    ]
    draw_table(c, x2, 260, [10, 14, 102],
               rowsB,
               header=["脚", "名称", "连接"], row_h=5.0, font=5.0)
    # mapping
    txt(c, x2, 171, "位选映射", 7.0, INK, "l", bold=True)
    rowsMap = [
        ("IC4", "DS1", "H2 时十位", "H2_A~H2_D"),
        ("IC5", "DS2", "H1 时个位", "H1_A~H1_D"),
        ("IC6", "DS3", "M2 分十位", "M2_A~M2_D"),
        ("IC7", "DS4", "M1 分个位", "M1_A~M1_D"),
        ("IC8", "DS5", "S2 秒十位", "S2_A~S2_D"),
        ("IC9", "DS6", "S1 秒个位", "S1_A~S1_D"),
    ]
    draw_table(c, x2, 165, [18, 18, 46, 44],
               rowsMap,
               header=["译码器", "数码管", "显示位", "BCD 输入"], row_h=5.2, font=5.0)
    # display
    txt(c, x2, 125, "CL5011AH 数码管（共阴，10 脚）", 7.0, INK, "l", bold=True)
    rowsD = [
        ("1", "e", "2", "d", "3", "COM→GND", "4", "c", "5", "dp 悬空"),
        ("6", "b", "7", "a", "8", "COM→GND", "9", "f", "10", "g"),
    ]
    # custom compact table: 5 pairs per row
    yy = 119
    for r in rowsD:
        xx = x2
        for j in range(0, len(r), 2):
            rect(c, xx, yy - 5.0, 14, 5.0, stroke=HexColor("#D0D0D0"), fill=WHITE, lw=0.15)
            txt(c, xx + 1.0, yy - 3.6, r[j], 4.8, GRAY, "l")
            rect(c, xx + 14, yy - 5.0, 10, 5.0, stroke=HexColor("#D0D0D0"), fill=WHITE, lw=0.15)
            txt(c, xx + 15.0, yy - 3.6, r[j + 1], 4.8, INK, "l")
            xx += 24
        yy -= 5.0
    txt(c, x2, 106, "段序：a 上、b 右上、c 右下、d 下、e 左下、f 左上、g 中；3、8 为公共阴极，接 GND。", 4.9, GRAY, "l")
    txt(c, x2, 101, "每段串 1 只 220Ω；5 脚 DP 不用。", 4.9, GRAY, "l")
    # notes
    txt(c, x2, 92, "译码器控制端核对：", 6.2, INK, "l", bold=True)
    txt(c, x2, 86, "1 脚 LE 接 +5V（透明直通）；6 脚 PH 接 GND（共阴）；", 5.0, GRAY, "l")
    txt(c, x2, 81, "7 脚 BL 接 GND（不消隐）；若接高电平会全灭。", 5.0, GRAY, "l")
    txt(c, x2, 76, "若某位全不亮：先查 16/8 脚电源、1/6/7 脚电平；", 5.0, GRAY, "l")
    txt(c, x2, 71, "若缺段：查对应 220Ω 和数码管引脚。", 5.0, GRAY, "l")
    txt(c, x2, 66, "CD4543 拉电流较小，亮度偏暗属正常；不要用 5V 直接测数码管。", 5.0, GRAY, "l")

    # ============ column 3 ============
    x3 = 274
    txt(c, x3, 266, "C2. CD4081 与按键 / LED", 7.2, INK, "l", bold=True)
    rowsG = [
        ("1 门", "1,2→3", "S2_B, S2_C", "RST_S", "60 秒复位"),
        ("2 门", "4,5→6", "M2_B, M2_C", "RST_M", "60 分复位"),
        ("3 门", "8,9→10", "H2_B, H1_C", "RST_H", "24 时复位"),
        ("4 门", "11,12→13", "OSC_OUT, PAUSE_EN", "SEC_CLK", "暂停门控"),
    ]
    draw_table(c, x3, 260, [14, 18, 44, 20, 30],
               rowsG,
               header=["门", "引脚", "输入", "输出", "功能"], row_h=5.2, font=4.9)
    txt(c, x3, 231.5, "CD4081 电源：14 脚→+5V，7 脚→GND；DIP14 封装。", 5.2, GRAY, "l")
    # buttons
    txt(c, x3, 227, "按键、电阻、二极管、LED", 7.0, INK, "l", bold=True)
    rowsK = [
        ("K1 秒+", "+5V ↔ SEC_CP", "暂停后按，每次 +1 秒"),
        ("K2 分+", "+5V ↔ M1_CP", "每次 +1 分"),
        ("K3 时+", "+5V ↔ H1_CP", "每次 +1 时"),
        ("K4 暂停", "PAUSE_EN ↔ GND", "按住停止秒计数"),
        ("K5 备用", "不接", "清单多配 1 只"),
        ("R_pause", "1K：+5V ↔ PAUSE_EN", "暂停键上拉"),
        ("R_S1", "100K：SEC_CLK ↔ SEC_CP", "秒校时隔离"),
        ("D3", "1N4148：RST_S → M1_CP", "阳极 RST_S，阴极 M1_CP"),
        ("R_M1", "100K：M1_CP ↔ GND", "分校时下拉"),
        ("D4", "1N4148：RST_M → H1_CP", "阳极 RST_M，阴极 H1_CP"),
        ("R_H1", "220K：H1_CP ↔ GND", "时校时下拉"),
        ("LED1~4", "+5V→220Ω→阳极，阴极→OSC_OUT", "两处冒号，各 2 只"),
    ]
    draw_table(c, x3, 221, [20, 70, 40],
               rowsK,
               header=["器件", "连接", "说明"], row_h=5.1, font=4.9)
    # debug
    txt(c, x3, 150, "调试步骤", 7.0, INK, "l", bold=True)
    steps = [
        "1. 不插 IC，通电测 +5V/GND 无短路；断电插 IC。",
        "2. 只接 555：调 RP1 使 3 脚周期≈1s（LED 或示波器）。",
        "3. 接秒计数：看 S1 0~9、S2 0~5 循环，60s 进 1 分。",
        "4. 接分/时：看 60 分进 1 时，23:59:59 后回 00:00:00。",
        "5. 按住 K4：秒停；按 K1/K2/K3 对应位 +1；松开恢复。",
        "6. 冒号 LED 应 1Hz 闪烁；不亮查 220Ω、LED 极性。",
    ]
    for i, t in enumerate(steps):
        txt(c, x3, 143 - i * 5.4, t, 5.0, GRAY, "l")
    # faults
    txt(c, x3, 105, "常见故障", 7.0, INK, "l", bold=True)
    faults = [
        ("全不亮", "查 +5V/GND、IC 方向、CD4543 1/6/7 脚电平"),
        ("某位缺段", "查 220Ω、数码管对应脚、CD4543 输出脚"),
        ("不进位", "查级联 Q3→CP1、RST_S/M 脉冲、D3/D4 方向"),
        ("24 时不复位", "查 H2_B、H1_C 是否接到 8/9 脚"),
        ("不能校时", "查 K1/K2/K3、R_S1、D3/D4、100K/220K 下拉"),
        ("冒号不闪", "查 555 3 脚、LED 极性、220Ω"),
    ]
    yy = 99
    for a, b in faults:
        txt(c, x3, yy, a, 5.0, INK, "l")
        txt(c, x3 + 24, yy, b, 4.9, GRAY, "l")
        yy -= 5.4
    txt(c, x3, 60, "上电初态不定：可用 K1/K2/K3 调到 00:00:00；K5 为备用。", 5.0, GRAY, "l")
    # BOM usage strip
    rect(c, 10, 9, 398, 20, stroke=INK, fill=WHITE, lw=0.3, r=0.8)
    txt(c, 14, 24.5, "BOM 使用说明", 6.4, INK, "l", bold=True)
    txt(c, 14, 18.0,
        "使用：CD4518×3、CD4543×6、CD4081×1、NE555×1、CL5011AH×6、红色LED×4、轻触按键×4（K5备用）、1N4148×2（D3/D4，余3备用）、220Ω×46（42段+4冒号，余4备用）、1K×1、100K×2、220K×1、100K电位器×1、10nF×1、10µF×1。",
        5.0, GRAY, "l")
    txt(c, 14, 12.5,
        "插座：DIP16×9（IC1~IC9，清单10只余1）、DIP14×1（IC10 CD4081；清单未列，需向实验室补领）、DIP8×1（IC11 NE555）。CD4081 也可暂用 DIP16 座代用，但须让 1 脚对齐插座 1 脚并核对引脚号。",
        5.0, GRAY, "l")
    txt(c, 10, 3.2, "接线表 4/4：逐点连接与调试", 5.8, GRAY, "l")
    txt(c, PW - 12, 3.2, "数字电子钟 · 图3", 5.8, GRAY, "r")
