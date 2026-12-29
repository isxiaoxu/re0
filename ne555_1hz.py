# -*- coding: utf-8 -*-
"""Beginner-friendly single-page NE555 1Hz astable build guide."""
from reportlab.pdfgen import canvas as cv
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("WQY", "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc", subfontIndex=0))
F = "WQY"
INK = HexColor("#111111")
GRAY = HexColor("#555555")
LG = HexColor("#999999")
BLUE = HexColor("#1558A6")
RED = HexColor("#B3261E")
GREEN = HexColor("#1B6E3A")
ORANGE = HexColor("#B45F06")
BG = HexColor("#FFFDF6")
W, H = landscape(A4)
PW, PH = W / mm, H / mm


def t(c, x, y, s, size=8, color=INK, align="l", bold=False):
    c.saveState()
    c.setFont(F, size)
    c.setFillColor(color)
    for dx in ((0, 0.12) if bold else (0,)):
        if align == "c":
            c.drawCentredString((x + dx) * mm, y * mm, s)
        elif align == "r":
            c.drawRightString((x + dx) * mm, y * mm, s)
        else:
            c.drawString((x + dx) * mm, y * mm, s)
    c.restoreState()


def ln(c, pts, color=INK, w=0.35, dash=None):
    c.saveState()
    c.setStrokeColor(color)
    c.setLineWidth(w * mm)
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


def rc(c, x, y, w, h, stroke=INK, fill=None, lw=0.3, r=0):
    c.saveState()
    if stroke is not None:
        c.setStrokeColor(stroke)
    if fill is not None:
        c.setFillColor(fill)
    c.setLineWidth(lw * mm)
    if r:
        c.roundRect(x * mm, y * mm, w * mm, h * mm, r * mm,
                    stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
    else:
        c.rect(x * mm, y * mm, w * mm, h * mm,
               stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
    c.restoreState()


def dot(c, x, y, r=0.7, color=INK):
    c.saveState()
    c.setFillColor(color)
    c.circle(x * mm, y * mm, r * mm, stroke=0, fill=1)
    c.restoreState()


def res_v(c, x, y1, y2, label="", val=""):
    ln(c, [(x, y1), (x, y2)], INK, 0.35)
    ym = (y1 + y2) / 2
    h = abs(y1 - y2) * 0.55
    rc(c, x - 1.6, ym - h / 2, 3.2, h, stroke=INK, fill=HexColor("#F2E3B8"), lw=0.3)
    if label:
        t(c, x + 2.6, ym + 1.2, label, 7, GRAY)
    if val:
        t(c, x + 2.6, ym - 2.6, val, 7, INK)


def cap_v(c, x, y1, y2, label="", val="", polar=False):
    ln(c, [(x, y1), (x, (y1 + y2) / 2 + 1.2)], INK, 0.35)
    ln(c, [(x, y2), (x, (y1 + y2) / 2 - 1.2)], INK, 0.35)
    ym = (y1 + y2) / 2
    ln(c, [(x - 3.0, ym + 1.2), (x + 3.0, ym + 1.2)], INK, 0.6)
    ln(c, [(x - 3.0, ym - 1.2), (x + 3.0, ym - 1.2)], INK, 0.6)
    if polar:
        t(c, x - 3.6, ym + 2.4, "+", 9, RED, align="c", bold=True)
    if label:
        t(c, x + 4.0, ym + 1.5, label, 7, GRAY)
    if val:
        t(c, x + 4.0, ym - 2.5, val, 7, INK)


def led_v(c, x, y1, y2, label=""):
    ln(c, [(x, y1), (x, (y1 + y2) / 2 + 2.2)], INK, 0.35)
    ln(c, [(x, y2), (x, (y1 + y2) / 2 - 2.2)], INK, 0.35)
    ym = (y1 + y2) / 2
    c.saveState()
    c.setStrokeColor(RED)
    c.setFillColor(HexColor("#F7D9D6"))
    c.setLineWidth(0.4 * mm)
    c.circle(x * mm, ym * mm, 2.4 * mm, stroke=1, fill=1)
    c.restoreState()
    ln(c, [(x - 1.6, ym - 1.4), (x + 1.6, ym + 1.4)], RED, 0.35)
    ln(c, [(x - 1.6, ym + 1.4), (x + 1.6, ym - 1.4)], RED, 0.35)
    if label:
        t(c, x + 3.4, ym - 1.0, label, 6.5, RED)


def draw(c):
    rc(c, 5, 5, PW - 10, PH - 10, stroke=INK, lw=0.5)
    rc(c, 7, 7, PW - 14, PH - 14, stroke=LG, lw=0.2)
    t(c, 11, PH - 13, "NE555 1Hz 秒脉冲电路  小白搭建图（只做秒信号）", 15, INK, bold=True)
    t(c, 11, PH - 19, "目标：3 脚输出 1 秒一个脉冲（接 LED 每秒闪一次）。按图焊接，先不接后面的计数器，单独调好再联调。",
      7.2, GRAY)
    ln(c, [(11, PH - 22), (PW - 11, PH - 22)], LG, 0.2)

    # ---------------- schematic ----------------
    rc(c, 10, 28, 176, 152, stroke=HexColor("#D0D0D0"), fill=BG, lw=0.25, r=1.0)
    t(c, 14, 174, "一、原理图（按功能画，交叉没黑点 = 不相连）", 9, INK, bold=True)

    bx, by, bw, bh = 70, 78, 50, 72
    rc(c, bx, by, bw, bh, stroke=INK, fill=HexColor("#EEF3F8"), lw=0.45, r=1.0)
    t(c, bx + bw / 2, by + bh - 8, "NE555", 12, INK, align="c", bold=True)
    t(c, bx + bw / 2, by + bh - 14, "DIP-8", 7, GRAY, align="c")

    pins = {
        1: ("GND", "l", 92), 2: ("TRIG", "l", 110), 3: ("OUT", "l", 128), 4: ("RESET", "l", 146),
        5: ("CTRL", "r", 92), 6: ("THRES", "r", 110), 7: ("DISCH", "r", 128), 8: ("VCC", "r", 146),
    }
    for p, (nm, side, y) in pins.items():
        if side == "l":
            x = bx
            ln(c, [(x - 5, y), (x, y)], INK, 0.35)
            t(c, x - 6, y + 1.2, f"{p}  {nm}", 7.2, INK, align="r")
        else:
            x = bx + bw
            ln(c, [(x, y), (x + 5, y)], INK, 0.35)
            t(c, x + 6, y + 1.2, f"{p}  {nm}", 7.2, INK)

    # rails
    ln(c, [(40, 166), (160, 166)], RED, 0.7)
    t(c, 42, 169, "+5V", 9, RED, bold=True)
    ln(c, [(30, 32), (184, 32)], INK, 0.7)
    t(c, 32, 34.5, "GND", 9, INK, bold=True)

    # 555 power pins
    ln(c, [(65, 146), (65, 166)], RED, 0.4)
    ln(c, [(125, 146), (125, 166)], RED, 0.4)
    ln(c, [(65, 92), (65, 32)], INK, 0.4)
    # C2 on pin5
    ln(c, [(125, 92), (145, 92), (145, 32)], INK, 0.4)
    cap_v(c, 145, 92, 32)
    t(c, 141, 70, "C2 10nF", 7, GRAY, align="r")
    # TH bus
    ln(c, [(55, 45), (163, 45)], BLUE, 0.5)
    t(c, 57, 47.5, "TH 公共点", 7, BLUE)
    ln(c, [(65, 110), (55, 110), (55, 45)], BLUE, 0.4)      # pin2
    ln(c, [(125, 110), (135, 110), (135, 45)], BLUE, 0.4)    # pin6
    dot(c, 135, 45, 0.8, BLUE)
    dot(c, 152, 45, 0.8, BLUE)
    dot(c, 163, 45, 0.8, BLUE)
    # R_A + RP1
    ln(c, [(145, 166), (145, 128)], INK, 0.35)
    res_v(c, 145, 166, 128, "R_A", "220Ω")
    ln(c, [(125, 128), (145, 128)], INK, 0.4)
    dot(c, 145, 128, 0.8)
    ln(c, [(145, 128), (152, 128)], INK, 0.4)
    res_v(c, 152, 128, 45, "RP1", "100K 可调")
    t(c, 155, 68, "≈72K", 7, ORANGE, align="l", bold=True)
    # C1
    cap_v(c, 163, 45, 32, "C1", "10µF", polar=True)
    # output LED
    ln(c, [(65, 128), (40, 128)], GREEN, 0.4)
    t(c, 42, 132, "1Hz 输出", 7, GREEN, bold=True)
    led_v(c, 40, 128, 108, "LED")
    res_v(c, 40, 108, 88, "220Ω", "")
    ln(c, [(40, 88), (40, 32)], INK, 0.35)
    # notes
    t(c, 72, 73, "2、6 脚都接 TH：C1 正极、RP1 下端、", 6.0, BLUE, bold=True)
    t(c, 72, 67, "2 脚、6 脚四点相连。", 6.0, BLUE)
    t(c, 72, 61, "C1 长脚(+)接 TH，短脚(−)接 GND。", 6.0, RED)

    # ---------------- right panel ----------------
    rc(c, 190, 28, 96, 152, stroke=HexColor("#D0D0D0"), fill=white, lw=0.25, r=1.0)
    t(c, 194, 174, "二、实物引脚（DIP-8 俯视，缺口朝上）", 8, INK, bold=True)
    # dip-8 top view
    dx, dy, dw, dh = 214, 140, 22, 30
    rc(c, dx, dy, dw, dh, stroke=INK, fill=HexColor("#2B2B2B"), lw=0.4, r=0.8)
    c.saveState()
    c.setFillColor(white)
    c.circle((dx + dw / 2) * mm, (dy + dh + 1.0) * mm, 1.6 * mm, stroke=0, fill=1)
    c.restoreState()
    names = {1: "GND", 2: "TRIG", 3: "OUT", 4: "RESET", 5: "CTRL", 6: "THRES", 7: "DISCH", 8: "VCC"}
    for i in range(4):
        yy = dy + dh - 4 - i * 7
        # left pins 1..4
        c.saveState()
        c.setFillColor(HexColor("#DDDDDD"))
        c.circle((dx - 1.6) * mm, yy * mm, 1.0 * mm, stroke=0, fill=1)
        c.restoreState()
        t(c, dx - 3.6, yy - 0.8, f"{i + 1} {names[i + 1]}", 6.6, INK, align="r", bold=True)
        # right pins 8..5 top to bottom
        c.saveState()
        c.setFillColor(HexColor("#DDDDDD"))
        c.circle((dx + dw + 1.6) * mm, yy * mm, 1.0 * mm, stroke=0, fill=1)
        c.restoreState()
        t(c, dx + dw + 3.6, yy - 0.8, f"{8 - i} {names[8 - i]}", 6.6, INK, bold=True)

    t(c, 194, 132, "三、逐脚接线表", 8, INK, bold=True)
    rows = [
        ("1", "GND", "接电源负极 GND"),
        ("2", "TRIG", "接 TH（C1 正极、6 脚）"),
        ("3", "OUT", "1Hz 输出；可接 LED+220Ω 到 GND"),
        ("4", "RESET", "接 +5V（不要悬空）"),
        ("5", "CTRL", "经 C2 10nF 接 GND"),
        ("6", "THRES", "接 TH（C1 正极、2 脚）"),
        ("7", "DISCH", "接 R_A 与 RP1 之间"),
        ("8", "VCC", "接 +5V"),
    ]
    y = 126
    for p, nm, conn in rows:
        t(c, 194, y, p, 7, INK, bold=True)
        t(c, 201, y, nm, 7, INK)
        t(c, 222, y, conn, 6.6, GRAY)
        y -= 6.2
    t(c, 194, 72, "四、元件清单", 8, INK, bold=True)
    parts = [
        "NE555 ×1（DIP-8 座）",
        "R_A 220Ω ×1；RP1 100K 电位器 ×1",
        "C1 10µF 电解 ×1；C2 10nF 瓷片 ×1",
        "LED ×1 + 220Ω ×1（测试用，可选）",
        "5V 电源、万用板、导线",
    ]
    for i, s in enumerate(parts):
        t(c, 194, 65 - i * 5.2, "· " + s, 6.6, GRAY)

    # ---------------- steps bottom ----------------
    rc(c, 10, 8, 176, 19, stroke=HexColor("#D0D0D0"), fill=white, lw=0.25, r=0.8)
    t(c, 14, 23.5, "五、焊接/调试步骤（照顺序做）", 8, INK, bold=True)
    steps = [
        "1. 先焊 DIP-8 座、电阻、电容、电位器，最后插 NE555（缺口朝上，1 脚在左上）。",
        "2. 先连 +5V 和 GND：8 脚、4 脚接 +5V；1 脚接 GND；C1 负极、C2 一端、LED 电阻一端接 GND。",
        "3. 连 TH：2 脚、6 脚、C1 正极、RP1 下端四点连在一起；7 脚接 R_A 和 RP1 的中间点。",
        "4. 上电前量 +5V 与 GND 不短路；上电后量 8 脚约 5V、4 脚约 5V、1 脚 0V。",
        "5. 调 RP1：看 LED 每秒闪一次（或用手机秒表数 60 秒 60 次）；周期公式 T≈0.693×(220+2RP1)×10µF。",
        "6. 要 1.000s，RP1 约调到 72K（100K 电位器转约 72%）；调好后 3 脚就是秒脉冲，可接后级。",
    ]
    for i, s in enumerate(steps):
        t(c, 14, 20.5 - i * 2.1, s, 5.4, GRAY)

    # right-bottom notes
    rc(c, 190, 8, 96, 17, stroke=HexColor("#D0D0D0"), fill=white, lw=0.25, r=0.8)
    t(c, 194, 21, "六、常见问题", 8, INK, bold=True)
    t(c, 194, 15.5, "不闪：查 4 脚是否接 +5V、2/6 是否连到 C1 正极、C1 极性是否接反。", 6.0, GRAY)
    t(c, 194, 11.5, "闪太快/太慢：调 RP1；仍不对查 R_A 是否 220Ω、C1 是否 10µF。", 6.0, GRAY)

    t(c, 11, 3.0, "NE555 1Hz 秒脉冲 · 小白搭建图", 5.5, LG)
    t(c, PW - 11, 3.0, "数字电子钟 · 2026.12", 5.5, LG, align="r")


def main():
    out = "/workspace/NE555_1Hz_秒脉冲_小白搭建图.pdf"
    c = cv.Canvas(out, pagesize=(PW * mm, PH * mm))
    c.setTitle("NE555 1Hz 秒脉冲 小白搭建图")
    draw(c)
    c.save()
    print("wrote", out)


if __name__ == "__main__":
    main()
