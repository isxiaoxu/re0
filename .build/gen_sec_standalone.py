# -*- coding: utf-8 -*-
"""Standalone seconds module perfboard build diagram (A3, 2 pages)."""
from reportlab.pdfgen import canvas as cv
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FONT_PATH = "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"
pdfmetrics.registerFont(TTFont("WQY", FONT_PATH, subfontIndex=0))
FONT = "WQY"

INK = HexColor("#111111")
DARK = HexColor("#222222")
GRAY = HexColor("#555555")
LIGHT = HexColor("#999999")
PALE = HexColor("#F2F5F8")
PALE2 = HexColor("#E8F0F8")
RED = HexColor("#B3261E")
BLUE = HexColor("#1558A6")
GREEN = HexColor("#1B6E3A")
ORANGE = HexColor("#B45F06")
WHITE = white

W, H = landscape(A3)
PW, PH = W / mm, H / mm
CELL = 5.0
X0, Y0 = 14.0, 30.0


def X(c):
    return X0 + (c - 1) * CELL + CELL / 2


def Y(r):
    return Y0 + (r - 1) * CELL + CELL / 2


def txt(c, x, y, s, size=7, color=INK, align="l", bold=False):
    c.saveState()
    c.setFont(FONT, size)
    c.setFillColor(color)
    if bold:
        c.setLineWidth(0.16)
        c.setStrokeColor(color)
        t = c.beginText()
        if align == "c":
            w = pdfmetrics.stringWidth(s, FONT, size)
            t.setTextOrigin(x * mm - w / 2, y * mm)
        elif align == "r":
            w = pdfmetrics.stringWidth(s, FONT, size)
            t.setTextOrigin(x * mm - w, y * mm)
        else:
            t.setTextOrigin(x * mm, y * mm)
        t.setTextRenderMode(2)
        t.setFont(FONT, size)
        t.textLine(s)
        c.drawText(t)
    else:
        if align == "c":
            c.drawCentredString(x * mm, y * mm, s)
        elif align == "r":
            c.drawRightString(x * mm, y * mm, s)
        else:
            c.drawString(x * mm, y * mm, s)
    c.restoreState()


def txt_bg(c, x, y, s, size=4.0, color=BLUE, align="c", pad=0.35):
    w = pdfmetrics.stringWidth(s, FONT, size) / mm
    h = size * 0.35
    if align == "c":
        left = x - w / 2 - pad
    elif align == "r":
        left = x - w - pad
    else:
        left = x - pad
    c.saveState()
    c.setFillColor(WHITE)
    c.rect(left * mm, (y - h / 2 - pad) * mm, (w + 2 * pad) * mm,
           (h + 2 * pad) * mm, stroke=0, fill=1)
    c.restoreState()
    txt(c, x, y, s, size, color, align)


def line(c, pts, color=INK, width=0.35, dash=None):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(width * mm)
    c.setLineCap(1)
    c.setLineJoin(1)
    if dash:
        c.setDash(dash)
    p = c.beginPath()
    p.moveTo(pts[0][0] * mm, pts[0][1] * mm)
    for x, y in pts[1:]:
        p.lineTo(x * mm, y * mm)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()


def rect(c, x, y, w, h, stroke=INK, fill=None, lw=0.35, r=0, dash=None):
    c.saveState()
    c.setStrokeColor(stroke)
    c.setLineWidth(lw * mm)
    if dash:
        c.setDash(dash)
    if fill is not None:
        c.setFillColor(fill)
    if r:
        c.roundRect(x * mm, y * mm, w * mm, h * mm, r * mm,
                    stroke=1 if stroke else 0, fill=1 if fill is not None else 0)
    else:
        c.rect(x * mm, y * mm, w * mm, h * mm,
               stroke=1 if stroke else 0, fill=1 if fill is not None else 0)
    c.restoreState()


def pad(c, x, y, color=INK, r=0.62, fill=WHITE):
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(fill)
    c.setLineWidth(0.28 * mm)
    c.circle(x * mm, y * mm, r * mm, stroke=1, fill=1)
    c.restoreState()


def page_header(c, title, subtitle, page):
    rect(c, 6, 6, PW - 12, PH - 12, stroke=INK, fill=None, lw=0.45)
    rect(c, 8, 8, PW - 16, PH - 16, stroke=LIGHT, fill=None, lw=0.2)
    txt(c, 13, PH - 13, title, 15, INK, "l", bold=True)
    txt(c, 13, PH - 18.5, subtitle, 7.2, GRAY, "l")
    txt(c, PW - 13, PH - 13, f"第 {page} / 2 页", 10, INK, "r")
    txt(c, PW - 13, PH - 18.5, "独立秒模块 · 2026.12", 6.8, GRAY, "r")
    line(c, [(13, PH - 21), (PW - 13, PH - 21)], LIGHT, 0.25)


def draw_grid(c):
    # board outline
    rect(c, X0 - 3, Y0 - 3, 48 * CELL + 6, 36 * CELL + 6,
         stroke=INK, fill=None, lw=0.55)
    for i in range(49):
        xx = X0 + i * CELL
        col = LIGHT if i % 5 else GRAY
        lw = 0.13 if i % 5 else 0.22
        line(c, [(xx, Y0), (xx, Y0 + 36 * CELL)], col, lw)
    for j in range(37):
        yy = Y0 + j * CELL
        col = LIGHT if j % 5 else GRAY
        lw = 0.13 if j % 5 else 0.22
        line(c, [(X0, yy), (X0 + 48 * CELL, yy)], col, lw)
    # coordinate labels
    for i in range(1, 49):
        if i == 1 or i % 5 == 0:
            txt(c, X0 + (i - 0.5) * CELL, Y0 - 4.2, str(i), 4.0, GRAY, "c")
    for j in range(1, 37):
        if j == 1 or j % 5 == 0:
            txt(c, X0 - 4.2, Y0 + (j - 0.5) * CELL - 0.6, str(j), 4.0, GRAY, "r")
    txt(c, X0 + 48 * CELL + 2, Y0 - 4.2, "列", 4.5, GRAY, "r")
    txt(c, X0 - 4.2, Y0 + 36 * CELL + 1, "行", 4.5, GRAY, "r")


def draw_buses(c):
    yg, yv = Y(1), Y(2)
    line(c, [(X(3), yg), (X(45), yg)], INK, 0.85)
    line(c, [(X(3), yv), (X(45), yv)], RED, 0.85)
    txt_bg(c, X(2.2), yg, "GND", 5.2, INK, "r")
    txt_bg(c, X(2.2), yv, "+5V", 5.2, RED, "r")
    # J0 pads at right
    pad(c, X(45), yg, INK)
    pad(c, X(45), yv, RED)
    txt(c, X(45), yg - 3.4, "J0-2 GND", 4.4, INK, "c")
    txt(c, X(45), yv + 2.0, "J0-1 +5V", 4.4, RED, "c")
    txt(c, X(46.2), yg, "电源输入", 4.6, GRAY, "l")


def draw_dip(c, x_first, y_bottom, n, name, sub, bottom_nets, top_nets, pin1_dot=True):
    yb, yt = Y(y_bottom), Y(y_bottom + 3)
    xl, xr = X(x_first), X(x_first + n - 1)
    # body
    rect(c, xl - 2.4, yb + 2.8, (xr - xl) + 4.8, (yt - yb) - 5.6,
         stroke=INK, fill=PALE, lw=0.45, r=0.8)
    txt(c, (xl + xr) / 2, (yb + yt) / 2 + 1.4, name, 6.3, INK, "c", bold=True)
    txt(c, (xl + xr) / 2, (yb + yt) / 2 - 1.6, sub, 5.4, GRAY, "c")
    for i in range(n):
        xx = X(x_first + i)
        # bottom pin i+1
        pad(c, xx, yb, INK)
        line(c, [(xx, yb), (xx, yb + 2.8)], INK, 0.25)
        txt(c, xx, yb + 3.9, str(i + 1), 3.6, GRAY, "c")
        txt_bg(c, xx, yb - 2.4, bottom_nets[i], 3.9, BLUE, "c")
        # top pin 2n-i
        pad(c, xx, yt, INK)
        line(c, [(xx, yt), (xx, yt - 2.8)], INK, 0.25)
        txt(c, xx, yt - 4.0, str(2 * n - i), 3.6, GRAY, "c")
        txt_bg(c, xx, yt + 2.4, top_nets[i], 3.9, BLUE, "c")
    if pin1_dot:
        c.saveState()
        c.setFillColor(INK)
        c.circle((xl - 1.5) * mm, (yb + 4.2) * mm, 0.45 * mm, stroke=0, fill=1)
        c.restoreState()


def draw_display(c, c_first, name, bottom_nets, top_nets):
    yb, yt = Y(27), Y(30)
    xl, xr = X(c_first), X(c_first + 4)
    rect(c, xl - 3.0, yb + 2.2, (xr - xl) + 6.0, (yt - yb) - 0.4,
         stroke=INK, fill=PALE, lw=0.5, r=1.0)
    txt(c, (xl + xr) / 2, (yb + yt) / 2 + 1.6, name, 6.2, INK, "c", bold=True)
    txt(c, (xl + xr) / 2, (yb + yt) / 2 - 1.8, "CL5011AH 共阴", 4.7, GRAY, "c")
    # bottom pins 1..5 left->right
    for i in range(5):
        xx = X(c_first + i)
        pad(c, xx, yb, INK)
        line(c, [(xx, yb), (xx, yb + 2.2)], INK, 0.25)
        txt(c, xx, yb + 3.5, str(i + 1), 3.6, GRAY, "c")
        txt_bg(c, xx, yb - 2.5, bottom_nets[i], 4.0, BLUE, "c")
        # top pin 10-i
        pad(c, xx, yt, INK)
        line(c, [(xx, yt), (xx, yt - 2.2)], INK, 0.25)
        txt(c, xx, yt - 3.8, str(10 - i), 3.6, GRAY, "c")
        txt_bg(c, xx, yt + 3.3, top_nets[i], 4.0, BLUE, "c")


def draw_resistor(c, x, label, bot_net, top_net):
    yb, yt = Y(20), Y(24)
    pad(c, x, yb, INK, 0.55)
    pad(c, x, yt, INK, 0.55)
    line(c, [(x, yb), (x, yb + 4.2)], INK, 0.3)
    line(c, [(x, yt), (x, yt - 4.2)], INK, 0.3)
    rect(c, x - 1.4, yb + 4.2, 2.8, (yt - yb) - 8.4,
         stroke=INK, fill=WHITE, lw=0.4, r=0.6)
    txt(c, x + 2.1, (yb + yt) / 2 + 1.0, label, 4.2, DARK, "l")
    txt(c, x + 2.1, (yb + yt) / 2 - 1.8, "220", 4.0, GRAY, "l")
    txt_bg(c, x, yb - 2.3, bot_net, 3.8, BLUE, "c")
    txt_bg(c, x, yt + 2.3, top_net, 3.8, BLUE, "c")


def draw_connector(c):
    # 3-pin input header at x=4,5,6, y=8
    y = Y(8)
    rect(c, X(3.5), y - 2.8, 3 * CELL + 1, 5.6, stroke=INK, fill=PALE2,
         lw=0.4, r=0.6)
    names = ["1HZ", "GND", "+5V"]
    for i, nm in enumerate(names):
        xx = X(4 + i)
        pad(c, xx, y, INK)
        txt(c, xx, y + 2.3, str(i + 1), 3.6, GRAY, "c")
        txt(c, xx, y - 6.4, nm, 4.2, BLUE if i == 0 else (INK if i == 1 else RED), "c")
    txt(c, X(6.8), y + 4.7, "J_IN 输入排针", 4.8, DARK, "l")
    # GND / +5V taps: go down below header, then sideways, then down to buses
    line(c, [(X(5), y), (X(5), y - 4.4), (X(2.4), y - 4.4),
             (X(2.4), Y(1))], INK, 0.55)
    line(c, [(X(6), y), (X(6), y - 4.4), (X(7.4), y - 4.4),
             (X(7.4), Y(2))], RED, 0.55)
    # 1HZ route to CD4518 pin1 (20,6)
    pts = [(X(4), y + 2.8), (X(4), Y(11)), (X(18), Y(11)),
           (X(18), Y(6)), (X(20), Y(6))]
    line(c, pts, BLUE, 0.55)
    txt_bg(c, X(12), Y(11) + 2.4, "1HZ 脉冲（外部输入）", 4.6, BLUE, "c")
    # TP1
    pad(c, X(8), Y(11), BLUE, 0.7, WHITE)
    txt(c, X(8), Y(11) + 2.6, "TP1", 4.2, BLUE, "c")
    # RST output pad
    pad(c, X(44), Y(12), GREEN, 0.75, WHITE)
    txt(c, X(44), Y(12) + 3.2, "TP2 / RST 输出", 4.6, GREEN, "c")
    line(c, [(X(37), Y(6)), (X(37), Y(4.5)), (X(44), Y(4.5)),
             (X(44), Y(12))], GREEN, 0.55)
    txt_bg(c, X(40.5), Y(4.5) - 2.4, "RST = RST_S（60 秒复位，可作秒→分进位）", 4.4, GREEN, "c")


def draw_flow(c):
    y1, y2 = 244, 259
    boxes = [
        (14, 48, "1Hz 秒脉冲", "外部输入（J_IN-1）"),
        (64, 118, "CD4518 双 BCD 计数", "个位 + 十位（00~59）"),
        (134, 188, "CD4543 ×2 译码", "BCD → 七段 a~g"),
        (204, 258, "220Ω ×14 + CL5011AH ×2", "段限流 → 共阴数码管"),
    ]
    txt(c, 14, 263, "信号流向", 7.5, INK, "l", bold=True)
    for x1, x2, t1, t2 in boxes:
        rect(c, x1, y1, x2 - x1, y2 - y1, stroke=BLUE, fill=PALE2, lw=0.4, r=1.2)
        txt(c, (x1 + x2) / 2, y2 - 5.2, t1, 6.4, INK, "c", bold=True)
        txt(c, (x1 + x2) / 2, y2 - 9.6, t2, 5.2, GRAY, "c")
    for xa, xb in [(48, 64), (118, 134), (188, 204)]:
        line(c, [(xa + 1, (y1 + y2) / 2), (xb - 1, (y1 + y2) / 2)], BLUE, 0.6)
        line(c, [(xb - 2.2, (y1 + y2) / 2 + 1.1), (xb - 1, (y1 + y2) / 2),
                 (xb - 2.2, (y1 + y2) / 2 - 1.1)], BLUE, 0.6)
    txt(c, 14, 236.5,
        "反馈：十位 Q1/Q2 → CD4081 与门 → RST（十位=6 时清零，59→00；RST 下降沿可作秒→分进位）",
        5.6, GREEN, "l")


def draw_right_panel(c):
    x = 264
    y = 270
    txt(c, x, y, "读图说明", 10, INK, "l", bold=True)
    line(c, [(x, y - 1.8), (x + 34, y - 1.8)], BLUE, 0.45)
    notes = [
        "1. 这是元件面顶视图，每小格 = 1 个孔（2.54mm）。",
        "2. 同名网络标签（如 TA、RST、GND）用导线连在一起。",
        "3. 红线 = +5V 母线（第 2 行），黑线 = GND 母线（第 1 行）。",
        "4. 蓝色 = 信号/BCD/段线；绿色 = 复位/进位；橙色 = 测试点。",
        "5. 图上只画了 1HZ 和 RST 两条主走线，其余按第 2 页表格连线。",
        "6. IC 电源脚就近并 10nF 或 0.1µF 去耦（可选但推荐）。",
        "7. 交叉导线不焊，从背面绝缘跨过；只有同名网络才焊一起。",
        "8. 电阻排从左到右 f,g,e,d,c,b,a，与 CD4543 输出顺序一致。",
    ]
    yy = y - 6.5
    for s in notes:
        txt(c, x, yy, s, 5.5, DARK, "l")
        yy -= 4.6
    # legend
    yy -= 2
    txt(c, x, yy, "图例", 8.5, INK, "l", bold=True)
    yy -= 5.5
    items = [("GND / 地", INK), ("+5V", RED), ("信号 / BCD / 段线", BLUE),
             ("RST 复位 / 进位", GREEN), ("测试点 TP", ORANGE)]
    for s, col in items:
        line(c, [(x, yy + 1), (x + 8, yy + 1)], col, 0.7)
        txt(c, x + 10, yy, s, 5.4, DARK, "l")
        yy -= 4.8
    # quick steps
    yy -= 2
    txt(c, x, yy, "建议焊接顺序", 8.5, INK, "l", bold=True)
    yy -= 5.5
    steps = [
        "① 先焊 2 个数码管、2 个 IC 座、CD4518 座、CD4081 座。",
        "② 焊 14 只 220Ω 电阻（十位 7 只、个位 7 只）。",
        "③ 连第 1 行 GND、第 2 行 +5V 母线，接 J0 电源。",
        "④ 连 J_IN 的 1HZ→CD4518 的 1 脚；2 脚接 +5V。",
        "⑤ 连 CD4518→两片 CD4543 的 BCD（A/B/C/D）。",
        "⑥ 连 CD4543→220Ω→数码管各段；COM 3/8 脚接 GND。",
        "⑦ 连 CD4081：1、2 脚接十位 Q1/Q2，3 脚=RST。",
        "⑧ 检查短路后上电，先看显示 00，再送 1Hz 计数。",
    ]
    for s in steps:
        txt(c, x, yy, s, 5.3, DARK, "l")
        yy -= 4.9
    # caution box
    yy -= 2
    rect(c, x, yy - 33, 140, 36, stroke=ORANGE, fill=HexColor("#FFF8E8"),
         lw=0.4, r=1.2)
    txt(c, x + 3, yy - 3.5, "新手注意", 7.2, ORANGE, "l", bold=True)
    cautions = [
        "· 数码管 3、8 脚（COM）必须接 GND，否则不亮。",
        "· CD4543 的 1 脚 LE 接 +5V，6 脚 PH、7 脚 BL 接 GND。",
        "· CD4081 未用输入脚（4/5/8/9/11/12）接 GND，输出悬空。",
        "· 1Hz 信号源与本板必须共地，否则计数乱跳。",
        "· J0 接 5V：中心正极→+5V，外壳→GND；先量正负。",
        "· 先确认 5V 电源正负，再插电；1A 适配器短路会发热。",
    ]
    yc = yy - 8.2
    for s in cautions:
        txt(c, x + 3, yc, s, 4.9, DARK, "l")
        yc -= 4.4
    # key net quick reference
    rect(c, x, 64, 140, 46, stroke=BLUE, fill=PALE2, lw=0.4, r=1.2)
    txt(c, x + 3, 105, "关键网络速查", 7.2, BLUE, "l", bold=True)
    nets = [
        "1HZ  = CD4518 的 1 脚（秒脉冲输入，2 脚接 +5V）",
        "RST  = CD4081 的 3 脚，接 CD4518 的 7、15 脚",
        "T0~T3 = 十位 BCD；U0~U3 = 个位 BCD（Q0~Q3）",
        "TA~TG = 十位段线；UA~UG = 个位段线（经 220Ω）",
        "所有 GND 接第 1 行母线；所有 +5V 接第 2 行母线",
        "NC = 悬空；TP1/TP2 = 测试点（可接表笔/示波器）",
    ]
    yn = 98.2
    for s in nets:
        txt(c, x + 3, yn, s, 5.1, DARK, "l")
        yn -= 5.4


def page1(c):
    page_header(c,
                "数字电子钟 · 独立秒模块万用板搭建图（只做 00~59 秒）",
                "输入：外部 1Hz 脉冲 + 5V  |  CD4518×1 + CD4543×2 + CL5011AH×2 + CD4081×1（只用 1 个与门）  |  元件面顶视，每格 1 孔",
                1)
    draw_grid(c)
    draw_buses(c)
    draw_flow(c)
    draw_connector(c)

    # CD4518
    draw_dip(c, 20, 6, 8, "IC1  CD4518", "双 BCD 计数器",
             ["1HZ", "+5V", "U0", "U1", "U2", "U3", "RST", "GND"],
             ["+5V", "RST", "T3", "T2", "T1", "T0", "GND", "U3"])
    # CD4081
    draw_dip(c, 35, 6, 7, "IC10  CD4081", "四与门（只用 1 个）",
             ["T1", "T2", "RST", "GND", "GND", "NC", "GND"],
             ["+5V", "NC", "GND", "GND", "NC", "GND", "GND"])
    # CD4543 tens / units
    draw_dip(c, 10, 13, 8, "IC8  CD4543", "十位译码",
             ["+5V", "T2", "T1", "T3", "T0", "GND", "GND", "GND"],
             ["+5V", "TF_D", "TG_D", "TE_D", "TD_D", "TC_D", "TB_D", "TA_D"])
    draw_dip(c, 26, 13, 8, "IC9  CD4543", "个位译码",
             ["+5V", "U2", "U1", "U3", "U0", "GND", "GND", "GND"],
             ["+5V", "UF_D", "UG_D", "UE_D", "UD_D", "UC_D", "UB_D", "UA_D"])

    # resistor banks: order f,g,e,d,c,b,a matches CD4543 top-row outputs left->right
    for i, seg in enumerate("fgedcba"):
        draw_resistor(c, X(8 + 2 * i), f"R_T{seg}", f"T{seg.upper()}_D", f"T{seg.upper()}")
        draw_resistor(c, X(24 + 2 * i), f"R_U{seg}", f"U{seg.upper()}_D", f"U{seg.upper()}")

    # displays
    draw_display(c, 10, "十位 DS_T",
                 ["TE", "TD", "GND", "TC", "NC"],
                 ["TG", "TF", "GND", "TA", "TB"])
    draw_display(c, 26, "个位 DS_U",
                 ["UE", "UD", "GND", "UC", "NC"],
                 ["UG", "UF", "GND", "UA", "UB"])

    draw_right_panel(c)


# ------------------------- page 2 tables -------------------------

def table(c, x, y, title, headers, rows, widths, row_h=5.0, font=5.2, title_size=8.2):
    txt(c, x, y, title, title_size, INK, "l", bold=True)
    tw = sum(widths)
    line(c, [(x, y - 1.8), (x + tw, y - 1.8)], BLUE, 0.4)
    yy = y - 4.2
    # header
    rect(c, x, yy - row_h + 0.8, tw, row_h, stroke=INK, fill=PALE2, lw=0.3)
    cx = x
    for h, w in zip(headers, widths):
        txt(c, cx + 1.0, yy - row_h + 2.4, h, font, INK, "l", bold=True)
        cx += w
    yy -= row_h
    for row in rows:
        rect(c, x, yy - row_h + 0.8, tw, row_h, stroke=LIGHT, fill=None, lw=0.18)
        cx = x
        for val, w in zip(row, widths):
            txt(c, cx + 1.0, yy - row_h + 2.4, str(val), font, DARK, "l")
            cx += w
        yy -= row_h
    # vertical lines
    cx = x
    for w in widths[:-1]:
        cx += w
        line(c, [(cx, y - 4.2), (cx, yy + 0.8)], LIGHT, 0.18)
    return yy


def page2(c):
    page_header(c,
                "独立秒模块 · 接线表与调试（配合第 1 页搭建图使用）",
                "按表逐脚核对：CD4518 计数器 → CD4543 译码 → 220Ω → CL5011AH；CD4081 一个与门完成 60 秒复位",
                2)

    # Left column: CD4518
    rows4518 = [
        ("1", "CP0A", "1HZ 输入（外部秒脉冲）"),
        ("2", "CP1A", "+5V"),
        ("3", "Q0A", "个位 CD4543 的 A（5 脚）/ 网络 U0"),
        ("4", "Q1A", "个位 CD4543 的 B（3 脚）/ U1"),
        ("5", "Q2A", "个位 CD4543 的 C（2 脚）/ U2"),
        ("6", "Q3A", "个位 CD4543 的 D（4 脚）/ U3；同时接 10 脚"),
        ("7", "MRA", "RST（60 秒复位）"),
        ("8", "VSS", "GND"),
        ("9", "CP0B", "GND"),
        ("10", "CP1B", "接 6 脚 Q3A（个位 9→0 下降沿进位）"),
        ("11", "Q0B", "十位 CD4543 的 A（5 脚）/ T0"),
        ("12", "Q1B", "十位 CD4543 的 B（3 脚）/ T1；接 CD4081 1 脚"),
        ("13", "Q2B", "十位 CD4543 的 C（2 脚）/ T2；接 CD4081 2 脚"),
        ("14", "Q3B", "十位 CD4543 的 D（4 脚）/ T3"),
        ("15", "MRB", "RST（60 秒复位）"),
        ("16", "VDD", "+5V"),
    ]
    y = table(c, 14, 266, "IC1  CD4518（DIP-16）", ["脚", "名称", "连接到"],
              rows4518, [10, 18, 92], row_h=4.9, font=5.1)

    rows4081 = [
        ("1", "1A", "CD4518 的 12 脚 Q1B（T1）"),
        ("2", "1B", "CD4518 的 13 脚 Q2B（T2）"),
        ("3", "1Y", "RST = RST_S（接 CD4518 7、15 脚；可引到 TP2）"),
        ("4", "2A", "GND（未用门输入接地）"),
        ("5", "2B", "GND"),
        ("6", "2Y", "悬空（未用输出）"),
        ("7", "VSS", "GND"),
        ("8", "3A", "GND（未用门输入接地）"),
        ("9", "3B", "GND"),
        ("10", "3Y", "悬空"),
        ("11", "4A", "GND（未用门输入接地）"),
        ("12", "4B", "GND"),
        ("13", "4Y", "悬空"),
        ("14", "VDD", "+5V"),
    ]
    table(c, 14, y - 4, "IC10  CD4081（DIP-14，只用第 1 个与门）", ["脚", "名称", "连接到"],
          rows4081, [10, 18, 92], row_h=4.9, font=5.1)

    # Middle: CD4543
    rows4543 = [
        ("1", "LE", "+5V（锁存透明）"),
        ("2", "C", "Q2（十位 T2 / 个位 U2）"),
        ("3", "B", "Q1（十位 T1 / 个位 U1）"),
        ("4", "D", "Q3（十位 T3 / 个位 U3）"),
        ("5", "A", "Q0（十位 T0 / 个位 U0）"),
        ("6", "PH", "GND（共阴数码管）"),
        ("7", "BL", "GND（不消隐）"),
        ("8", "VSS", "GND"),
        ("9", "Qa", "经 220Ω 到数码管 a（7 脚）"),
        ("10", "Qb", "经 220Ω 到数码管 b（6 脚）"),
        ("11", "Qc", "经 220Ω 到数码管 c（4 脚）"),
        ("12", "Qd", "经 220Ω 到数码管 d（2 脚）"),
        ("13", "Qe", "经 220Ω 到数码管 e（1 脚）"),
        ("14", "Qg", "经 220Ω 到数码管 g（10 脚）"),
        ("15", "Qf", "经 220Ω 到数码管 f（9 脚）"),
        ("16", "VDD", "+5V"),
    ]
    y2 = table(c, 148, 266, "IC8 / IC9  CD4543（DIP-16，两片接法相同）",
               ["脚", "名称", "连接到"], rows4543, [10, 18, 88], row_h=4.9, font=5.1)

    rows_disp = [
        ("1", "e", "经 220Ω 接 Qe（CD4543 13 脚）"),
        ("2", "d", "经 220Ω 接 Qd（12 脚）"),
        ("3", "COM", "GND"),
        ("4", "c", "经 220Ω 接 Qc（11 脚）"),
        ("5", "dp", "悬空不用"),
        ("6", "b", "经 220Ω 接 Qb（10 脚）"),
        ("7", "a", "经 220Ω 接 Qa（9 脚）"),
        ("8", "COM", "GND"),
        ("9", "f", "经 220Ω 接 Qf（15 脚）"),
        ("10", "g", "经 220Ω 接 Qg（14 脚）"),
    ]
    table(c, 148, y2 - 4, "DS_T / DS_U  CL5011AH（共阴，两片相同）",
          ["脚", "段", "连接到"], rows_disp, [10, 14, 92], row_h=4.9, font=5.1)

    # Right: resistor mapping
    rows_r = [
        ("a", "Qa / 9 脚", "a / 7 脚", "R_Ta / R_Ua"),
        ("b", "Qb / 10 脚", "b / 6 脚", "R_Tb / R_Ub"),
        ("c", "Qc / 11 脚", "c / 4 脚", "R_Tc / R_Uc"),
        ("d", "Qd / 12 脚", "d / 2 脚", "R_Td / R_Ud"),
        ("e", "Qe / 13 脚", "e / 1 脚", "R_Te / R_Ue"),
        ("f", "Qf / 15 脚", "f / 9 脚", "R_Tf / R_Uf"),
        ("g", "Qg / 14 脚", "g / 10 脚", "R_Tg / R_Ug"),
    ]
    table(c, 280, 266, "14 只 220Ω 电阻对应表（T=十位，U=个位）",
          ["段", "CD4543 输出", "数码管脚", "电阻"], rows_r,
          [10, 32, 32, 38], row_h=5.0, font=5.1)

    # BOM
    bom = [
        ("CD4518", "1 片", "DIP-16 + IC 座"),
        ("CD4543", "2 片", "DIP-16 + IC 座"),
        ("CD4081", "1 片", "DIP-14 + IC 座（只用 1 门）"),
        ("CL5011AH", "2 只", "共阴数码管（十位/个位）"),
        ("220Ω", "14 只", "每位数码管 7 只"),
        ("5V 电源", "1 个", "5V 1A 适配器 + DC 母座"),
        ("排针/排母", "若干", "J_IN 3P、J0 2P、TP 1P"),
    ]
    table(c, 280, 212, "元件清单", ["元件", "数量", "备注"], bom,
          [26, 18, 68], row_h=5.2, font=5.1)

    # Debug steps
    x = 280
    y = 160
    txt(c, x, y, "上电调试步骤", 8.5, INK, "l", bold=True)
    line(c, [(x, y - 1.8), (x + 112, y - 1.8)], BLUE, 0.4)
    steps = [
        "1. 断电检查：+5V 与 GND 不短路；IC 方向、电解电容（如有）极性。",
        "2. 接 5V 电源（J0），先不接 1Hz；量 CD4518 的 16 脚≈5V、8 脚=0V。",
        "3. 上电应显示 00；若某段不亮，查该段 220Ω、CD4543 输出、COM 脚。",
        "4. 把 1Hz 信号接入 J_IN 的 1 脚，GND 与 J_IN 的 2 脚共地。",
        "5. 观察每秒加 1：00→01→…→59→00；十位在个位 9→0 时进位。",
        "6. 若个位不计数：查 1 脚脉冲、2 脚 +5V、7/15 脚是否被误拉高。",
        "7. 若十位不进位：查 10 脚是否接 6 脚 Q3A、9 脚是否接 GND。",
        "8. 若 01→02 或 33→34 误清零：RST 对 GND 并 10nF 电容试一下。",
        "9. 若显示乱码：核对 CD4543 的 A=Q0、B=Q1、C=Q2、D=Q3。",
        "10. 正常后，把 RST（CD4081 3 脚）引到 TP2，作为秒→分进位备用。",
    ]
    yy = y - 6.5
    for s in steps:
        txt(c, x, yy, s, 5.3, DARK, "l")
        yy -= 5.6

    # note box
    rect(c, x, 35, 112, 44, stroke=GREEN, fill=HexColor("#F1F8F2"), lw=0.4, r=1.2)
    txt(c, x + 3, 73, "与完整版的区别", 7.2, GREEN, "l", bold=True)
    diff = [
        "· 不用 555、K1、J1；1Hz 由外部直接进 CD4518 的 1 脚。",
        "· RST 由本板 CD4081 的一个与门产生（十位=6 时清零）。",
        "· 不用 CD4081 的另外 3 个门，输入接地、输出悬空。",
        "· 若以后接分模块，RST 可作“秒→分”进位（下降沿有效）。",
    ]
    yd = 66
    for s in diff:
        txt(c, x + 3, yd, s, 5.1, DARK, "l")
        yd -= 5.4

    # left bottom: checklist
    rect(c, 14, 30, 122, 60, stroke=GREEN, fill=HexColor("#F1F8F2"), lw=0.4, r=1.2)
    txt(c, 17, 84, "焊接/上电前检查清单", 7.4, GREEN, "l", bold=True)
    checks = [
        "□ IC 座缺口方向一致，1 脚标记清楚；芯片最后插。",
        "□ 14 只 220Ω 串在 CD4543 输出与数码管之间（不是短接）。",
        "□ 数码管 3、8 脚（COM）都接 GND；dp 5 脚悬空。",
        "□ CD4543：1 脚 +5V；6 脚 PH、7 脚 BL 都接 GND。",
        "□ CD4081 未用输入 4/5/8/9/11/12 脚接 GND，输出悬空。",
        "□ CD4518：2 脚 +5V、9 脚 GND、10 脚接 6 脚 Q3A。",
        "□ 1Hz 信号源与本板共地（GND 连 GND）。",
        "□ 上电前量 +5V 与 GND，确认不短路；电源极性正确。",
    ]
    yk = 77
    for s in checks:
        txt(c, 17, yk, s, 5.0, DARK, "l")
        yk -= 5.6

    # middle bottom: troubleshooting table
    rows_fix = [
        ("数码管不亮", "COM 3/8 脚没接地；LE 不是 +5V；PH/BL 接错", "按表检查 3/8、1、6、7 脚"),
        ("显示乱码/缺段", "A/B/C/D 接错；某段 220Ω 漏焊或虚焊", "A=Q0、B=Q1、C=Q2、D=Q3；逐段查"),
        ("个位不计数", "1 脚没有 1Hz；2 脚没接 +5V；MR 被拉高", "量 1 脚脉冲；查 2 脚和 7 脚"),
        ("十位不进位", "10 脚没接 6 脚 Q3A；9 脚没接地", "补线；确认 10 脚接 6 脚"),
        ("到 60 不清零", "CD4081 的 1/2 脚没接十位 Q1/Q2；3 脚没接 MR", "1 脚接 12 脚、2 脚接 13 脚、3 脚接 7/15 脚"),
        ("01→02 或 33→34 误清零", "复位与门毛刺", "RST 对 GND 并 10nF 电容试一下"),
        ("计数乱跳/停住", "1Hz 信号与板不共地；电源纹波大", "共地；IC 电源脚并 0.1µF"),
        ("某一位一直 0 或 9", "BCD 线断/短路；计数器 MR 悬空", "查 Q0~Q3 连线和 7/15 脚"),
    ]
    table(c, 148, 108, "常见故障排查", ["现象", "可能原因", "处理"],
          rows_fix, [28, 52, 48], row_h=5.2, font=4.9, title_size=7.4)

    txt(c, 148, 47,
        "正常现象：上电显示 00；每来一个 1Hz 脉冲加 1；59 后回到 00。",
        5.2, GREEN, "l")
    txt(c, 148, 41,
        "RST 只在十位=6 的瞬间为高，正常看不到“60”；可用示波器在 TP2 看窄脉冲。",
        5.2, GRAY, "l")

    # bottom footer note
    txt(c, 14, 18, "提示：本图不是 1:1 打印尺寸；焊接时按板边列/行号数孔，每格 1 孔（2.54mm）。",
        5.5, GRAY, "l")
    txt(c, 14, 12, "交叉导线不焊，从背面绝缘跨过；只有同名网络才焊在一起。",
        5.5, GRAY, "l")


def main():
    out = "/workspace/out/独立秒模块_万用板搭建图.pdf"
    c = cv.Canvas(out, pagesize=landscape(A3))
    c.setTitle("独立秒模块 万用板搭建图")
    page1(c)
    c.showPage()
    page2(c)
    c.showPage()
    c.save()
    print(out)


if __name__ == "__main__":
    main()
