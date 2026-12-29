# -*- coding: utf-8 -*-
"""Perfboard page for the main / oscillator board."""
from perf_helpers import *
from perf_board import Board


def draw_main(c):
    page_border(c, "万用板搭建图  主控 / 秒脉冲板（NE555 + CD4081 + 暂停 + 冒号 LED）",
                "NE555×1 + CD4081×1 + K4 + 4×LED + 4×220Ω + 1K + J0/J1/J2/J3 + B1~B4 | 板尺寸 40×30 孔（102×76mm）",
                2, 5)
    b = Board(c, 16, 52, 40, 30, 4.6)
    b.draw("元件面（顶视）  列 1~40，行 1~30；孔距 2.54mm")
    # ---- ICs ----
    b.dip(6, 11, 8, "IC11 NE555")
    b.dip(18, 17, 14, "IC10 CD4081")
    # ---- 555 network ----
    b.res_v(12, 5, 8, value="220")
    txt(c, *b.xy(12, 3.6), "R_A", 3.4, GRAY, align="c")
    # RP1 trimmer (3 pads)
    for col in (14, 15, 16):
        x, y = b.xy(col, 9)
        circle(c, x, y, 0.7, stroke=INK, fill=HexColor("#D9C08A"), lw=0.25)
    rect(c, *b.xy(14, 9.6), 3 * 4.6 - 1.0, 1.2, stroke=INK, fill=None, lw=0.2)
    txt(c, *b.xy(15, 11.2), "RP1 100K", 3.4, GRAY, align="c")
    # C1 / C2 (radial, 2 pins)
    for c1, c2, row, name, val in [(18, 20, 10, "C1", "10µF"), (11, 13, 12, "C2", "10nF")]:
        x1, y = b.xy(c1, row)
        x2, _ = b.xy(c2, row)
        line(c, [(x1, y), (x1 + 1.4, y)], INK, 0.28)
        line(c, [(x2 - 1.4, y), (x2, y)], INK, 0.28)
        circle(c, (x1 + x2) / 2, y, 1.6, stroke=INK, fill=HexColor("#DDE6F0"), lw=0.3)
        txt(c, (x1 + x2) / 2, y + 2.2, f"{name} {val}", 3.4, INK, align="c")
    # ---- K4 + pull-up ----
    b.button(28, 30, 18, "K4 暂停")
    b.res_v(32, 15, 18, value="1K")
    # ---- LEDs + resistors ----
    for k in range(4):
        col = 6 + k * 4
        b.led(col, 20, 23, "")
        b.res_v(col, 24, 26, value="220")
        b.wire([(col, 23), (col, 24)], INK, 0.28)
        b.wire([(col, 26), (col, 27)], RED, 0.28)
    b.wire([(6, 19), (18, 19)], GREEN, 0.35)
    for k in range(4):
        col = 6 + k * 4
        b.wire([(col, 20), (col, 19)], GREEN, 0.28)
        dot(c, *b.xy(col, 19), 0.45, GREEN)
    txt(c, *b.xy(9.4, 17.6), "OSC_OUT → 4 只 LED 阴极", 3.4, GREEN)
    # ---- headers & breakpoints ----
    b.header(37, 4, 6, "J1", vertical=True)
    b.header(37, 12, 6, "J2", vertical=True)
    b.header(37, 20, 6, "J3", vertical=True)
    b.header(3, 3, 2, "J0", vertical=False)
    b.header(7, 3, 2, "B1", vertical=False)
    b.header(34, 5, 2, "B2", vertical=True)
    b.header(34, 13, 2, "B3", vertical=True)
    b.header(34, 21, 2, "B4", vertical=True)
    # ---- power buses ----
    b.wire([(3, 27), (39, 27)], RED, 0.55)
    b.wire([(3, 29), (39, 29)], INK, 0.55)
    txt(c, *b.xy(19, 25.6), "+5V 母线", 3.4, RED)
    txt(c, *b.xy(19, 27.6), "GND 母线", 3.4, GRAY)
    # power entry
    b.wire([(3, 3), (7, 3)], RED, 0.35)
    b.wire([(8, 3), (35.5, 3), (35.5, 27)], RED, 0.35)
    b.wire([(4, 3), (4, 29)], INK, 0.35)
    # 555 local wires
    b.wire([(6, 11), (5, 11), (5, 29)], INK, 0.28)          # pin1 GND
    b.wire([(9, 8), (10, 8), (10, 12), (11, 12)], INK, 0.28)  # pin5 -> C2
    b.wire([(13, 12), (13, 29)], INK, 0.28)                  # C2 -> GND
    b.wire([(12, 5), (12, 3), (9, 3)], RED, 0.28)            # R_A -> +5V
    b.wire([(12, 8), (12, 9), (14, 9)], INK, 0.28)           # R_A -> RP1
    b.wire([(7, 8), (7, 6.5), (11.4, 6.5), (11.4, 8), (12, 8)], INK, 0.28)  # DISCH
    b.wire([(16, 9), (17, 9), (17, 10), (18, 10)], INK, 0.28)  # RP1 -> C1+
    txt(c, *b.xy(17.6, 11.6), "TH", 3.2, BLUE, align="r")
    b.wire([(8, 11), (8, 19)], GREEN, 0.3)                    # pin3 OSC_OUT
    # K4 node
    b.wire([(32, 18), (30, 18)], INK, 0.28)
    b.wire([(32, 15), (33, 15), (33, 27)], RED, 0.28)
    b.wire([(28, 18), (28, 29)], INK, 0.28)
    b.wire([(32, 18), (34.5, 18)], ORANGE, 0.28)
    txt(c, *b.xy(27.6, 19.8), "PAUSE_EN", 3.0, ORANGE, align="r")
    # net labels for gates
    labels = {
        (18, 17): ("S2_B", BLUE), (19, 17): ("S2_C", BLUE), (20, 17): ("RST_S", BLUE),
        (21, 17): ("M2_B", BLUE), (22, 17): ("M2_C", BLUE), (23, 17): ("RST_M", BLUE),
        (24, 14): ("H2_B", BLUE), (23, 14): ("H1_C", BLUE), (22, 14): ("RST_H", BLUE),
        (21, 14): ("OSC_OUT", GREEN), (20, 14): ("PAUSE_EN", ORANGE), (19, 14): ("SEC_CLK", BLUE),
        (9, 11): ("+5V", RED), (6, 8): ("+5V", RED), (9, 8): ("TH", BLUE),
        (8, 8): ("TH", BLUE), (7, 11): ("TH", BLUE), (20, 10): ("GND", GRAY),
        (24, 17): ("GND", GRAY), (18, 14): ("+5V", RED),
    }
    for (col, row), (name, colr) in labels.items():
        x, y = b.xy(col, row)
        if row in (14, 8):
            b.wire([(col, row), (col, row - 1.1)], colr, 0.25)
            vtxt(c, x, y + 1.5, name, 3.0, colr, angle=90)
        elif row in (17, 11):
            b.wire([(col, row), (col, row + 1.1)], colr, 0.25)
            vtxt(c, x, y - 1.5, name, 3.0, colr, angle=270)
        else:
            b.wire([(col, row), (col, row + 1.1)], colr, 0.25)
            txt(c, x, y - 2.6, name, 3.0, colr, align="c")
    # header pin labels
    hdr = [
        (37, 4, "J1", ["+5V", "GND", "SEC_CLK", "RST_S", "S2_B", "S2_C"]),
        (37, 12, "J2", ["+5V", "GND", "RST_S", "RST_M", "M2_B", "M2_C"]),
        (37, 20, "J3", ["+5V", "GND", "RST_M", "RST_H", "H2_B", "H1_C"]),
    ]
    for col, row0, name, pins in hdr:
        for i, sig in enumerate(pins):
            yy = row0 + i
            b.wire([(37, yy), (39, yy)], BLUE if i > 1 else (RED if i == 0 else GRAY), 0.22)
            txt(c, *b.xy(39.6, yy), sig, 3.1, BLUE if i > 1 else (RED if i == 0 else GRAY))
    # breakpoint labels + net names
    for row, name, net in [(5, "B2", "SEC_CLK"), (13, "B3", "RST_S"), (21, "B4", "RST_M")]:
        txt(c, *b.xy(34, row - 1.6), name, 3.2, ORANGE, align="c")
        b.wire([(34, row), (31.6, row)], BLUE, 0.25)
        txt(c, *b.xy(31.2, row - 0.6), net, 3.0, BLUE, align="r")
    b.wire([(34, 6), (37, 6)], INK, 0.28)
    b.wire([(34, 14), (37, 14)], INK, 0.28)
    b.wire([(34, 22), (37, 22)], INK, 0.28)
    # test points
    b.tp(10, 15, "TP OSC")
    b.wire([(10, 15), (8, 15)], GREEN, 0.25)
    b.tp(31, 20, "TP PAUSE")
    b.wire([(31, 20), (31, 18)], ORANGE, 0.25)
    # ---- legend above board ----
    rect(c, 12, 198, 194, 62, stroke=INK, fill=WHITE, lw=0.3, r=0.8)
    txt(c, 16, 254, "图例与读图说明", 6.8, INK, bold=True)
    for i, (colr, name) in enumerate([(RED, "+5V"), (INK, "GND"), (BLUE, "信号"), (GREEN, "OSC_OUT"),
                                      (ORANGE, "断点/TP")]):
        lx = 16 + i * 38
        line(c, [(lx, 248), (lx + 7, 248)], colr, 0.45)
        txt(c, lx + 8.5, 247, name, 4.0, colr)
    lns = [
        "本图为元件面顶视，连线在背面焊接；交叉线不焊，用绝缘线跨过。",
        "DIP 圆点在 1 脚；排针 1 脚已标号；B1~B4 为 2P 断点，拔掉跳线帽断开。",
        "J1/J2/J3 的 3~6 脚信号名见排针右侧标注，1 脚 +5V、2 脚 GND。",
        "TP：TP OSC（555 输出）、TP PAUSE（暂停节点）；SEC_CLK/RST 可在 J1~J3 或 IC10 引脚测。",
        "先焊 IC 座、电阻、排针、电容，再插 IC；上电前量 +5V/GND 不短路。",
        "调试顺序：555 1Hz → 暂停门控 → 秒板 → 分板 → 时板 → 联调。",
    ]
    for i, t in enumerate(lns):
        txt(c, 16, 240 - i * 5.4, t, 4.5, GRAY)

    # ---- right panel ----
    rect(c, 212, 14, 196, 256, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    section(c, 216, 264, "板卡信息", 8.0)
    txt(c, 216, 257, "J0 电源 2P（1 +5V，2 GND）；J1/J2/J3 为 6P 排针，引脚定义见各模块图", 4.8, GRAY)
    txt(c, 216, 252, "B1：总电源跳线（可串电流表）；B2/B3/B4：SEC_CLK、RST_S、RST_M 支路跳线", 4.8, GRAY)
    txt(c, 216, 247, "冒号 LED：4 只，每只串 220Ω，接 +5V 与 OSC_OUT 之间（长脚阳极接 220Ω，短脚阴极接 OSC_OUT）", 4.8, GRAY)
    # IC11 table
    section(c, 216, 238, "IC11  NE555 引脚网络", 6.6)
    t555 = [("脚", "名称", "网络/接法", "脚", "名称", "网络/接法"),
            ("1", "GND", "GND", "5", "CTRL", "C2 10nF → GND"),
            ("2", "TRIG", "TH（C1+、6 脚）", "6", "THRES", "TH"),
            ("3", "OUT", "OSC_OUT → LED、D 门 11 脚", "7", "DISCH", "R_A 与 RP1 之间"),
            ("4", "RESET", "+5V", "8", "VCC", "+5V")]
    table(c, 216, 234, [8, 14, 54, 8, 14, 54], t555, size=4.6, rh=4.2)
    # IC10 table
    section(c, 216, 206, "IC10  CD4081 四与门引脚网络", 6.6)
    t4081 = [("门", "输入脚", "输入网络", "输出脚", "输出网络", "功能"),
             ("A", "1, 2", "S2_B, S2_C", "3", "RST_S", "秒 60 复位"),
             ("B", "4, 5", "M2_B, M2_C", "6", "RST_M", "分 60 复位"),
             ("C", "8, 9", "H2_B, H1_C", "10", "RST_H", "时 24 复位"),
             ("D", "11, 12", "OSC_OUT, PAUSE_EN", "13", "SEC_CLK", "暂停门控"),
             ("—", "14 / 7", "+5V / GND", "—", "—", "供电")]
    table(c, 216, 202, [10, 16, 46, 14, 28, 34], t4081, size=4.6, rh=4.4)
    # header tables
    section(c, 216, 170, "J1 / J2 / J3 引脚定义", 6.6)
    thdr = [("脚", "J1（主控↔秒）", "J2（主控↔分）", "J3（主控↔时）"),
            ("1", "+5V", "+5V", "+5V"),
            ("2", "GND", "GND", "GND"),
            ("3", "SEC_CLK → 秒", "RST_S → 分（进位）", "RST_M → 时（进位）"),
            ("4", "RST_S → 秒（清零）", "RST_M → 分（清零）", "RST_H → 时（清零）"),
            ("5", "S2_B ← 秒", "M2_B ← 分", "H2_B ← 时"),
            ("6", "S2_C ← 秒", "M2_C ← 分", "H1_C ← 时")]
    table(c, 216, 166, [10, 54, 58, 58], thdr, size=4.6, rh=4.4)
    # notes
    section(c, 216, 128, "搭建与调试顺序", 6.8)
    notes = [
        "1. 先焊 IC 座、排针、电阻、电容，IC 最后插；NE555/CD4081 用 DIP 座。",
        "2. 先焊 +5V/GND 母线（行27/29），再焊 555 定时网络、LED、K4。",
        "3. B1 先不插；上电前量 +5V 与 GND 不短路，再插 B1 测 5V。",
        "4. TP OSC 应看到 1Hz 方波；调 RP1 使周期 = 1.000s（约 72K）。",
        "5. TP PAUSE 常态 5V，按 K4 变 0V；TP CLK 常态跟随 OSC，按 K4 停。",
        "6. 调好主控后再接 J1/J2/J3；先断 B2/B3/B4 逐块调，最后插回联调。",
        "7. 冒号 LED 若太亮，可把 4 只 220Ω 换成 330Ω~470Ω（不影响逻辑）。",
    ]
    for i, t in enumerate(notes):
        txt(c, 216, 120 - i * 5.4, t, 4.7, GRAY)
    txt(c, 216, 72, "元件清单（本板）", 6.8, INK, bold=True)
    bom = ["NE555 ×1（DIP-8 座）", "CD4081 ×1（DIP-14 座）", "1K ×1（K4 上拉）",
           "220Ω ×5（R_A 1 只 + LED 4 只）", "100K 电位器 ×1（RP1）",
           "10µF ×1（C1，注意正极）", "10nF ×1（C2）", "LED 红色 ×4（冒号）",
           "轻触按键 ×1（K4）", "2P 排针 ×5（J0、B1~B4）", "6P 排针 ×3（J1~J3）",
           "1P 排针 ×4（测试点）"]
    for i, t in enumerate(bom):
        txt(c, 216, 65 - i * 4.8, "· " + t, 4.6, GRAY)
    txt(c, 12, 3.2, "主控 / 秒脉冲板搭建图 2/5", 5.6, GRAY)
    txt(c, PW - 12, 3.2, "数字电子钟 · 万用板", 5.6, GRAY, align="r")
