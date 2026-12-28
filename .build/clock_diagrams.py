# -*- coding: utf-8 -*-
"""Generate digital clock schematic and wiring diagram PDFs."""
import os
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white, black
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# ---------- fonts ----------
FONT_PATH = "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc"
pdfmetrics.registerFont(TTFont("WQY", FONT_PATH, subfontIndex=0))
FONT = "WQY"

# ---------- colors ----------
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

W, H = landscape(A3)  # points
PW, PH = W / mm, H / mm  # 420 x 297 mm


def txt(c, x, y, s, size=7, color=INK, align="l", font=FONT, bold=False):
    """Draw text at mm coordinates (x,y baseline). size in points."""
    c.saveState()
    c.setFont(font, size)
    c.setFillColor(color)
    if bold:
        # fake bold with text render mode 2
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
    """Net label: open circle at (x,y), text to side."""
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
    """Horizontal resistor centered at (x,y), body width w."""
    rect(c, x - w / 2, y - h / 2, w, h, stroke=color, fill=WHITE, lw=lw)
    line(c, [(x - w / 2 - 2, y), (x - w / 2, y)], color, lw)
    line(c, [(x + w / 2, y), (x + w / 2 + 2, y)], color, lw)
    if label:
        txt(c, x, y + h / 2 + 1.0, label, 5.8, GRAY, "c")
    if value:
        txt(c, x, y - h / 2 - 2.5, value, 5.8, INK, "c")


def resistor_v(c, x, y, h=7.0, w=2.8, label="", value="", color=INK, lw=0.35):
    """Vertical resistor centered at (x,y), body height h."""
    rect(c, x - w / 2, y - h / 2, w, h, stroke=color, fill=WHITE, lw=lw)
    line(c, [(x, y + h / 2), (x, y + h / 2 + 2)], color, lw)
    line(c, [(x, y - h / 2), (x, y - h / 2 - 2)], color, lw)
    if value:
        txt(c, x + w / 2 + 1.0, y - 0.8, value, 5.6, INK, "l")
    if label:
        txt(c, x, y + h / 2 + 2.7, label, 5.6, GRAY, "c")


def cap_v(c, x, y, label="", value="", polar=False, color=INK):
    """Vertical capacitor centered at (x,y), two plates horizontal."""
    gap = 1.2
    line(c, [(x, y + 2.2), (x, y + gap / 2)], color, 0.35)
    line(c, [(x, y - 2.2), (x, y - gap / 2)], color, 0.35)
    # top plate
    line(c, [(x - 2.0, y + gap / 2), (x + 2.0, y + gap / 2)], color, 0.5)
    line(c, [(x - 2.0, y - gap / 2), (x + 2.0, y - gap / 2)], color, 0.5)
    if polar:
        txt(c, x - 2.8, y + 1.3, "+", 6.5, RED, "c")
    if label:
        txt(c, x + 3.0, y + 1.2, label, 5.8, GRAY, "l")
    if value:
        txt(c, x + 3.0, y - 2.3, value, 5.8, INK, "l")


def diode_h(c, x, y, label="", value="", color=INK):
    """Horizontal diode centered at (x,y), anode left, cathode right."""
    # triangle pointing right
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
    """Vertical LED centered at (x,y), anode top, cathode bottom."""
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
    # arrows
    line(c, [(x + 1.4, y + 1.0), (x + 3.0, y + 2.4)], color, 0.3)
    line(c, [(x + 2.2, y + 0.2), (x + 3.8, y + 1.6)], color, 0.3)
    if label:
        txt(c, x + 3.0, y - 0.8, label, 5.6, color, "l")


def button_h(c, x, y, label="", sub="", color=INK):
    """Horizontal pushbutton centered at (x,y), left/right terminals."""
    line(c, [(x - 5.0, y), (x - 2.0, y)], color, 0.35)
    line(c, [(x + 2.0, y), (x + 5.0, y)], color, 0.35)
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(0.4 * mm)
    c.circle((x - 2.0) * mm, y * mm, 0.55 * mm, stroke=1, fill=1)
    c.circle((x + 2.0) * mm, y * mm, 0.55 * mm, stroke=1, fill=1)
    c.restoreState()
    # actuator bar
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
    """AND gate with left edge at x, bottom y, output at x+w,y+h/2."""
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


def page_border(c, title, subtitle, sheet, total=3):
    rect(c, 6, 6, PW - 12, PH - 12, stroke=INK, fill=None, lw=0.5)
    rect(c, 8, 8, PW - 16, PH - 16, stroke=LIGHTGRAY, fill=None, lw=0.25)
    txt(c, 12, PH - 17, title, 19, INK, "l", bold=True)
    txt(c, 12, PH - 23, subtitle, 7.2, GRAY, "l")
    txt(c, PW - 12, PH - 17, f"图 {sheet} / {total}", 10, INK, "r")
    txt(c, PW - 12, PH - 23, "数字电子技术课程设计 · 2026.12", 6.8, GRAY, "r")
    line(c, [(12, PH - 26), (PW - 12, PH - 26)], LIGHTGRAY, 0.25)


def section_title(c, x, y, s, size=11.5):
    txt(c, x, y, s, size, INK, "l", bold=True)
    # short underline
    w = pdfmetrics.stringWidth(s, FONT, size) / mm
    line(c, [(x, y - 1.8), (x + min(w, 120), y - 1.8)], BLUE, 0.45)


# =====================================================================
# PAGE 1 : SCHEMATIC
# =====================================================================
def draw_seven_seg(c, x, y, w=14, h=21, color=DARK, lw=1.15):
    """Draw a 7-segment digit, x,y bottom-left of digit box."""
    def seg(pts):
        line(c, pts, color, lw, cap=1)
    # coordinates
    xl, xr = x + 1.0, x + w - 1.0
    yb, ym, yt = y + 1.0, y + h / 2, y + h - 1.0
    # a top
    seg([(xl + 1.2, yt), (xr - 1.2, yt)])
    # b upper right
    seg([(xr, yt - 1.2), (xr, ym + 0.8)])
    # c lower right
    seg([(xr, ym - 0.8), (xr, yb + 1.2)])
    # d bottom
    seg([(xl + 1.2, yb), (xr - 1.2, yb)])
    # e lower left
    seg([(xl, yb + 1.2), (xl, ym - 0.8)])
    # f upper left
    seg([(xl, ym + 0.8), (xl, yt - 1.2)])
    # g middle
    seg([(xl + 1.2, ym), (xr - 1.2, ym)])
    # tiny labels
    txt(c, x + w / 2, yt + 0.5, "a", 5.0, GRAY, "c")
    txt(c, xr + 1.0, yt - 4.2, "b", 5.0, GRAY, "l")
    txt(c, xr + 1.0, yb + 3.0, "c", 5.0, GRAY, "l")
    txt(c, x + w / 2, yb - 2.0, "d", 5.0, GRAY, "c")
    txt(c, xl - 1.0, yb + 3.0, "e", 5.0, GRAY, "r")
    txt(c, xl - 1.0, yt - 4.2, "f", 5.0, GRAY, "r")
    txt(c, x + w / 2 + 2.0, ym + 0.6, "g", 5.0, GRAY, "l")


def draw_display_column(c, col):
    x = col["x"]
    w = 58
    # display box
    dx, dy, dw, dh = x + 17, 238, 24, 24
    rect(c, dx, dy, dw, dh, stroke=INK, fill=WHITE, lw=0.35, r=1.2)
    draw_seven_seg(c, dx + 5, dy + 1.8, w=14, h=20.4)
    txt(c, x + w / 2, 265, f'{col["ds"]}  {col["digit"]}', 8.2, INK, "c", bold=True)
    txt(c, x + w / 2, 261.2, col["label"], 6.0, GRAY, "c")
    # segment pins at bottom of display (x positions a..g)
    seg_names = ["a", "b", "c", "d", "e", "f", "g"]
    seg_pins = [7, 6, 4, 2, 1, 9, 10]
    xs = [x + 6.5 + j * 7.2 for j in range(7)]
    for j, (sn, sp) in enumerate(zip(seg_names, seg_pins)):
        xx = xs[j]
        # stub from display bottom
        line(c, [(xx, dy), (xx, 236.5)], INK, 0.3)
        txt(c, xx, 233.0, str(sp), 5.0, GRAY, "c")
        txt(c, xx - 2.2, 233.2, sn, 5.2, BLUE, "r")
    # common pins 3,8 to GND
    line(c, [(dx + 3, dy), (dx + 3, 234.0), (dx + dw - 3, 234.0), (dx + dw - 3, dy)], GRAY, 0.3)
    txt(c, dx + dw / 2, 231.8, "3,8 → GND", 5.2, GRAY, "c")
    # resistors vertical
    for j, xx in enumerate(xs):
        # line from resistor top to display stub
        line(c, [(xx, 236.5), (xx, 232.5)], INK, 0.3)
        # resistor body y 224.5..230.5
        rect(c, xx - 1.3, 224.2, 2.6, 6.2, stroke=INK, fill=WHITE, lw=0.3)
        line(c, [(xx, 230.4), (xx, 232.5)], INK, 0.3)
        line(c, [(xx, 224.2), (xx, 220.0)], INK, 0.3)
        txt(c, xx, 231.3, "220Ω", 4.9, GRAY, "c")
    # decoder block
    bx, by, bw, bh = x + 1.5, 188, 55, 30
    rect(c, bx, by, bw, bh, stroke=INK, fill=PALE2, lw=0.45, r=1.0)
    txt(c, bx + bw / 2, by + bh - 5.2, f'{col["ic"]}  CD4543', 7.8, INK, "c", bold=True)
    txt(c, bx + bw / 2, by + bh - 9.0, f'{col["digit"]} 译码', 5.8, GRAY, "c")
    # outputs top labels
    for j, (sn, sp) in enumerate(zip(seg_names, seg_pins)):
        xx = xs[j]
        txt(c, xx, by + bh + 1.2, f"{sn}", 5.0, BLUE, "c")
        # pin number for decoder output (Qa..Qg)
        qpin = [9, 10, 11, 12, 13, 15, 14][j]
        txt(c, xx, by + bh - 2.3, str(qpin), 5.0, GRAY, "c")
    # inputs bottom
    in_labels = [("A", 5, col["nets"][0]), ("B", 3, col["nets"][1]),
                 ("C", 2, col["nets"][2]), ("D", 4, col["nets"][3])]
    in_xs = [x + 10, x + 22, x + 34, x + 46]
    for (letter, pin, nn), xx in zip(in_labels, in_xs):
        line(c, [(xx, by), (xx, by - 5.0)], INK, 0.3)
        txt(c, xx, by + 2.0, f"{letter} {pin}", 5.6, INK, "c")
        net(c, xx, by - 5.0, nn, "d", BLUE, 6.0)
    # small note for controls on first column only? global note below


def draw_schematic(c):
    page_border(c, "数字电子钟  电路原理图",
                "CD4518×3 计数器  |  CD4543×6 译码驱动  |  CD4081×1 复位/门控  |  NE555×1 秒脉冲  |  +5V 供电  |  24 小时制",
                1, 3)

    # ---------------- Section 1 : display ----------------
    section_title(c, 10, 273, "一、译码显示电路（IC4~IC9：CD4543×6；DS1~DS6：CL5011AH×6，共阴）")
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
        txt(c, cx, 266, f"冒号{idx}", 6.0, GRAY, "c")
        # +5V at top
        txt(c, cx, 262.0, "+5V", 5.4, RED, "c")
        line(c, [(cx - 4, 260.0), (cx + 4, 260.0)], RED, 0.35)
        for k, xx in enumerate([cx - 4.0, cx + 4.0]):
            # resistor
            line(c, [(xx, 260.0), (xx, 258.0)], RED, 0.3)
            rect(c, xx - 1.2, 252.0, 2.4, 6.0, stroke=INK, fill=WHITE, lw=0.3)
            line(c, [(xx, 258.0), (xx, 258.0)], RED, 0.3)
            line(c, [(xx, 252.0), (xx, 250.0)], INK, 0.3)
            txt(c, xx + 1.8, 254.8, "220Ω", 4.8, GRAY, "l")
            led_v(c, xx, 246.2, color=RED)
            line(c, [(xx, 243.0), (xx, 238.0)], INK, 0.3)
            dot(c, xx, 246.2, 0.0)
        line(c, [(cx - 4, 238.0), (cx + 4, 238.0)], INK, 0.3)
        net(c, cx, 238.0, "OSC_OUT", "d", BLUE, 5.8)

    # control note
    txt(c, 10, 176.5,
        "CD4543 控制端（IC4~IC9 相同）：1脚 LE→+5V（透明）；6脚 PH→GND（共阴）；7脚 BL→GND（不消隐）；16脚 VDD→+5V；8脚 VSS→GND。"
        " 每段串 1 只 220Ω；数码管 3、8 脚为公共阴极→GND；5 脚 DP 不用。",
        6.3, GRAY, "l")

    # ---------------- Section 2 : counters ----------------
    section_title(c, 10, 168.5, "二、计数电路（IC1~IC3：CD4518×3；每片含 A/B 两个同步 BCD 加计数器，上升沿/下降沿触发）")
    counter_blocks = [
        {"x": 22, "ic": "IC3", "name": "时计数器（24进制）",
         "A": {"title": "A 时个位 H1", "cp0": "GND", "cp1": "H1_CP", "mr": "RST_H",
               "q": ["H1_A", "H1_B", "H1_C", "H1_D"]},
         "B": {"title": "B 时十位 H2", "cp0": "GND", "cp1": "H1_D", "mr": "RST_H",
               "q": ["H2_A", "H2_B", "H2_C", "NC"]}},
        {"x": 152, "ic": "IC2", "name": "分计数器（60进制）",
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
        rect(c, x, 94, 120, 70, stroke=INK, fill=WHITE, lw=0.45, r=1.2)
        txt(c, x + 60, 158.8, f'{cb["ic"]}  CD4518  {cb["name"]}', 8.0, INK, "c", bold=True)
        txt(c, x + 116, 95.8, "VDD 16→+5V  VSS 8→GND", 5.3, GRAY, "r")
        # A and B sub-blocks
        for key, yy, hh in [("A", 126, 28), ("B", 98, 26)]:
            sub = cb[key]
            rect(c, x + 4, yy, 112, hh, stroke=GRAY, fill=PALE, lw=0.3, r=0.8)
            txt(c, x + 7, yy + hh - 5.0, sub["title"], 6.4, BLUE, "l", bold=True)
            # input rows
            in_rows = [(1, "CP0", sub["cp0"]), (2, "CP1", sub["cp1"]), (7 if key == "A" else 15, "MR", sub["mr"])]
            if key == "A":
                ys_in = [yy + hh - 10.5, yy + hh - 16.5, yy + hh - 22.5]
                ys_out = [yy + hh - 9.5, yy + hh - 15.0, yy + hh - 20.5, yy + hh - 26.0]
            else:
                ys_in = [yy + hh - 10.5, yy + hh - 16.0, yy + hh - 21.5]
                ys_out = [yy + hh - 9.5, yy + hh - 14.8, yy + hh - 20.1, yy + hh - 25.4]
            for (pin, nm, nn), yy2 in zip(in_rows, ys_in):
                line(c, [(x + 4, yy2), (x - 2.0, yy2)], INK, 0.3)
                txt(c, x + 6.2, yy2 - 0.7, f"{pin}  {nm}", 5.5, INK, "l")
                net(c, x - 2.0, yy2, nn, "l", BLUE, 6.0)
            # output rows
            qpins = [3, 4, 5, 6] if key == "A" else [11, 12, 13, 14]
            for j, ((pin, nn), yy2) in enumerate(zip(zip(qpins, sub["q"]), ys_out)):
                line(c, [(x + 116, yy2), (x + 122.0, yy2)], INK, 0.3)
                txt(c, x + 114, yy2 - 0.7, f"Q{j}  {pin}", 5.5, INK, "r")
                if nn == "NC":
                    txt(c, x + 123.0, yy2 - 0.7, "NC", 5.6, LIGHTGRAY, "l")
                else:
                    net(c, x + 122.0, yy2, nn, "r", BLUE, 6.0)

    # ---------------- Section 3 : 555 + gates + setting ----------------
    section_title(c, 10, 86.5, "三、秒脉冲发生器、复位/门控逻辑与校时/暂停电路")

    # ---- 555 block ----
    rect(c, 10, 10, 112, 72, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 12, 78.8, "IC11  NE555 秒脉冲发生器（T≈0.693(R_A+2R_P)C）", 7.4, INK, "l", bold=True)
    # IC box
    ix, iy, iw, ih = 48, 30, 30, 38
    rect(c, ix, iy, iw, ih, stroke=INK, fill=PALE2, lw=0.45, r=1.0)
    txt(c, ix + iw / 2, iy + ih - 5.0, "NE555", 7.6, INK, "c", bold=True)
    # left pins 1-4
    for ypin, pin, nm in [(38, 1, "GND"), (46, 2, "TRIG"), (54, 3, "OUT"), (62, 4, "RESET")]:
        line(c, [(ix, ypin), (ix - 5.0, ypin)], INK, 0.3)
        txt(c, ix + 1.5, ypin - 0.7, f"{pin} {nm}", 5.2, INK, "l")
    # right pins 5-8
    for ypin, pin, nm in [(38, 5, "CTRL"), (46, 6, "THRES"), (54, 7, "DISCH"), (62, 8, "VCC")]:
        line(c, [(ix + iw, ypin), (ix + iw + 5.0, ypin)], INK, 0.3)
        txt(c, ix + iw - 1.5, ypin - 0.7, f"{nm} {pin}", 5.2, INK, "r")
    # power rails
    line(c, [(14, 76), (118, 76)], RED, 0.5)
    txt(c, 16, 77.2, "+5V", 5.8, RED, "l")
    line(c, [(14, 15), (118, 15)], INK, 0.5)
    txt(c, 16, 11.8, "GND", 5.8, GRAY, "l")
    # pin1 GND
    line(c, [(ix - 5, 38), (40, 38), (40, 15)], INK, 0.3)
    dot(c, 40, 15)
    # pin4 reset to +5V
    line(c, [(ix - 5, 62), (42, 62), (42, 76)], INK, 0.3)
    dot(c, 42, 76)
    # pin3 OUT
    line(c, [(ix - 5, 54), (38, 54)], INK, 0.3)
    net(c, 38, 54, "OSC_OUT", "l", BLUE, 6.2)
    # pin8 VCC
    line(c, [(ix + iw + 5, 62), (112, 62), (112, 76)], INK, 0.3)
    dot(c, 112, 76)
    # R_A 220 between +5V and pin7 node
    ra_x = 88
    line(c, [(ra_x, 76), (ra_x, 72.5)], INK, 0.3)
    rect(c, ra_x - 1.3, 66.5, 2.6, 6.0, stroke=INK, fill=WHITE, lw=0.3)
    txt(c, ra_x + 2.2, 68.8, "R_A 220Ω", 5.6, INK, "l")
    line(c, [(ra_x, 66.5), (ra_x, 60.0)], INK, 0.3)
    dot(c, ra_x, 60.0)
    line(c, [(ix + iw + 5, 54), (ra_x, 54), (ra_x, 60.0)], INK, 0.3)
    # R_B pot between node 60 and node 42
    rect(c, ra_x - 1.5, 46.5, 3.0, 9.0, stroke=INK, fill=WHITE, lw=0.3)
    line(c, [(ra_x, 60.0), (ra_x, 55.5)], INK, 0.3)
    line(c, [(ra_x, 46.5), (ra_x, 42.0)], INK, 0.3)
    # potentiometer arrow
    line(c, [(ra_x + 5.5, 51.0), (ra_x + 1.5, 51.0)], INK, 0.3)
    line(c, [(ra_x + 1.5, 51.0), (ra_x + 3.0, 52.2)], INK, 0.3)
    line(c, [(ra_x + 1.5, 51.0), (ra_x + 3.0, 49.8)], INK, 0.3)
    txt(c, ra_x + 6.0, 52.8, "RP1 100K", 5.8, INK, "l")
    txt(c, ra_x + 6.0, 49.4, "调至≈72K", 5.6, GRAY, "l")
    dot(c, ra_x, 42.0)
    # pin6 to node 42
    line(c, [(ix + iw + 5, 46), (84, 46), (84, 42), (ra_x, 42)], INK, 0.3)
    # pin2 tie to TH via net label
    line(c, [(ix - 5, 46), (40, 46)], INK, 0.3)
    net(c, 40, 46, "TH", "l", BLUE, 5.8)
    net(c, ra_x, 42.0, "TH", "d", BLUE, 5.8)
    # C1 10uF from node 42 to GND
    c1x = 104
    line(c, [(ra_x, 42), (c1x, 42), (c1x, 38.0)], INK, 0.3)
    cap_v(c, c1x, 34.0, "C1", "10µF", polar=True)
    line(c, [(c1x, 31.8), (c1x, 15)], INK, 0.3)
    dot(c, c1x, 15)
    # pin5 CTRL to C2 10nF to GND
    c2x = 112
    line(c, [(ix + iw + 5, 38), (c2x, 38), (c2x, 27.0)], INK, 0.3)
    cap_v(c, c2x, 23.0, "C2", "10nF")
    line(c, [(c2x, 20.8), (c2x, 15)], INK, 0.3)
    dot(c, c2x, 15)

    # ---- CD4081 block ----
    rect(c, 130, 10, 120, 72, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 132, 78.8, "IC10  CD4081 四2输入与门（14脚→+5V，7脚→GND）", 7.4, INK, "l", bold=True)
    gates = [
        {"x": 137, "y": 58, "ins": ["S2_B", "S2_C"], "out": "RST_S", "pins": ("1", "2", "3"), "name": "60秒复位"},
        {"x": 196, "y": 58, "ins": ["M2_B", "M2_C"], "out": "RST_M", "pins": ("4", "5", "6"), "name": "60分复位"},
        {"x": 137, "y": 28, "ins": ["H2_B", "H1_C"], "out": "RST_H", "pins": ("8", "9", "10"), "name": "24时复位"},
        {"x": 196, "y": 28, "ins": ["OSC_OUT", "PAUSE_EN"], "out": "SEC_CLK", "pins": ("11", "12", "13"), "name": "暂停门控"},
    ]
    for g in gates:
        gx, gy = g["x"], g["y"]
        and_gate(c, gx, gy, 14, 12)
        # input stubs
        for k, (yy, nn, pn) in enumerate(zip([gy + 3.0, gy + 9.0], g["ins"], g["pins"][:2])):
            line(c, [(gx, yy), (gx - 5.0, yy)], INK, 0.3)
            net(c, gx - 5.0, yy, nn, "l", BLUE, 5.8)
            txt(c, gx + 1.0, yy - 0.7, pn, 5.0, GRAY, "l")
        # output
        line(c, [(gx + 14, gy + 6), (gx + 19, gy + 6)], INK, 0.3)
        net(c, gx + 19, gy + 6, g["out"], "r", BLUE, 5.9)
        txt(c, gx + 7, gy + 12.8, g["name"], 5.6, GRAY, "c")
        txt(c, gx + 7, gy - 3.0, f'{g["pins"][0]},{g["pins"][1]}→{g["pins"][2]}', 5.0, LIGHTGRAY, "c")

    # ---- setting / pause ----
    rect(c, 258, 10, 152, 72, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 260, 78.8, "校时 / 暂停网络（K1 秒+，K2 分+，K3 时+，K4 暂停）", 7.4, INK, "l", bold=True)
    # Row 1 pause
    y1 = 67
    txt(c, 262, y1 + 2.2, "+5V", 5.6, RED, "l")
    line(c, [(262, y1), (268, y1)], RED, 0.3)
    resistor_h(c, 274, y1, 10, 2.8, "", "1K")
    line(c, [(280, y1), (292, y1)], INK, 0.3)
    dot(c, 292, y1)
    net(c, 292, y1, "PAUSE_EN", "u", BLUE, 5.8)
    line(c, [(292, y1), (312, y1)], INK, 0.3)
    button_h(c, 317, y1, "K4 暂停", "按住停止秒计数")
    line(c, [(322, y1), (332, y1)], INK, 0.3)
    gnd_symbol(c, 332, y1, label=False)
    txt(c, 332, y1 - 6.5, "GND", 5.2, GRAY, "c")
    # K5 spare
    rect(c, 350, y1 - 6, 52, 14, stroke=LIGHTGRAY, fill=None, lw=0.25, dash=[2, 2], r=1)
    txt(c, 376, y1 + 1.0, "K5 备用", 6.2, LIGHTGRAY, "c")
    # Row 2 seconds set
    y2 = 50
    net(c, 262, y2, "SEC_CLK", "l", BLUE, 5.8)
    line(c, [(262, y2), (266, y2)], INK, 0.3)
    resistor_h(c, 274, y2, 10, 2.8, "", "100K")
    line(c, [(280, y2), (300, y2)], INK, 0.3)
    dot(c, 300, y2)
    net(c, 300, y2, "SEC_CP", "u", BLUE, 5.8)
    line(c, [(300, y2), (316, y2)], INK, 0.3)
    button_h(c, 321, y2, "K1 秒+", "暂停后按")
    line(c, [(326, y2), (338, y2)], RED, 0.3)
    txt(c, 340, y2 - 0.7, "+5V", 5.6, RED, "l")
    # Row 3 minutes set
    y3 = 33
    net(c, 262, y3, "RST_S", "l", BLUE, 5.8)
    line(c, [(262, y3), (265, y3)], INK, 0.3)
    diode_h(c, 271, y3, "", "1N4148")
    line(c, [(275.2, y3), (300, y3)], INK, 0.3)
    dot(c, 300, y3)
    net(c, 300, y3, "M1_CP", "u", BLUE, 5.8)
    # pull-down R
    line(c, [(300, y3), (300, 28.0)], INK, 0.3)
    resistor_v(c, 300, 24.5, 7.0, 2.8, "", "100K")
    line(c, [(300, 21.0), (300, 18.5)], INK, 0.3)
    gnd_symbol(c, 300, 18.5, label=False)
    txt(c, 300, 12.0, "GND", 5.0, GRAY, "c")
    line(c, [(300, y3), (316, y3)], INK, 0.3)
    button_h(c, 321, y3, "K2 分+", "")
    line(c, [(326, y3), (338, y3)], RED, 0.3)
    txt(c, 340, y3 - 0.7, "+5V", 5.6, RED, "l")
    # Row 4 hours set
    y4 = 16
    net(c, 262, y4, "RST_M", "l", BLUE, 5.8)
    line(c, [(262, y4), (265, y4)], INK, 0.3)
    diode_h(c, 271, y4, "", "1N4148")
    line(c, [(275.2, y4), (300, y4)], INK, 0.3)
    dot(c, 300, y4)
    net(c, 300, y4, "H1_CP", "u", BLUE, 5.8)
    line(c, [(300, y4), (300, 11.0)], INK, 0.3)
    resistor_v(c, 300, 7.5, 7.0, 2.8, "", "100K")
    # GND below board? draw at y=4? avoid; put label
    line(c, [(300, 4.0), (300, 3.2)], INK, 0.3)
    line(c, [(297.5, 3.2), (302.5, 3.2)], INK, 0.4)
    txt(c, 300, 0.8, "GND", 5.0, GRAY, "c")
    line(c, [(300, y4), (316, y4)], INK, 0.3)
    button_h(c, 321, y4, "K3 时+", "")
    line(c, [(326, y4), (338, y4)], RED, 0.3)
    txt(c, 340, y4 - 0.7, "+5V", 5.6, RED, "l")
    # note
    txt(c, 350, 46.0, "校时方法：", 6.0, INK, "l", bold=True)
    txt(c, 350, 41.0, "① 按住 K4 暂停；", 5.6, GRAY, "l")
    txt(c, 350, 37.0, "② 按 K1/K2/K3 对应位 +1；", 5.6, GRAY, "l")
    txt(c, 350, 33.0, "③ 松开 K4 恢复计时。", 5.6, GRAY, "l")
    txt(c, 350, 27.0, "K2/K3 也可在计时中直接按。", 5.4, GRAY, "l")
    txt(c, 350, 21.0, "K5 为清单多配的备用按键。", 5.4, LIGHTGRAY, "l")

    # footer
    txt(c, 12, 3.2, "注：图中同名网络标号（蓝色）表示电气连接；电源 +5V 用红色，GND 用黑色。", 5.8, GRAY, "l")
    txt(c, PW - 12, 3.2, "原理图 1/3", 5.8, GRAY, "r")


def main():
    out_pdf = "/workspace/out/数字电子钟_原理图与接线图.pdf"
    c = canvas.Canvas(out_pdf, pagesize=landscape(A3))
    c.setTitle("数字电子钟 电路原理图与接线图")
    c.setAuthor("数字电子技术课程设计")
    draw_schematic(c)
    c.showPage()
    c.save()
    print("wrote", out_pdf)


if __name__ == "__main__":
    main()
