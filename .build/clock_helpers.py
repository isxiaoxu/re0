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


def page_border(c, title, subtitle, sheet, total=4):
    rect(c, 6, 6, PW - 12, PH - 12, stroke=INK, fill=None, lw=0.5)
    rect(c, 8, 8, PW - 16, PH - 16, stroke=LIGHTGRAY, fill=None, lw=0.25)
    txt(c, 12, PH - 11, title, 15.5, INK, "l", bold=True)
    txt(c, 12, PH - 16.5, subtitle, 7.0, GRAY, "l")
    txt(c, PW - 12, PH - 11, f"图 {sheet} / {total}", 10, INK, "r")
    txt(c, PW - 12, PH - 16.5, "数字电子技术课程设计 · 2026.12", 6.8, GRAY, "r")
    line(c, [(12, PH - 18.5), (PW - 12, PH - 18.5)], LIGHTGRAY, 0.25)


def section_title(c, x, y, s, size=11.5):
    txt(c, x, y, s, size, INK, "l", bold=True)
    # short underline
    w = pdfmetrics.stringWidth(s, FONT, size) / mm
    line(c, [(x, y - 1.8), (x + min(w, 120), y - 1.8)], BLUE, 0.45)


