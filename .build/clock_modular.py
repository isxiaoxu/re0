# -*- coding: utf-8 -*-
"""Modular digital clock diagrams: total schematic, second/minute/hour modules, connection diagram."""
from reportlab.pdfgen import canvas as cv
from reportlab.lib.pagesizes import A3, A2, landscape
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

FONT_PATH = "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"
pdfmetrics.registerFont(TTFont("WQY", FONT_PATH, subfontIndex=0))
FONT = "WQY"

INK = HexColor("#111111")
DARK = HexColor("#222222")
GRAY = HexColor("#555555")
LIGHTGRAY = HexColor("#888888")
PALE = HexColor("#F4F6F8")
PALE2 = HexColor("#EEF3F8")
RED = HexColor("#B3261E")
BLUE = HexColor("#1558A6")
GREEN = HexColor("#1B6E3A")
ORANGE = HexColor("#B45F06")
PURPLE = HexColor("#6A3D9A")
WHITE = white

W, H = landscape(A3)
PW, PH = W / mm, H / mm


def txt(c, x, y, s, size=7, color=INK, align="l", font=FONT, bold=False):
    c.saveState()
    c.setFont(font, size)
    c.setFillColor(color)
    if bold:
        c.setLineWidth(0.18)
        c.setStrokeColor(color)
        t = c.beginText()
        if align == "c":
            w = pdfmetrics.stringWidth(s, font, size)
            t.setTextOrigin((x * mm) - w / 2, y * mm)
        elif align == "r":
            w = pdfmetrics.stringWidth(s, font, size)
            t.setTextOrigin((x * mm) - w, y * mm)
        else:
            t.setTextOrigin(x * mm, y * mm)
        t.setTextRenderMode(2)
        t.setFont(font, size)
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


def line(c, pts, color=INK, width=0.35, dash=None, cap=1):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(width * mm)
    c.setLineCap(cap)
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
        c.roundRect(x * mm, y * mm, w * mm, h * mm, r * mm, stroke=1 if stroke else 0,
                    fill=1 if fill is not None else 0)
    else:
        c.rect(x * mm, y * mm, w * mm, h * mm, stroke=1 if stroke else 0,
               fill=1 if fill is not None else 0)
    c.restoreState()


def dot(c, x, y, r=0.55, color=INK):
    c.saveState()
    c.setFillColor(color)
    c.circle(x * mm, y * mm, r * mm, stroke=0, fill=1)
    c.restoreState()


def net(c, x, y, name, side="r", color=BLUE, size=6.3):
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(WHITE)
    c.setLineWidth(0.28 * mm)
    c.circle(x * mm, y * mm, 0.75 * mm, stroke=1, fill=1)
    c.restoreState()
    if side == "r":
        txt(c, x + 1.8, y - 0.75, name, size, color, "l")
    elif side == "l":
        txt(c, x - 1.8, y - 0.75, name, size, color, "r")
    elif side == "u":
        txt(c, x, y + 1.6, name, size, color, "c")
    elif side == "d":
        txt(c, x, y - 2.8, name, size, color, "c")


def resistor_h(c, x, y, w=10, h=3.0, label="", value="", color=INK, lw=0.35):
    rect(c, x - w / 2, y - h / 2, w, h, stroke=color, fill=WHITE, lw=lw)
    line(c, [(x - w / 2 - 2, y), (x - w / 2, y)], color, lw)
    line(c, [(x + w / 2, y), (x + w / 2 + 2, y)], color, lw)
    if label:
        txt(c, x, y + h / 2 + 1.0, label, 5.8, GRAY, "c")
    if value:
        txt(c, x, y - h / 2 - 2.5, value, 5.8, INK, "c")


def resistor_v(c, x, y, h=7.0, w=2.8, label="", value="", color=INK, lw=0.35):
    rect(c, x - w / 2, y - h / 2, w, h, stroke=color, fill=WHITE, lw=lw)
    line(c, [(x, y + h / 2), (x, y + h / 2 + 2)], color, lw)
    line(c, [(x, y - h / 2), (x, y - h / 2 - 2)], color, lw)
    if value:
        txt(c, x + w / 2 + 1.0, y - 0.8, value, 5.6, INK, "l")
    if label:
        txt(c, x, y + h / 2 + 2.7, label, 5.6, GRAY, "c")


def cap_v(c, x, y, label="", value="", polar=False, color=INK):
    gap = 1.2
    line(c, [(x, y + 2.2), (x, y + gap / 2)], color, 0.35)
    line(c, [(x, y - 2.2), (x, y - gap / 2)], color, 0.35)
    line(c, [(x - 2.0, y + gap / 2), (x + 2.0, y + gap / 2)], color, 0.5)
    line(c, [(x - 2.0, y - gap / 2), (x + 2.0, y - gap / 2)], color, 0.5)
    if polar:
        txt(c, x - 2.8, y + 1.3, "+", 6.5, RED, "c")
    if label:
        txt(c, x + 3.0, y + 1.2, label, 5.8, GRAY, "l")
    if value:
        txt(c, x + 3.0, y - 2.3, value, 5.8, INK, "l")


def diode_h(c, x, y, label="", value="", color=INK):
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(WHITE)
    c.setLineWidth(0.35 * mm)
    p = c.beginPath()
    p.moveTo((x - 2.2) * mm, (y + 2.0) * mm)
    p.lineTo((x - 2.2) * mm, (y - 2.0) * mm)
    p.lineTo((x + 1.6) * mm, y * mm)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.restoreState()
    line(c, [(x + 1.6, y - 2.1), (x + 1.6, y + 2.1)], color, 0.55)
    line(c, [(x - 4.2, y), (x - 2.2, y)], color, 0.35)
    line(c, [(x + 1.6, y), (x + 4.2, y)], color, 0.35)
    if label:
        txt(c, x, y + 2.7, label, 5.8, GRAY, "c")
    if value:
        txt(c, x, y - 4.6, value, 5.6, INK, "c")


def led_v(c, x, y, label="", color=RED):
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(WHITE)
    c.setLineWidth(0.4 * mm)
    p = c.beginPath()
    p.moveTo((x - 2.0) * mm, (y + 1.8) * mm)
    p.lineTo((x + 2.0) * mm, (y + 1.8) * mm)
    p.lineTo(x * mm, (y - 1.6) * mm)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.restoreState()
    line(c, [(x - 2.0, y - 1.6), (x + 2.0, y - 1.6)], color, 0.55)
    line(c, [(x, y + 1.8), (x, y + 3.2)], color, 0.35)
    line(c, [(x, y - 1.6), (x, y - 3.2)], color, 0.35)
    line(c, [(x + 1.4, y + 1.0), (x + 3.0, y + 2.4)], color, 0.3)
    line(c, [(x + 2.2, y + 0.2), (x + 3.8, y + 1.6)], color, 0.3)
    if label:
        txt(c, x + 3.0, y - 0.8, label, 5.6, color, "l")


def button_h(c, x, y, label="", sub="", color=INK):
    line(c, [(x - 5.0, y), (x - 2.0, y)], color, 0.35)
    line(c, [(x + 2.0, y), (x + 5.0, y)], color, 0.35)
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(0.4 * mm)
    c.circle((x - 2.0) * mm, y * mm, 0.55 * mm, stroke=1, fill=1)
    c.circle((x + 2.0) * mm, y * mm, 0.55 * mm, stroke=1, fill=1)
    c.restoreState()
    line(c, [(x - 2.8, y + 2.0), (x + 2.8, y + 2.0)], color, 0.55)
    line(c, [(x, y + 2.0), (x, y + 3.2)], color, 0.4)
    if label:
        txt(c, x, y + 4.4, label, 6.2, INK, "c")
    if sub:
        txt(c, x, y - 4.2, sub, 5.6, GRAY, "c")


def gnd_symbol(c, x, y, color=INK, label=True):
    line(c, [(x, y), (x, y - 2.2)], color, 0.35)
    line(c, [(x - 2.2, y - 2.2), (x + 2.2, y - 2.2)], color, 0.5)
    line(c, [(x - 1.4, y - 3.0), (x + 1.4, y - 3.0)], color, 0.45)
    line(c, [(x - 0.7, y - 3.8), (x + 0.7, y - 3.8)], color, 0.4)
    if label:
        txt(c, x, y - 5.2, "GND", 5.4, GRAY, "c")


def vcc_symbol(c, x, y, color=RED, label=True):
    line(c, [(x, y), (x, y + 2.2)], color, 0.35)
    line(c, [(x - 2.0, y + 2.2), (x + 2.0, y + 2.2)], color, 0.5)
    if label:
        txt(c, x, y + 3.0, "+5V", 5.4, color, "c")


def and_gate(c, x, y, w=15, h=12, color=INK, fill=WHITE):
    c.saveState()
    c.setStrokeColor(color)
    c.setFillColor(fill)
    c.setLineWidth(0.4 * mm)
    p = c.beginPath()
    p.moveTo(x * mm, y * mm)
    p.lineTo((x + w * 0.58) * mm, y * mm)
    p.curveTo((x + w * 1.02) * mm, y * mm, (x + w * 1.02) * mm, (y + h) * mm,
              (x + w * 0.58) * mm, (y + h) * mm)
    p.lineTo(x * mm, (y + h) * mm)
    p.close()
    c.drawPath(p, stroke=1, fill=1)
    c.restoreState()


def page_border(c, title, subtitle, sheet, total=5):
    rect(c, 6, 6, PW - 12, PH - 12, stroke=INK, fill=None, lw=0.5)
    rect(c, 8, 8, PW - 16, PH - 16, stroke=LIGHTGRAY, fill=None, lw=0.25)
    txt(c, 12, PH - 11, title, 15.5, INK, "l", bold=True)
    txt(c, 12, PH - 16.5, subtitle, 7.0, GRAY, "l")
    txt(c, PW - 12, PH - 11, f"图 {sheet} / {total}", 10, INK, "r")
    txt(c, PW - 12, PH - 16.5, "数字电子技术课程设计 · 2026.12", 6.8, GRAY, "r")
    line(c, [(12, PH - 18.5), (PW - 12, PH - 18.5)], LIGHTGRAY, 0.25)


def section_title(c, x, y, s, size=11.5):
    txt(c, x, y, s, size, INK, "l", bold=True)
    w = pdfmetrics.stringWidth(s, FONT, size) / mm
    line(c, [(x, y - 1.8), (x + min(w, 120), y - 1.8)], BLUE, 0.45)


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
    txt(c, x + w / 2, yt + 0.5, "a", 4.6, GRAY, "c")
    txt(c, xr + 1.0, yt - 4.2, "b", 4.6, GRAY, "l")
    txt(c, xr + 1.0, yb + 3.0, "c", 4.6, GRAY, "l")
    txt(c, xl - 1.0, yb + 3.0, "e", 4.6, GRAY, "r")
    txt(c, xl - 1.0, yt - 4.2, "f", 4.6, GRAY, "r")
    txt(c, x + w / 2 + 2.0, ym + 0.6, "g", 4.6, GRAY, "l")


# ---------------------------------------------------------------------
# module data
# ---------------------------------------------------------------------
MODULES = {
    "sec": {
        "sheet": 2,
        "title": "数字电子钟  秒模块电路图（60 进制：00~59 秒）",
        "subtitle": "IC1 CD4518 + IC8/IC9 CD4543 + DS5/DS6 CL5011AH  |  输入 SEC_CLK  |  输出 S2_B/S2_C  |  本地清零 RST_S  |  校时 K1",
        "short": "秒模块",
        "range": "00~59",
        "ic": "IC1", "ic_name": "秒计数器",
        "A": {"title": "A 秒个位 S1", "cp0": "SEC_CP", "cp1": "+5V", "mr": "RST_S",
              "q": ["S1_A", "S1_B", "S1_C", "S1_D"]},
        "B": {"title": "B 秒十位 S2", "cp0": "GND", "cp1": "S1_D", "mr": "RST_S",
              "q": ["S2_A", "S2_B", "S2_C", "NC"]},
        "channels": [
            {"digit": "S2", "ds": "DS5", "ic": "IC8", "nets": ["S2_A", "S2_B", "S2_C", "S2_D"], "label": "秒十位"},
            {"digit": "S1", "ds": "DS6", "ic": "IC9", "nets": ["S1_A", "S1_B", "S1_C", "S1_D"], "label": "秒个位"},
        ],
        "gate": {"ref": "IC10A", "pins": "1,2→3", "ins": ["S2_B", "S2_C"], "out": "RST_S",
                 "cond": "S2=6（0110）→ 清 S1/S2", "conn": "J1"},
        "setting": {"kind": "sec", "button": "K1 秒+", "note": "按住 K4 暂停后按，每次 +1 秒"},
        "iface": [
            ("1", "+5V", "电源", "接主控 +5V"),
            ("2", "GND", "地", "接主控 GND"),
            ("3", "SEC_CLK", "输入", "来自主控：555/暂停门控 1Hz"),
            ("4", "RST_S", "输入", "来自主控 IC10A：本地清零"),
            ("5", "S2_B", "输出", "到主控 IC10A：S2 的 Q1（权 2）"),
            ("6", "S2_C", "输出", "到主控 IC10A：S2 的 Q2（权 4）"),
        ],
        "notes": [
            "秒个位 S1 用 CP0 上升沿计数（CP1=+5V）；",
            "秒十位 S2 用 CP1 下降沿计数（CP0=GND）。",
            "S1 的 Q3 下降沿（9→0）送入 S2 的 CP1。",
            "S2=6 时 S2_B·S2_C=1，主控 IC10A 输出 RST_S",
            "清 S1/S2；RST_S 下降沿再去分模块作进位。",
            "校时：SEC_CLK 经 R_S1=100K 到 SEC_CP；",
            "K1 把 SEC_CP 拉高，松开产生下降沿（暂停时按）。",
        ],
    },
    "min": {
        "sheet": 3,
        "title": "数字电子钟  分模块电路图（60 进制：00~59 分）",
        "subtitle": "IC2 CD4518 + IC6/IC7 CD4543 + DS3/DS4 CL5011AH  |  输入 RST_S/RST_M  |  输出 M2_B/M2_C  |  校时 K2",
        "short": "分模块",
        "range": "00~59",
        "ic": "IC2", "ic_name": "分计数器",
        "A": {"title": "A 分个位 M1", "cp0": "GND", "cp1": "M1_CP", "mr": "RST_M",
              "q": ["M1_A", "M1_B", "M1_C", "M1_D"]},
        "B": {"title": "B 分十位 M2", "cp0": "GND", "cp1": "M1_D", "mr": "RST_M",
              "q": ["M2_A", "M2_B", "M2_C", "NC"]},
        "channels": [
            {"digit": "M2", "ds": "DS3", "ic": "IC6", "nets": ["M2_A", "M2_B", "M2_C", "M2_D"], "label": "分十位"},
            {"digit": "M1", "ds": "DS4", "ic": "IC7", "nets": ["M1_A", "M1_B", "M1_C", "M1_D"], "label": "分个位"},
        ],
        "gate": {"ref": "IC10B", "pins": "4,5→6", "ins": ["M2_B", "M2_C"], "out": "RST_M",
                 "cond": "M2=6（0110）→ 清 M1/M2", "conn": "J2"},
        "setting": {"kind": "min", "button": "K2 分+", "note": "RST_S 经 D3 送入 M1_CP，每次 +1 分"},
        "iface": [
            ("1", "+5V", "电源", "接主控 +5V"),
            ("2", "GND", "地", "接主控 GND"),
            ("3", "RST_S", "输入", "来自主控：经 D3 作分进位"),
            ("4", "RST_M", "输入", "来自主控 IC10B：本地清零"),
            ("5", "M2_B", "输出", "到主控 IC10B：M2 的 Q1（权 2）"),
            ("6", "M2_C", "输出", "到主控 IC10B：M2 的 Q2（权 4）"),
        ],
        "notes": [
            "分个位 M1、分十位 M2 均用 CP1 下降沿计数。",
            "RST_S 下降沿经 D3 使 M1_CP 产生下降沿，分 +1；",
            "M1 的 Q3 下降沿（9→0）送入 M2 的 CP1。",
            "M2=6 时 M2_B·M2_C=1，主控 IC10B 输出 RST_M",
            "清 M1/M2；RST_M 下降沿再去时模块作进位。",
            "校时：D3 阴极、R_M1=100K 下拉、K2 到 +5V；",
            "按 K2 使 M1_CP 升高，松开下降沿计数。",
        ],
    },
    "hour": {
        "sheet": 4,
        "title": "数字电子钟  时模块电路图（24 进制：00~23 时）",
        "subtitle": "IC3 CD4518 + IC4/IC5 CD4543 + DS1/DS2 CL5011AH  |  输入 RST_M/RST_H  |  输出 H2_B/H1_C  |  校时 K3",
        "short": "时模块",
        "range": "00~23",
        "ic": "IC3", "ic_name": "时计数器",
        "A": {"title": "A 时个位 H1", "cp0": "GND", "cp1": "H1_CP", "mr": "RST_H",
              "q": ["H1_A", "H1_B", "H1_C", "H1_D"]},
        "B": {"title": "B 时十位 H2", "cp0": "GND", "cp1": "H1_D", "mr": "RST_H",
              "q": ["H2_A", "H2_B", "H2_C", "NC"]},
        "channels": [
            {"digit": "H2", "ds": "DS1", "ic": "IC4", "nets": ["H2_A", "H2_B", "H2_C", "H2_D"], "label": "时十位"},
            {"digit": "H1", "ds": "DS2", "ic": "IC5", "nets": ["H1_A", "H1_B", "H1_C", "H1_D"], "label": "时个位"},
        ],
        "gate": {"ref": "IC10C", "pins": "8,9→10", "ins": ["H2_B", "H1_C"], "out": "RST_H",
                 "cond": "H2=2 且 H1=4 → 清 H1/H2", "conn": "J3"},
        "setting": {"kind": "hour", "button": "K3 时+", "note": "RST_M 经 D4 送入 H1_CP，每次 +1 时"},
        "iface": [
            ("1", "+5V", "电源", "接主控 +5V"),
            ("2", "GND", "地", "接主控 GND"),
            ("3", "RST_M", "输入", "来自主控：经 D4 作时进位"),
            ("4", "RST_H", "输入", "来自主控 IC10C：本地清零"),
            ("5", "H2_B", "输出", "到主控 IC10C：H2 的 Q1（权 2）"),
            ("6", "H1_C", "输出", "到主控 IC10C：H1 的 Q2（权 4）"),
        ],
        "notes": [
            "时个位 H1、时十位 H2 均用 CP1 下降沿计数。",
            "RST_M 下降沿经 D4 使 H1_CP 产生下降沿，时 +1；",
            "H1 的 Q3 下降沿（9→0）送入 H2 的 CP1。",
            "H2=2（Q1=1）且 H1=4（Q2=1）时，主控 IC10C",
            "输出 RST_H 清 H1/H2，实现 23→00。",
            "校时：D4 阴极、R_H1=220K 下拉、K3 到 +5V；",
            "按 K3 使 H1_CP 升高，松开下降沿计数。",
        ],
    },
}


def draw_channel_row(c, y, ch):
    """Draw one display channel row at bottom y (height 58)."""
    # row box
    rect(c, 12, y + 2, 284, 52, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 16, y + 56.5, f'{ch["label"]}  {ch["digit"]}  |  {ch["ic"]} CD4543  |  {ch["ds"]} CL5011AH',
        8.0, INK, "l", bold=True)
    # decoder block
    bx, by, bw, bh = 28, y + 6, 92, 44
    rect(c, bx, by, bw, bh, stroke=INK, fill=PALE2, lw=0.45, r=0.8)
    txt(c, bx + bw / 2, by + bh - 5.5, f'{ch["ic"]}  CD4543', 8.2, INK, "c", bold=True)
    txt(c, bx + bw / 2, by + bh - 10.0, f'{ch["digit"]} 译码', 6.2, GRAY, "c")
    # BCD inputs left
    in_rows = [("A", 5, ch["nets"][0]), ("B", 3, ch["nets"][1]),
               ("C", 2, ch["nets"][2]), ("D", 4, ch["nets"][3])]
    in_ys = [by + 34, by + 25, by + 16, by + 7]
    for (letter, pin, nn), yy in zip(in_rows, in_ys):
        line(c, [(bx, yy), (bx - 7, yy)], INK, 0.35)
        txt(c, bx + 2.5, yy - 0.8, f"{letter} {pin}", 6.2, INK, "l")
        net(c, bx - 7, yy, nn, "l", BLUE, 6.6)
    # outputs right: 7 pins
    seg_names = ["a", "b", "c", "d", "e", "f", "g"]
    seg_pins = [9, 10, 11, 12, 13, 15, 14]
    out_ys = [by + 38 - k * 6.0 for k in range(7)]
    for k, (sn, qp) in enumerate(zip(seg_names, seg_pins)):
        yy = out_ys[k]
        line(c, [(bx + bw, yy), (bx + bw + 4, yy)], INK, 0.35)
        txt(c, bx + bw - 2.0, yy - 0.8, f"{sn} {qp}", 5.8, INK, "r")
    # resistor bank
    rx, ry, rw, rh = 128, y + 6, 32, 44
    rect(c, rx, ry, rw, rh, stroke=INK, fill=WHITE, lw=0.35, r=0.8)
    txt(c, rx + rw / 2, ry + rh - 5.5, "7×220Ω", 7.2, INK, "c", bold=True)
    for k in range(7):
        yy = out_ys[k]
        # line decoder to resistor
        line(c, [(bx + bw + 4, yy), (rx, yy)], INK, 0.3)
        # resistor body
        rect(c, rx + 8, yy - 1.2, 16, 2.4, stroke=INK, fill=WHITE, lw=0.3)
        line(c, [(rx + rw, yy), (160, yy)], INK, 0.3)
    # display
    dx, dy, dw, dh = 164, y + 6, 50, 44
    rect(c, dx, dy, dw, dh, stroke=INK, fill=WHITE, lw=0.45, r=1.0)
    draw_seven_seg(c, dx + 15, dy + 5, w=20, h=31)
    txt(c, dx + dw / 2, dy + dh + 2.0, f'{ch["ds"]}  {ch["digit"]}', 7.2, INK, "c", bold=True)
    # display segment inputs left
    for k, sn in enumerate(seg_names):
        yy = out_ys[k]
        line(c, [(160, yy), (dx, yy)], INK, 0.3)
        txt(c, dx - 1.5, yy - 0.7, sn, 5.8, BLUE, "r")
    # common
    line(c, [(dx + 8, dy), (dx + 8, dy - 2.5)], GRAY, 0.3)
    txt(c, dx + 8, dy - 5.2, "3,8→GND", 5.6, GRAY, "l")
    # right note
    txt(c, 220, y + 46, "BCD 输入：", 6.4, BLUE, "l", bold=True)
    txt(c, 220, y + 40, "Q0→A(5)，Q1→B(3)", 5.8, GRAY, "l")
    txt(c, 220, y + 35, "Q2→C(2)，Q3→D(4)", 5.8, GRAY, "l")
    txt(c, 220, y + 28, "输出：", 6.4, BLUE, "l", bold=True)
    txt(c, 220, y + 22, "Qa→a(7)，Qb→b(6)", 5.8, GRAY, "l")
    txt(c, 220, y + 17, "Qc→c(4)，Qd→d(2)", 5.8, GRAY, "l")
    txt(c, 220, y + 12, "Qe→e(1)，Qf→f(9)", 5.8, GRAY, "l")
    txt(c, 220, y + 7, "Qg→g(10)；5脚DP空", 5.8, GRAY, "l")


def draw_counter_block(c, mod, y=64, h=64):
    rect(c, 12, y, 284, h, stroke=INK, fill=WHITE, lw=0.4, r=1.0)
    txt(c, 16, y + h - 6.0, f'{mod["ic"]}  CD4518  {mod["ic_name"]}（A/B 两个同步 BCD 加计数器）',
        8.0, INK, "l", bold=True)
    txt(c, 292, y + h - 6.0, "VDD 16→+5V   VSS 8→GND", 5.6, GRAY, "r")
    for key, xx in [("A", 18), ("B", 154)]:
        sub = mod[key]
        yy, hh, ww = y + 6, h - 16, 132
        rect(c, xx, yy, ww, hh, stroke=GRAY, fill=PALE, lw=0.35, r=0.8)
        txt(c, xx + 4, yy + hh - 5.0, sub["title"], 7.0, BLUE, "l", bold=True)
        line(c, [(xx + 64, yy + 2), (xx + 64, yy + hh - 2)], LIGHTGRAY, 0.25)
        in_rows = [(1 if key == "A" else 9, "CP0", sub["cp0"]),
                   (2 if key == "A" else 10, "CP1", sub["cp1"]),
                   (7 if key == "A" else 15, "MR", sub["mr"])]
        in_ys = [yy + hh - 13, yy + hh - 23, yy + hh - 33]
        for (pin, nm, nn), ry in zip(in_rows, in_ys):
            txt(c, xx + 4, ry - 0.8, f"{pin}  {nm}", 6.2, INK, "l")
            line(c, [(xx + 22, ry), (xx + 27, ry)], INK, 0.3)
            net(c, xx + 27, ry, nn, "r", BLUE, 6.4)
        qpins = [3, 4, 5, 6] if key == "A" else [11, 12, 13, 14]
        out_ys = [yy + hh - 11, yy + hh - 19, yy + hh - 27, yy + hh - 35]
        for j, ((pin, nn), ry) in enumerate(zip(zip(qpins, sub["q"]), out_ys)):
            txt(c, xx + 70, ry - 0.8, f"Q{j}  {pin}", 6.2, INK, "l")
            line(c, [(xx + 88, ry), (xx + 93, ry)], INK, 0.3)
            if nn == "NC":
                txt(c, xx + 95, ry - 0.8, "NC", 6.2, LIGHTGRAY, "l")
            else:
                net(c, xx + 93, ry, nn, "r", BLUE, 6.4)
    txt(c, 16, y + 1.0, "A 的 Q3 → B 的 CP1；B 的 Q3 不用（NC）；A/B 的 MR 接本地复位。",
        5.8, GRAY, "l")


def draw_gate_box(c, mod, x=14, y=14, w=132, h=42):
    g = mod["gate"]
    rect(c, x, y, w, h, stroke=ORANGE, fill=None, lw=0.35, r=0.8, dash=[2, 2])
    txt(c, x + 4, y + h - 5.0, f'{g["ref"]}（在主控板，经 {g["conn"]}）', 6.6, ORANGE, "l", bold=True)
    gx, gy = x + 46, y + 12
    and_gate(c, gx, gy, 18, 14)
    for k, (yy, nn) in enumerate(zip([gy + 3.5, gy + 10.5], g["ins"])):
        line(c, [(gx, yy), (gx - 12, yy)], INK, 0.35)
        net(c, gx - 12, yy, nn, "l", BLUE, 6.2)
        txt(c, gx + 1.5, yy - 0.8, str(k + 1), 5.2, GRAY, "l")
    line(c, [(gx + 18, gy + 7), (gx + 28, gy + 7)], INK, 0.35)
    net(c, gx + 28, gy + 7, g["out"], "r", BLUE, 6.6)
    txt(c, x + 4, y + 4.0, g["cond"], 5.8, GRAY, "l")
    txt(c, x + w - 4, y + 4.0, f'{g["pins"]}', 5.6, LIGHTGRAY, "r")


def draw_setting_box(c, mod, x=150, y=14, w=146, h=42):
    s = mod["setting"]
    rect(c, x, y, w, h, stroke=INK, fill=WHITE, lw=0.35, r=0.8)
    txt(c, x + 4, y + h - 5.0, "校时 / 进位网络", 6.8, INK, "l", bold=True)
    if s["kind"] == "sec":
        net(c, x + 8, y + 22, "SEC_CLK", "l", BLUE, 6.2)
        line(c, [(x + 8, y + 22), (x + 14, y + 22)], INK, 0.35)
        resistor_h(c, x + 28, y + 22, 16, 3.2, "", "R_S1 100K")
        line(c, [(x + 36, y + 22), (x + 68, y + 22)], INK, 0.35)
        dot(c, x + 68, y + 22)
        net(c, x + 68, y + 22, "SEC_CP", "u", BLUE, 6.4)
        line(c, [(x + 68, y + 22), (x + 92, y + 22)], INK, 0.35)
        button_h(c, x + 100, y + 22, "K1 秒+", "")
        line(c, [(x + 105, y + 22), (x + 120, y + 22)], RED, 0.35)
        txt(c, x + 123, y + 21.2, "+5V", 6.0, RED, "l")
        txt(c, x + 8, y + 7.0, s["note"], 5.6, GRAY, "l")
    else:
        carry = "RST_S" if s["kind"] == "min" else "RST_M"
        node = "M1_CP" if s["kind"] == "min" else "H1_CP"
        dref = "D3" if s["kind"] == "min" else "D4"
        rref = "R_M1 100K" if s["kind"] == "min" else "R_H1 220K"
        kref = "K2 分+" if s["kind"] == "min" else "K3 时+"
        net(c, x + 8, y + 24, carry, "l", BLUE, 6.2)
        line(c, [(x + 8, y + 24), (x + 13, y + 24)], INK, 0.35)
        diode_h(c, x + 22, y + 24, "", dref)
        line(c, [(x + 26.2, y + 24), (x + 58, y + 24)], INK, 0.35)
        dot(c, x + 58, y + 24)
        net(c, x + 58, y + 24, node, "u", BLUE, 6.4)
        # pull-down
        line(c, [(x + 58, y + 24), (x + 58, y + 18)], INK, 0.35)
        resistor_v(c, x + 58, y + 13, 8.0, 3.2, "", rref)
        line(c, [(x + 58, y + 9), (x + 58, y + 7)], INK, 0.35)
        gnd_symbol(c, x + 58, y + 7, label=False)
        line(c, [(x + 58, y + 24), (x + 82, y + 24)], INK, 0.35)
        button_h(c, x + 90, y + 24, kref, "")
        line(c, [(x + 95, y + 24), (x + 112, y + 24)], RED, 0.35)
        txt(c, x + 115, y + 23.2, "+5V", 6.0, RED, "l")
        txt(c, x + 8, y + 4.0, s["note"], 5.4, GRAY, "l")


def draw_module_page(c, mod):
    page_border(c, mod["title"], mod["subtitle"], mod["sheet"], 5)
    # rows
    draw_channel_row(c, 200, mod["channels"][0])
    draw_channel_row(c, 132, mod["channels"][1])
    draw_counter_block(c, mod, y=64, h=64)
    draw_gate_box(c, mod)
    draw_setting_box(c, mod)
    # right panel
    rect(c, 306, 12, 104, 260, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 310, 264, "模块接口与说明", 10, INK, "l", bold=True)
    txt(c, 310, 256, f'{mod["short"]}  {mod["range"]}  |  连接器 {mod["gate"]["conn"]}', 6.6, BLUE, "l", bold=True)
    # interface table
    yy = 246
    for pin, sig, direction, desc in mod["iface"]:
        rect(c, 310, yy - 11, 96, 11, stroke=HexColor("#D0D0D0"), fill=WHITE, lw=0.2)
        txt(c, 312, yy - 4.0, f"{pin}", 5.8, GRAY, "l")
        txt(c, 320, yy - 4.0, sig, 6.0, INK, "l", bold=True)
        txt(c, 352, yy - 4.0, direction, 5.6, BLUE, "l")
        txt(c, 368, yy - 4.0, desc, 4.8, GRAY, "l")
        yy -= 11
    # notes
    txt(c, 310, 176, "说明", 7.2, INK, "l", bold=True)
    for i, t in enumerate(mod["notes"]):
        txt(c, 310, 169 - i * 7.0, t, 5.6, GRAY, "l")
    # module composition
    txt(c, 310, 108, "模块组成", 7.2, INK, "l", bold=True)
    comp = [
        f'{mod["ic"]} CD4518（A/B 两个计数器）',
        f'{mod["channels"][0]["ic"]}/{mod["channels"][1]["ic"]} CD4543 译码',
        f'{mod["channels"][0]["ds"]}/{mod["channels"][1]["ds"]} CL5011AH 数码管',
        "42 只 220Ω 段电阻中的 14 只",
        f'{mod["setting"]["button"]} 及校时网络',
    ]
    for i, t in enumerate(comp):
        txt(c, 310, 101 - i * 6.5, "· " + t, 5.6, GRAY, "l")
    # power note
    txt(c, 310, 60, "电源：+5V 与 GND 由连接器引入；", 5.6, GRAY, "l")
    txt(c, 310, 54, "每个 IC 的 VDD/VSS 就近接 +5V/GND。", 5.6, GRAY, "l")
    txt(c, 310, 46, "CD4081 的四个门同片，实物集中在", 5.6, GRAY, "l")
    txt(c, 310, 40, "主控板；本模块图用虚线画出对应门，", 5.6, GRAY, "l")
    txt(c, 310, 34, "接口信号经连接器往返。", 5.6, GRAY, "l")
    # footer
    txt(c, 12, 3.2, f'模块图 {mod["sheet"]}/5：{mod["short"]}', 5.8, GRAY, "l")
    txt(c, PW - 12, 3.2, "数字电子钟 · 图4", 5.8, GRAY, "r")


def main():
    out = "/workspace/out/数字电子钟_总图与模块图.pdf"
    c = cv.Canvas(out, pagesize=landscape(A3))
    c.setTitle("数字电子钟 总电路图、模块电路图与连接图")
    c.setAuthor("数字电子技术课程设计")
    # page 1 A2
    c.setPageSize(landscape(A2))
    draw_total_schematic(c)
    c.showPage()
    # pages 2-4 A3 modules
    c.setPageSize(landscape(A3))
    draw_module_page(c, MODULES["sec"])
    c.showPage()
    draw_module_page(c, MODULES["min"])
    c.showPage()
    draw_module_page(c, MODULES["hour"])
    c.showPage()
    # page 5 A3 connection
    draw_connection_page(c)
    c.showPage()
    c.save()
    print("wrote", out)




# =====================================================================
# TOTAL SCHEMATIC (A2) and CONNECTION DIAGRAM (A3)
# =====================================================================
def frame_a2(c, title, subtitle, sheet=1, total=5):
    W2, H2 = landscape(A2)
    PW2, PH2 = W2 / mm, H2 / mm
    rect(c, 8, 8, PW2 - 16, PH2 - 16, stroke=INK, fill=None, lw=0.5)
    rect(c, 10, 10, PW2 - 20, PH2 - 20, stroke=LIGHTGRAY, fill=None, lw=0.25)
    txt(c, 16, PH2 - 16, title, 21, INK, "l", bold=True)
    txt(c, 16, PH2 - 23, subtitle, 7.6, GRAY, "l")
    txt(c, PW2 - 16, PH2 - 16, f"图 {sheet} / {total}", 11, INK, "r")
    txt(c, PW2 - 16, PH2 - 23, "数字电子技术课程设计 · 2026.12", 7.2, GRAY, "r")
    line(c, [(16, PH2 - 26), (PW2 - 16, PH2 - 26)], LIGHTGRAY, 0.25)


def draw_555_compact(c, x, y, w, h):
    rect(c, x, y, w, h, stroke=INK, fill=WHITE, lw=0.3, r=0.8)
    txt(c, x + 4, y + h - 5.5, "IC11  NE555 秒脉冲（T≈0.693(R_A+2RP)C）", 6.4, INK, "l", bold=True)
    # rails
    yv = y + h - 13
    yg = y + 8
    line(c, [(x + 8, yv), (x + w - 8, yv)], RED, 0.45)
    txt(c, x + 10, yv + 1.0, "+5V", 5.2, RED, "l")
    line(c, [(x + 8, yg), (x + w - 8, yg)], INK, 0.45)
    txt(c, x + 10, yg - 3.0, "GND", 5.2, GRAY, "l")
    ix, iy, iw, ih = x + 62, y + 20, 30, 38
    rect(c, ix, iy, iw, ih, stroke=INK, fill=PALE2, lw=0.4, r=0.6)
    txt(c, ix + iw / 2, iy + ih - 5.0, "NE555", 6.8, INK, "c", bold=True)
    for ypin, pin, nm in [(y + 28, 1, "GND"), (y + 37, 2, "TRIG"), (y + 46, 3, "OUT"), (y + 55, 4, "RESET")]:
        line(c, [(ix, ypin), (ix - 7, ypin)], INK, 0.3)
        txt(c, ix + 1.5, ypin - 0.7, f"{pin} {nm}", 5.0, INK, "l")
    for ypin, pin, nm in [(y + 28, 5, "CTRL"), (y + 37, 6, "THRES"), (y + 46, 7, "DISCH"), (y + 55, 8, "VCC")]:
        line(c, [(ix + iw, ypin), (ix + iw + 7, ypin)], INK, 0.3)
        txt(c, ix + iw - 1.5, ypin - 0.7, f"{nm} {pin}", 5.0, INK, "r")
    # pin1 GND
    line(c, [(ix - 7, y + 28), (x + 50, y + 28), (x + 50, yg)], INK, 0.3)
    # pin4 reset
    line(c, [(ix - 7, y + 55), (x + 50, y + 55), (x + 50, yv)], INK, 0.3)
    # pin3 out
    line(c, [(ix - 7, y + 46), (x + 34, y + 46)], INK, 0.3)
    net(c, x + 34, y + 46, "OSC_OUT", "l", BLUE, 5.6)
    # pin8 VCC
    line(c, [(ix + iw + 7, y + 55), (x + w - 10, y + 55), (x + w - 10, yv)], INK, 0.3)
    # R_A / RP1
    rx = x + 112
    line(c, [(rx, yv), (rx, y + 55)], INK, 0.3)
    rect(c, rx - 1.8, y + 56, 3.6, 8, stroke=INK, fill=WHITE, lw=0.3)
    txt(c, rx + 3.0, y + 59.0, "R_A 220Ω", 5.2, INK, "l")
    line(c, [(rx, y + 56), (rx, y + 45)], INK, 0.3)
    dot(c, rx, y + 45)
    line(c, [(ix + iw + 7, y + 46), (rx, y + 46), (rx, y + 45)], INK, 0.3)
    rect(c, rx - 2.0, y + 34, 4.0, 9, stroke=INK, fill=WHITE, lw=0.3)
    line(c, [(rx, y + 45), (rx, y + 43)], INK, 0.3)
    line(c, [(rx, y + 34), (rx, y + 31)], INK, 0.3)
    txt(c, rx + 3.0, y + 37.0, "RP1 100K", 5.2, INK, "l")
    txt(c, rx + 3.0, y + 33.0, "调至≈72K", 4.8, GRAY, "l")
    dot(c, rx, y + 31)
    # pin6 to node 31
    line(c, [(ix + iw + 7, y + 37), (x + 102, y + 37), (x + 102, y + 31), (rx, y + 31)], INK, 0.3)
    # pin2 TH
    line(c, [(ix - 7, y + 37), (x + 52, y + 37)], INK, 0.3)
    net(c, x + 52, y + 37, "TH", "l", BLUE, 5.2)
    net(c, rx, y + 31, "TH", "d", BLUE, 5.2)
    # C1
    c1x = x + 132
    line(c, [(rx, y + 31), (c1x, y + 31), (c1x, y + 25)], INK, 0.3)
    cap_v(c, c1x, y + 21, "C1", "10µF", polar=True)
    line(c, [(c1x, y + 17.8), (c1x, yg)], INK, 0.3)
    # C2
    c2x = x + 152
    line(c, [(ix + iw + 7, y + 28), (c2x, y + 28), (c2x, y + 22)], INK, 0.3)
    cap_v(c, c2x, y + 18, "C2", "10nF")
    line(c, [(c2x, y + 14.8), (c2x, yg)], INK, 0.3)


def draw_gates_compact(c, x, y, w, h):
    rect(c, x, y, w, h, stroke=INK, fill=WHITE, lw=0.3, r=0.8)
    txt(c, x + 4, y + h - 5.5, "IC10  CD4081 四与门（14→+5V，7→GND）", 6.4, INK, "l", bold=True)
    gates = [
        (x + 18, y + 42, ["S2_B", "S2_C"], "RST_S", "60秒复位", "1,2→3"),
        (x + 112, y + 42, ["M2_B", "M2_C"], "RST_M", "60分复位", "4,5→6"),
        (x + 18, y + 18, ["H2_B", "H1_C"], "RST_H", "24时复位", "8,9→10"),
        (x + 112, y + 18, ["OSC_OUT", "PAUSE_EN"], "SEC_CLK", "暂停门控", "11,12→13"),
    ]
    for gx, gy, ins, out, name, pins in gates:
        and_gate(c, gx, gy, 18, 14)
        for k, (yy, nn) in enumerate(zip([gy + 3.5, gy + 10.5], ins)):
            line(c, [(gx, yy), (gx - 18, yy)], INK, 0.3)
            net(c, gx - 18, yy, nn, "l", BLUE, 5.6)
        line(c, [(gx + 18, gy + 7), (gx + 28, gy + 7)], INK, 0.3)
        net(c, gx + 28, gy + 7, out, "r", BLUE, 5.8)
        txt(c, gx + 9, gy + 16.0, name, 5.4, GRAY, "c")
        txt(c, gx + 9, gy - 4.0, pins, 4.8, LIGHTGRAY, "c")


def draw_pause_leds_compact(c, x, y, w, h):
    rect(c, x, y, w, h, stroke=INK, fill=WHITE, lw=0.3, r=0.8)
    txt(c, x + 4, y + h - 5.5, "暂停 / 冒号 LED", 6.4, INK, "l", bold=True)
    # pause row
    yy = y + 46
    txt(c, x + 6, yy + 2.0, "+5V", 5.2, RED, "l")
    line(c, [(x + 6, yy), (x + 10, yy)], RED, 0.3)
    resistor_h(c, x + 17, yy, 8, 2.6, "", "1K")
    line(c, [(x + 21, yy), (x + 34, yy)], INK, 0.3)
    dot(c, x + 34, yy)
    net(c, x + 34, yy, "PAUSE_EN", "u", BLUE, 5.4)
    line(c, [(x + 34, yy), (x + 52, yy)], INK, 0.3)
    button_h(c, x + 58, yy, "K4 暂停", "")
    line(c, [(x + 63, yy), (x + 78, yy)], INK, 0.3)
    gnd_symbol(c, x + 78, yy, label=False)
    txt(c, x + 78, yy - 6.0, "GND", 4.8, GRAY, "c")
    # LEDs: 4 branches
    txt(c, x + 6, y + 32, "+5V", 5.0, RED, "l")
    line(c, [(x + 6, y + 30), (x + 150, y + 30)], RED, 0.3)
    for k in range(4):
        xx = x + 22 + k * 30
        line(c, [(xx, y + 30), (xx, y + 27)], RED, 0.25)
        rect(c, xx - 1.1, y + 20, 2.2, 6, stroke=INK, fill=WHITE, lw=0.25)
        line(c, [(xx, y + 20), (xx, y + 18)], INK, 0.25)
        led_v(c, xx, y + 14, color=RED)
        line(c, [(xx, y + 10.8), (xx, y + 8)], INK, 0.25)
    line(c, [(x + 22, y + 8), (x + 112, y + 8)], INK, 0.3)
    net(c, x + 67, y + 8, "OSC_OUT", "d", BLUE, 5.2)
    txt(c, x + 118, y + 17, "4只，两处冒号", 4.8, GRAY, "l")
    txt(c, x + 118, y + 12, "各2只；每只串", 4.8, GRAY, "l")
    txt(c, x + 118, y + 7, "220Ω", 4.8, GRAY, "l")


def draw_module_total(c, mod, x, y, w, h):
    rect(c, x, y, w, h, stroke=INK, fill=WHITE, lw=0.45, r=1.0)
    txt(c, x + w / 2, y + h - 7.0, f'{mod["short"]}  {mod["range"]}', 10.0, INK, "c", bold=True)
    txt(c, x + w / 2, y + h - 13.0, f'{mod["ic"]} CD4518 + {mod["channels"][0]["ic"]}/{mod["channels"][1]["ic"]} CD4543',
        6.4, GRAY, "c")
    # channels
    cw = (w - 18) / 2
    for k, ch in enumerate(mod["channels"]):
        cx = x + 6 + k * (cw + 6)
        cy = y + h - 70
        rect(c, cx, cy, cw, 52, stroke=GRAY, fill=PALE2, lw=0.3, r=0.6)
        txt(c, cx + cw / 2, cy + 45, f'{ch["ic"]}  CD4543', 7.0, INK, "c", bold=True)
        txt(c, cx + cw / 2, cy + 38, f'{ch["ds"]}  {ch["digit"]}', 7.6, BLUE, "c", bold=True)
        txt(c, cx + cw / 2, cy + 30, "7×220Ω → 数码管", 6.0, GRAY, "c")
        txt(c, cx + cw / 2, cy + 22, f'BCD: {ch["nets"][0]}~{ch["nets"][3]}', 5.4, GRAY, "c")
        txt(c, cx + cw / 2, cy + 14, "3、8脚→GND；5脚DP空", 5.2, GRAY, "c")
        txt(c, cx + cw / 2, cy + 6, "Q0~Q3→A~D；Qa~Qg→a~g", 5.2, GRAY, "c")
    # counter
    cy0, chh = y + 80, 82
    rect(c, x + 6, cy0, w - 12, chh, stroke=GRAY, fill=PALE, lw=0.3, r=0.6)
    txt(c, x + w / 2, cy0 + chh - 5.5, f'{mod["ic"]}  CD4518', 7.4, INK, "c", bold=True)
    for key, xx, ww in [("A", x + 10, (w - 30) / 2), ("B", x + 14 + (w - 30) / 2, (w - 30) / 2)]:
        sub = mod[key]
        yy = cy0 + 4
        hh = chh - 14
        rect(c, xx, yy, ww, hh, stroke=LIGHTGRAY, fill=WHITE, lw=0.25, r=0.4)
        txt(c, xx + 2, yy + hh - 4.5, sub["title"], 6.0, BLUE, "l", bold=True)
        # inputs
        txt(c, xx + 2, yy + hh - 13.0, f'CP0 {sub["cp0"]}', 5.6, INK, "l")
        txt(c, xx + 2, yy + hh - 22.0, f'CP1 {sub["cp1"]}', 5.6, INK, "l")
        txt(c, xx + 2, yy + hh - 31.0, f'MR {sub["mr"]}', 5.6, INK, "l")
        # outputs
        qs = sub["q"]
        for j, qn in enumerate(qs):
            txt(c, xx + ww - 2, yy + hh - 12.0 - j * 8.0, f'Q{j} {qn}', 5.4, GRAY, "r")
        txt(c, xx + 2, yy + 3.5, "VDD16→+5V", 4.8, GRAY, "l")
        txt(c, xx + ww - 2, yy + 3.5, "VSS8→GND", 4.8, GRAY, "r")
    # setting
    sy0, shh = y + 10, 62
    rect(c, x + 6, sy0, w - 12, shh, stroke=GRAY, fill=WHITE, lw=0.3, r=0.6)
    txt(c, x + 10, sy0 + shh - 5.5, "校时 / 进位网络", 6.8, INK, "l", bold=True)
    s = mod["setting"]
    if s["kind"] == "sec":
        yb = sy0 + 36
        net(c, x + 12, yb, "SEC_CLK", "l", BLUE, 5.8)
        line(c, [(x + 12, yb), (x + 18, yb)], INK, 0.3)
        resistor_h(c, x + 31, yb, 16, 3.0, "", "R_S1 100K")
        line(c, [(x + 39, yb), (x + 80, yb)], INK, 0.3)
        dot(c, x + 80, yb)
        net(c, x + 80, yb, "SEC_CP", "u", BLUE, 5.8)
        line(c, [(x + 80, yb), (x + 100, yb)], INK, 0.3)
        button_h(c, x + 107, yb, "K1 秒+", "")
        line(c, [(x + 112, yb), (x + 126, yb)], RED, 0.3)
        txt(c, x + 129, yb - 0.8, "+5V", 5.6, RED, "l")
        txt(c, x + 12, sy0 + 12, "按住 K4 暂停后按 K1，每次 +1 秒。", 5.4, GRAY, "l")
    else:
        carry = "RST_S" if s["kind"] == "min" else "RST_M"
        node = "M1_CP" if s["kind"] == "min" else "H1_CP"
        dref = "D3" if s["kind"] == "min" else "D4"
        rref = "R_M1 100K" if s["kind"] == "min" else "R_H1 220K"
        kref = "K2 分+" if s["kind"] == "min" else "K3 时+"
        yb = sy0 + 38
        net(c, x + 12, yb, carry, "l", BLUE, 5.8)
        line(c, [(x + 12, yb), (x + 16, yb)], INK, 0.3)
        diode_h(c, x + 24, yb, "", dref)
        line(c, [(x + 28.2, yb), (x + 62, yb)], INK, 0.3)
        dot(c, x + 62, yb)
        net(c, x + 62, yb, node, "u", BLUE, 5.8)
        line(c, [(x + 62, yb), (x + 62, yb - 6)], INK, 0.3)
        resistor_v(c, x + 62, yb - 11, 7.0, 3.0, "", rref)
        line(c, [(x + 62, yb - 15), (x + 62, yb - 18)], INK, 0.3)
        gnd_symbol(c, x + 62, yb - 18, label=False)
        line(c, [(x + 62, yb), (x + 88, yb)], INK, 0.3)
        button_h(c, x + 95, yb, kref, "")
        line(c, [(x + 100, yb), (x + 116, yb)], RED, 0.3)
        txt(c, x + 119, yb - 0.8, "+5V", 5.6, RED, "l")
        txt(c, x + 12, sy0 + 12, s["note"], 5.2, GRAY, "l")
        txt(c, x + 12, sy0 + 6, "A Q3→B CP1；B Q3 NC；MR 接本地复位。", 4.8, GRAY, "l")


def arrow_v(c, x, y1, y2, color=BLUE, lw=0.5):
    """Vertical arrow from y1 to y2."""
    line(c, [(x, y1), (x, y2)], color, lw)
    d = 1 if y2 > y1 else -1
    line(c, [(x, y2 - d * 3.0), (x - 1.8, y2)], color, lw)
    line(c, [(x, y2 - d * 3.0), (x + 1.8, y2)], color, lw)


def draw_total_schematic(c):
    frame_a2(c, "数字电子钟  总电路图",
             "主控/秒脉冲 + 秒模块 + 分模块 + 时模块  |  CD4518×3 / CD4543×6 / CD4081×1 / NE555×1  |  +5V 供电  |  24 小时制",
             1, 5)
    # control box
    rect(c, 12, 312, 570, 80, stroke=INK, fill=WHITE, lw=0.45, r=1.0)
    txt(c, 16, 388.0, "主控 / 秒脉冲模块（IC11 NE555 + IC10 CD4081 + 暂停/冒号 LED）", 9.0, INK, "l", bold=True)
    draw_555_compact(c, 16, 316, 170, 68)
    draw_gates_compact(c, 192, 316, 218, 68)
    draw_pause_leds_compact(c, 416, 316, 162, 68)
    # modules
    mods = [("sec", 12, 184), ("min", 202, 184), ("hour", 392, 190)]
    for key, mx, mw in mods:
        draw_module_total(c, MODULES[key], mx, 40, mw, 242)
    # interface arrows in gap 282..312
    # seconds
    arrow_v(c, 78, 312, 282, BLUE, 0.5)   # up S2_B/C
    txt(c, 78, 304.0, "S2_B, S2_C ↑", 5.8, BLUE, "c")
    arrow_v(c, 130, 282, 312, GREEN, 0.5)  # down SEC_CLK/RST_S
    txt(c, 130, 300.0, "SEC_CLK, RST_S ↓", 5.8, GREEN, "c")
    # minutes
    arrow_v(c, 268, 312, 282, BLUE, 0.5)
    txt(c, 268, 304.0, "M2_B, M2_C ↑", 5.8, BLUE, "c")
    arrow_v(c, 320, 282, 312, GREEN, 0.5)
    txt(c, 320, 300.0, "RST_S, RST_M ↓", 5.8, GREEN, "c")
    # hours
    arrow_v(c, 458, 312, 282, BLUE, 0.5)
    txt(c, 458, 304.0, "H2_B, H1_C ↑", 5.8, BLUE, "c")
    arrow_v(c, 510, 282, 312, GREEN, 0.5)
    txt(c, 510, 300.0, "RST_M, RST_H ↓", 5.8, GREEN, "c")
    # power rails
    line(c, [(12, 32), (582, 32)], RED, 0.7)
    txt(c, 16, 34.0, "+5V 母线", 5.8, RED, "l")
    line(c, [(12, 28), (582, 28)], INK, 0.7)
    txt(c, 16, 24.0, "GND 母线", 5.8, GRAY, "l")
    txt(c, 16, 18.0, "所有模块的 +5V/GND 均接板底母线；各 IC 的 VDD/VSS 就近接。", 5.6, GRAY, "l")
    txt(c, 16, 3.5, "总电路图 1/5：主控 + 秒/分/时模块（模块内部细节见 2~4 页）", 6.0, GRAY, "l")
    txt(c, 580, 3.5, "数字电子钟 · 图5", 6.0, GRAY, "r")


def draw_connector(c, x, y, pins=6, spacing=5.0, label="J1", up=True):
    """Draw a 6-pin header centered at x, y; pins vertical upward/downward."""
    w = (pins - 1) * spacing
    rect(c, x - w / 2 - 2.5, y - 2.5, w + 5, 5, stroke=INK, fill=PALE, lw=0.3, r=0.5)
    for k in range(pins):
        px = x - w / 2 + k * spacing
        c.saveState()
        c.setFillColor(WHITE)
        c.setStrokeColor(INK)
        c.setLineWidth(0.25 * mm)
        c.circle(px * mm, y * mm, 0.9 * mm, stroke=1, fill=1)
        c.restoreState()
        txt(c, px, y + (2.2 if up else -3.6), str(k + 1), 4.6, GRAY, "c")
    if label:
        txt(c, x - w / 2 - 4.0, y + 1.5, label, 6.2, INK, "r", bold=True)


def draw_connection_page(c):
    page_border(c, "数字电子钟  模块连接图",
                "主控/秒脉冲 ↔ 秒模块 / 分模块 / 时模块  |  J1~J3 6针连接器  |  同名网络直接相连  |  +5V/GND 总线并联",
                5, 5)
    # control box
    rect(c, 15, 190, 390, 80, stroke=INK, fill=WHITE, lw=0.45, r=1.0)
    txt(c, 19, 265.0, "主控 / 秒脉冲模块", 9.5, INK, "l", bold=True)
    txt(c, 19, 259.0, "IC11 NE555 + IC10 CD4081 + K4 暂停 + 4只冒号LED", 6.2, GRAY, "l")
    # sub blocks
    rect(c, 22, 198, 100, 55, stroke=GRAY, fill=PALE2, lw=0.3, r=0.6)
    txt(c, 72, 247, "IC11 NE555", 6.8, INK, "c", bold=True)
    txt(c, 72, 241, "1Hz 振荡", 5.6, GRAY, "c")
    txt(c, 72, 235, "R_A 220Ω", 5.4, GRAY, "c")
    txt(c, 72, 230, "RP1 100K→72K", 5.4, GRAY, "c")
    txt(c, 72, 225, "C1 10µF / C2 10nF", 5.4, GRAY, "c")
    txt(c, 72, 217, "输出 OSC_OUT", 5.4, BLUE, "c")
    rect(c, 130, 198, 150, 55, stroke=GRAY, fill=PALE2, lw=0.3, r=0.6)
    txt(c, 205, 247, "IC10 CD4081（一片四门）", 6.8, INK, "c", bold=True)
    txt(c, 205, 240, "A: S2_B·S2_C → RST_S", 5.4, GRAY, "c")
    txt(c, 205, 234, "B: M2_B·M2_C → RST_M", 5.4, GRAY, "c")
    txt(c, 205, 228, "C: H2_B·H1_C → RST_H", 5.4, GRAY, "c")
    txt(c, 205, 222, "D: OSC_OUT·PAUSE_EN → SEC_CLK", 5.4, GRAY, "c")
    txt(c, 205, 213, "14→+5V，7→GND", 5.2, GRAY, "c")
    rect(c, 288, 198, 110, 55, stroke=GRAY, fill=PALE2, lw=0.3, r=0.6)
    txt(c, 343, 247, "暂停 / 冒号 LED", 6.8, INK, "c", bold=True)
    txt(c, 343, 241, "K4 + R_pause 1K", 5.4, GRAY, "c")
    txt(c, 343, 235, "PAUSE_EN：常态高", 5.4, GRAY, "c")
    txt(c, 343, 229, "按住 K4 → 低", 5.4, GRAY, "c")
    txt(c, 343, 222, "4只LED：+5V→220Ω→", 5.2, GRAY, "c")
    txt(c, 343, 216, "阳极，阴极→OSC_OUT", 5.2, GRAY, "c")
    # modules
    modules = [
        ("秒模块", 15, 120, "J1", "IC1 CD4518", "IC8/IC9 CD4543", "DS5/DS6", "K1 秒+ / R_S1 100K", "输出 S2_B/S2_C"),
        ("分模块", 150, 120, "J2", "IC2 CD4518", "IC6/IC7 CD4543", "DS3/DS4", "K2 分+ / D3 / R_M1 100K", "输出 M2_B/M2_C"),
        ("时模块", 285, 120, "J3", "IC3 CD4518", "IC4/IC5 CD4543", "DS1/DS2", "K3 时+ / D4 / R_H1 220K", "输出 H2_B/H1_C"),
    ]
    for name, mx, mw, j, ic, dec, ds, setn, outn in modules:
        rect(c, mx, 80, mw, 80, stroke=INK, fill=WHITE, lw=0.45, r=1.0)
        txt(c, mx + mw / 2, 153, name, 9.0, INK, "c", bold=True)
        txt(c, mx + mw / 2, 147, ic, 6.2, GRAY, "c")
        txt(c, mx + mw / 2, 141, dec, 6.2, GRAY, "c")
        txt(c, mx + mw / 2, 135, ds, 6.2, GRAY, "c")
        txt(c, mx + mw / 2, 128, setn, 5.4, GRAY, "c")
        txt(c, mx + mw / 2, 121, outn, 5.4, BLUE, "c")
        txt(c, mx + mw / 2, 110, "本地复位 / 校时网络", 5.2, LIGHTGRAY, "c")
        if name == "秒模块":
            txt(c, mx + mw / 2, 101, "J1-3 SEC_CLK / J1-4 RST_S", 5.0, GRAY, "c")
            txt(c, mx + mw / 2, 95, "J1-5 S2_B / J1-6 S2_C", 5.0, GRAY, "c")
        elif name == "分模块":
            txt(c, mx + mw / 2, 101, "J2-3 RST_S / J2-4 RST_M", 5.0, GRAY, "c")
            txt(c, mx + mw / 2, 95, "J2-5 M2_B / J2-6 M2_C", 5.0, GRAY, "c")
        else:
            txt(c, mx + mw / 2, 101, "J3-3 RST_M / J3-4 RST_H", 5.0, GRAY, "c")
            txt(c, mx + mw / 2, 95, "J3-5 H2_B / J3-6 H1_C", 5.0, GRAY, "c")
        # header at top of module
        draw_connector(c, mx + mw / 2, 80 + 80, 6, 5.0, j, up=True)
    # control headers and vertical wires
    centers = [75, 210, 345]
    for idx, cx in enumerate(centers):
        j = f"J{idx+1}"
        draw_connector(c, cx, 190, 6, 5.0, j, up=False)
        # vertical wires between control header (190) and module header (160)
        for k in range(6):
            px = cx - 12.5 + k * 5.0
            line(c, [(px, 190), (px, 160)], GRAY, 0.35)
    # power bus
    line(c, [(12, 72), (408, 72)], RED, 0.6)
    txt(c, 14, 74.0, "+5V", 5.8, RED, "l")
    line(c, [(12, 68), (408, 68)], INK, 0.6)
    txt(c, 14, 64.0, "GND", 5.8, GRAY, "l")
    txt(c, 200, 74.0, "J1/J2/J3 的 1 脚 +5V、2 脚 GND 均并联到电源母线；J0 为电源输入。", 5.4, GRAY, "c")
    # connector table
    rect(c, 15, 10, 390, 50, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 19, 55.0, "连接器引脚定义", 7.2, INK, "l", bold=True)
    # table header
    cols = [19, 60, 118, 190, 250, 310]
    # We'll draw three compact tables side by side
    tables = [
        ("J1（主控↔秒模块）", [
            ("1", "+5V", "电源"), ("2", "GND", "地"),
            ("3", "SEC_CLK", "主控→秒"), ("4", "RST_S", "主控→秒"),
            ("5", "S2_B", "秒→主控"), ("6", "S2_C", "秒→主控")]),
        ("J2（主控↔分模块）", [
            ("1", "+5V", "电源"), ("2", "GND", "地"),
            ("3", "RST_S", "主控→分（进位）"), ("4", "RST_M", "主控→分（清零）"),
            ("5", "M2_B", "分→主控"), ("6", "M2_C", "分→主控")]),
        ("J3（主控↔时模块）", [
            ("1", "+5V", "电源"), ("2", "GND", "地"),
            ("3", "RST_M", "主控→时（进位）"), ("4", "RST_H", "主控→时（清零）"),
            ("5", "H2_B", "时→主控"), ("6", "H1_C", "时→主控")]),
    ]
    for ti, (title, rows) in enumerate(tables):
        tx = 19 + ti * 128
        txt(c, tx, 47.0, title, 5.8, BLUE, "l", bold=True)
        yy = 41.0
        for pin, sig, desc in rows:
            txt(c, tx, yy, pin, 5.0, GRAY, "l")
            txt(c, tx + 8, yy, sig, 5.2, INK, "l", bold=True)
            txt(c, tx + 38, yy, desc, 4.8, GRAY, "l")
            yy -= 4.6
    txt(c, 19, 12.5, "J0 电源输入：1 +5V，2 GND。J1~J3 建议用 6 针排针/排座，1 脚用方形焊盘或红线标记；插反会短路电源。", 5.0, GRAY, "l")
    # footer
    txt(c, 12, 3.2, "连接图 5/5：模块间信号与电源连接", 5.8, GRAY, "l")
    txt(c, PW - 12, 3.2, "数字电子钟 · 图6", 5.8, GRAY, "r")


if __name__ == "__main__":
    main()
