# -*- coding: utf-8 -*-
"""Perfboard pages for the second / minute / hour boards."""
from perf_helpers import *
from perf_board import Board

MOD = {
    "sec": dict(sheet=3, title="万用板搭建图  秒板（60 进制 00~59 秒）",
                sub="CD4518×1 + CD4543×2 + CL5011AH×2 + 14×220Ω + K1/R_S1 | 板尺寸 48×36 孔（122×91mm，2.54mm 间距）",
                ds_l="DS5 秒十", ds_r="DS6 秒个", ic="IC1", dec_l="IC8", dec_r="IC9",
                j="J1", b="B2", set_kind="sec", k="K1", r="R_S1 100K", d="", rd="",
                range="00~59", ck="SEC_CLK", cp="SEC_CP", rst="RST_S",
                qb="S2_B", qc="S2_C", u="S1", t="S2", carry="RST_S → 分进位"),
    "min": dict(sheet=4, title="万用板搭建图  分板（60 进制 00~59 分）",
                sub="CD4518×1 + CD4543×2 + CL5011AH×2 + 14×220Ω + K2/D3/R_M1 | 板尺寸 48×36 孔（122×91mm）",
                ds_l="DS3 分十", ds_r="DS4 分个", ic="IC2", dec_l="IC6", dec_r="IC7",
                j="J2", b="B3", set_kind="carry", k="K2", r="R_M1 100K", d="D3", rd="R_M1 100K",
                range="00~59", ck="RST_S", cp="M1_CP", rst="RST_M",
                qb="M2_B", qc="M2_C", u="M1", t="M2", carry="RST_M → 时进位"),
    "hour": dict(sheet=5, title="万用板搭建图  时板（24 进制 00~23 时）",
                 sub="CD4518×1 + CD4543×2 + CL5011AH×2 + 14×220Ω + K3/D4/R_H1 | 板尺寸 48×36 孔（122×91mm）",
                 ds_l="DS1 时十", ds_r="DS2 时个", ic="IC3", dec_l="IC4", dec_r="IC5",
                 j="J3", b="B4", set_kind="carry", k="K3", r="R_H1 220K", d="D4", rd="R_H1 220K",
                 range="00~23", ck="RST_M", cp="H1_CP", rst="RST_H",
                 qb="H2_B", qc="H1_C", u="H1", t="H2", carry="RST_H 清零"),
}


def seg_wires(b, C):
    """Resistor bank -> display pin routes for a display whose bottom-left pin is at col C."""
    r = [
        [(C + 5, 7), (C + 5, 4), (C + 3, 4), (C + 3, 2)],                    # a -> pin7
        [(C + 4, 7), (C + 4, 6), (C + 6, 6), (C + 6, 2), (C + 4, 2)],        # b -> pin6
        [(C + 3, 7), (C + 3, 5)],                                            # c -> pin4
        [(C + 2, 7), (C + 2, 4), (C + 1, 4), (C + 1, 5)],                    # d -> pin2
        [(C + 1, 7), (C + 1, 6), (C, 6), (C, 5)],                            # e -> pin1
        [(C - 1, 7), (C - 1, 3), (C + 1, 3), (C + 1, 2)],                    # f -> pin9
        [(C, 7), (C, 6), (C - 1.5, 6), (C - 1.5, 2), (C, 2)],                # g -> pin10
    ]
    for pts in r:
        b.wire(pts, GREEN, 0.28)


def draw_module(c, key):
    m = MOD[key]
    page_border(c, m["title"], m["sub"], m["sheet"], 5)
    b = Board(c, 14, 44, 48, 36, 4.6)
    b.draw("元件面（顶视）  坐标：列 1~48 从左到右，行 1~36 从上到下；孔距 2.54mm")
    # ---- displays & resistor banks ----
    b.display(8, 5, m["ds_l"])
    b.display(30, 5, m["ds_r"])
    for col in range(7, 14):
        b.res_v(col, 7, 11, value="220")
    for col in range(29, 36):
        b.res_v(col, 7, 11, value="220")
    seg_wires(b, 8)
    seg_wires(b, 30)
    # ---- ICs ----
    b.dip(6, 17, 16, m["dec_l"] + " CD4543")
    b.dip(28, 17, 16, m["dec_r"] + " CD4543")
    b.dip(18, 27, 16, m["ic"] + " CD4518")
    # decoder output -> resistor (straight vertical)
    for col in range(7, 14):
        b.wire([(col, 11), (col, 14)], BLUE, 0.28)
    for col in range(29, 36):
        b.wire([(col, 11), (col, 14)], BLUE, 0.28)
    # ---- BCD: counter -> decoders ----
    for pts in [
        [(20, 27), (20, 26.4), (20.4, 26.4), (20.4, 22.2), (32, 22.2), (32, 17)],
        [(21, 27), (21, 26.1), (21.4, 26.1), (21.4, 21.4), (30, 21.4), (30, 17)],
        [(22, 27), (22, 25.8), (22.4, 25.8), (22.4, 20.6), (29, 20.6), (29, 17)],
        [(23, 27), (23, 25.5), (23.4, 25.5), (23.4, 19.8), (31, 19.8), (31, 17)],
        [(23, 24), (23, 23.6), (22.7, 23.6), (22.7, 18.2), (10, 18.2), (10, 17)],
        [(22, 24), (22, 23.2), (21.7, 23.2), (21.7, 19.0), (8, 19.0), (8, 17)],
        [(21, 24), (21, 22.8), (20.7, 22.8), (20.7, 20.0), (7, 20.0), (7, 17)],
        [(20, 24), (20, 22.5), (19.7, 22.5), (19.7, 21.0), (9, 21.0), (9, 17)],
        [(23, 27), (23, 28), (26, 28), (26, 23), (24, 23), (24, 24)],
    ]:
        b.wire(pts, BLUE, 0.28)
    # ---- setting network ----
    if m["set_kind"] == "sec":
        b.res_h(5, 8, 30, value=m["r"])
        b.wire([(8, 30), (11, 30)], INK, 0.3)
        dot(c, *b.xy(9, 30))
        b.button(11, 13, 30, m["k"])
        b.wire([(13, 30), (13, 33)], RED, 0.3)
        b.wire([(9, 30), (9, 28.5), (18, 28.5), (18, 27)], INK, 0.3)
        b.wire([(9, 30), (9, 31.6)], INK, 0.25)
        b.tp(9, 31.6, "TP " + m["cp"])
    else:
        b.diode_h(5, 7, 30, value=m["d"] + " 1N4148")
        b.wire([(7, 30), (10, 30)], INK, 0.3)
        dot(c, *b.xy(8, 30))
        b.res_v(8, 31, 33, value=m["rd"].split()[-1])
        b.wire([(8, 33), (8, 35)], INK, 0.3)
        b.button(10, 12, 30, m["k"])
        b.wire([(12, 30), (12, 33)], RED, 0.3)
        b.wire([(8, 30), (8, 28.5), (18, 28.5), (18, 27)], INK, 0.3)
        b.wire([(10, 30), (10, 31.6)], INK, 0.25)
        b.tp(10, 31.6, "TP " + m["cp"])
    # ---- header, breakpoint, power ----
    b.header(44, 26, 6, m["j"], vertical=True)
    b.header(38, 28, 2, m["b"], vertical=False)
    b.wire([(44, 28), (39, 28)], INK, 0.3)
    b.wire([(38, 28), (37, 28), (37, 29.5), (5, 29.5), (5, 30)], INK, 0.3)
    b.wire([(44, 29), (24, 29), (24, 27)], INK, 0.3)
    b.wire([(24, 29), (17.5, 29), (17.5, 23), (19, 23), (19, 24)], INK, 0.3)
    b.wire([(44, 26), (42, 26), (42, 33)], RED, 0.35)
    b.wire([(44, 27), (41.5, 27), (41.5, 35)], INK, 0.35)
    b.wire([(10, 33), (46, 33)], RED, 0.55)
    b.wire([(4, 35), (46, 35)], INK, 0.55)
    txt(c, *b.xy(10.4, 31.6), "+5V 母线", 3.2, RED)
    txt(c, *b.xy(4.4, 33.7), "GND 母线", 3.2, GRAY)
    # power / control stubs
    for col, row, name, colr in [
        (19, 27, "+5V", RED), (18, 24, "+5V", RED), (25, 27, "GND", GRAY), (25, 24, "GND", GRAY),
        (6, 17, "+5V", RED), (6, 14, "+5V", RED), (13, 17, "GND", GRAY),
        (11, 17, "GND", GRAY), (12, 17, "GND", GRAY),
        (28, 17, "+5V", RED), (28, 14, "+5V", RED), (35, 17, "GND", GRAY),
        (33, 17, "GND", GRAY), (34, 17, "GND", GRAY),
        (10, 5, "GND", GRAY), (10, 2, "GND", GRAY),
        (32, 5, "GND", GRAY), (32, 2, "GND", GRAY),
    ]:
        b.wire([(col, row), (col, row - 1.2)], colr, 0.25)
        txt(c, *b.xy(col, row - 2.0), name, 3.0, colr, align="c")
    # header signal stubs
    for row, name in [(30, m["qb"]), (31, m["qc"])]:
        b.wire([(44, row), (46, row)], BLUE, 0.25)
        txt(c, *b.xy(46.6, row), name, 3.0, BLUE)
    txt(c, *b.xy(36, 26.5), "B 断点：" + m["ck"], 3.4, ORANGE)
    txt(c, *b.xy(24.5, 30.2), "→ " + m["carry"], 3.4, GRAY)
    # legend above board
    rect(c, 12, 214, 224, 46, stroke=INK, fill=WHITE, lw=0.3, r=0.8)
    txt(c, 16, 255, "图例与读图说明", 6.8, INK, bold=True)
    for i, (colr, name) in enumerate([(RED, "+5V"), (INK, "GND"), (BLUE, "BCD/控制"),
                                      (GREEN, "段线/信号"), (ORANGE, "断点/测试点")]):
        lx = 16 + i * 43
        line(c, [(lx, 249), (lx + 8, 249)], colr, 0.45)
        txt(c, lx + 9.5, 248, name, 4.2, colr)
    notes = [
        "本图为元件面顶视，连线在背面焊接；交叉线不焊，用绝缘线跨过，同一网络才可焊在一起。",
        "标 +5V / GND 的短桩：就近接到下方 +5V（行33）或 GND（行35）母线。",
        "DIP 圆点在 1 脚；数码管 1 脚在左下；排针 1 脚已标号；断点 B 拔掉跳线帽即可断开本板。",
        "先焊 IC 座、电阻、排针，再焊数码管和电解电容，IC 最后插；上电前先量 +5V/GND 不短路。",
    ]
    for i, t in enumerate(notes):
        txt(c, 16, 241 - i * 5.2, t, 4.5, GRAY)
    # ---- right panel ----
    rect(c, 244, 14, 164, 256, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    section(c, 248, 264, "板卡信息", 8.0)
    txt(c, 248, 257, f'{m["j"]} 6P 排针（1 +5V / 2 GND / 3 {m["ck"]} / 4 {m["rst"]} / 5 {m["qb"]} / 6 {m["qc"]}）',
        4.8, GRAY)
    txt(c, 248, 252, f'断点 {m["b"]}：串在 {m["ck"]} 进板处，拔掉跳线帽可单独调试本板', 4.8, GRAY)
    txt(c, 248, 247, "数码管段电阻：14×220Ω；限流后接 DS 段脚；COM(3,8) 接 GND", 4.8, GRAY)
    # IC pin tables
    def ic_table(x, y, title, rows, w1=44, w2=44):
        section(c, x, y, title, 6.6)
        table(c, x, y - 4, [8, w1 - 8, 8, w2 - 8], rows, size=4.5, rh=4.0)
    ic1 = [
        ("脚", "网络", "脚", "网络"),
        ("1", m["cp"], "9", "GND"), ("2", "+5V", "10", m["u"] + "_D"),
        ("3", m["u"] + "_A", "11", m["t"] + "_A"), ("4", m["u"] + "_B", "12", m["t"] + "_B"),
        ("5", m["u"] + "_C", "13", m["t"] + "_C"), ("6", m["u"] + "_D", "14", "NC"),
        ("7", m["rst"], "15", m["rst"]), ("8", "GND", "16", "+5V"),
    ]
    ic_table(248, 238, f'{m["ic"]}  CD4518 引脚网络', ic1)
    decl = [
        ("脚", "网络", "脚", "网络"),
        ("1", "+5V", "9", "a→220Ω"), ("2", m["t"] + "_C", "10", "b→220Ω"),
        ("3", m["t"] + "_B", "11", "c→220Ω"), ("4", m["t"] + "_D", "12", "d→220Ω"),
        ("5", m["t"] + "_A", "13", "e→220Ω"), ("6", "GND", "14", "g→220Ω"),
        ("7", "GND", "15", "f→220Ω"), ("8", "GND", "16", "+5V"),
    ]
    ic_table(248, 195, f'{m["dec_l"]}  CD4543（十位）引脚网络', decl)
    decr = [
        ("脚", "网络", "脚", "网络"),
        ("1", "+5V", "9", "a→220Ω"), ("2", m["u"] + "_C", "10", "b→220Ω"),
        ("3", m["u"] + "_B", "11", "c→220Ω"), ("4", m["u"] + "_D", "12", "d→220Ω"),
        ("5", m["u"] + "_A", "13", "e→220Ω"), ("6", "GND", "14", "g→220Ω"),
        ("7", "GND", "15", "f→220Ω"), ("8", "GND", "16", "+5V"),
    ]
    ic_table(248, 152, f'{m["dec_r"]}  CD4543（个位）引脚网络', decr)
    # display pin table
    section(c, 248, 109, "CL5011AH 段脚 → 电阻列", 6.6)
    disp = [("段", "脚", "电阻列", "段", "脚", "电阻列"),
            ("a", "7", "13 / 35", "e", "1", "9 / 31"),
            ("b", "6", "12 / 34", "f", "9", "7 / 29"),
            ("c", "4", "11 / 33", "g", "10", "8 / 30"),
            ("d", "2", "10 / 32", "COM", "3,8", "GND")]
    table(c, 248, 105, [10, 10, 28, 10, 10, 28], disp, size=4.5, rh=4.0)
    # notes
    section(c, 248, 78, "搭建顺序与检查", 6.8)
    notes = [
        "1. 先焊 IC 座，再焊排针、电阻、数码管，最后插 IC；",
        "2. 电源母线 +5V(行33)/GND(行35) 先焊，再逐级焊信号线；",
        "3. 背面走线用色线：红 +5V、黑 GND、蓝 BCD、绿 段线、其他控制；",
        "4. 交叉线不焊接，用绝缘线跨过；同一网络才可焊在一起；",
        "5. 焊完先不插 IC，量 +5V/GND 不短路，再插 IC 上电；",
        f'6. 调试：先断 {m["b"]}，从 {m["j"]}-3 注入信号或用 K 键手动，',
        "   确认本板计数/显示正常，再插回跳线帽联调。",
    ]
    for i, t in enumerate(notes):
        txt(c, 248, 70 - i * 5.2, t, 4.7, GRAY)
    txt(c, 248, 28, "注：本图为元件面顶视图；实际连线在背面焊接，", 4.5, LGRAY)
    txt(c, 248, 23, "元件面只插元件，引脚穿过孔后在背面走线。", 4.5, LGRAY)
    cn = {"sec": "秒板", "min": "分板", "hour": "时板"}[key]
    txt(c, 12, 3.2, f'{cn}搭建图 {m["sheet"]}/5', 5.6, GRAY)
    txt(c, PW - 12, 3.2, "数字电子钟 · 万用板", 5.6, GRAY, align="r")
