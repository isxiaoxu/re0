# -*- coding: utf-8 -*-
"""Drawing helpers for perfboard (万用板) layout diagrams."""
from reportlab.lib.units import mm
from reportlab.lib.colors import HexColor, white
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

pdfmetrics.registerFont(TTFont("WQY", "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc", subfontIndex=0))
FONT = "WQY"

INK = HexColor("#111111")
GRAY = HexColor("#555555")
LGRAY = HexColor("#999999")
PALE = HexColor("#F3F5F7")
PALE2 = HexColor("#E9F0F7")
BLUE = HexColor("#1558A6")
RED = HexColor("#B3261E")
GREEN = HexColor("#1B6E3A")
ORANGE = HexColor("#B45F06")
PURPLE = HexColor("#6A3D9A")
CYAN = HexColor("#0B7A8A")
BOARD = HexColor("#FBF7EC")
COPPER = HexColor("#C9A227")
WHITE = white

PW, PH = 420.0, 297.0


def txt(c, x, y, s, size=6, color=INK, align="l", bold=False):
    c.saveState()
    c.setFont(FONT, size)
    c.setFillColor(color)

    def draw(dx):
        if align == "c":
            c.drawCentredString((x + dx) * mm, y * mm, s)
        elif align == "r":
            c.drawRightString((x + dx) * mm, y * mm, s)
        else:
            c.drawString((x + dx) * mm, y * mm, s)

    draw(0)
    if bold:
        draw(0.12)
    c.restoreState()


def vtxt(c, x, y, s, size=3.2, color=INK, angle=90):
    c.saveState()
    c.translate(x * mm, y * mm)
    c.rotate(angle)
    c.setFont(FONT, size)
    c.setFillColor(color)
    c.drawString(0, 0, s)
    c.restoreState()


def line(c, pts, color=INK, width=0.3, dash=None):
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


def rect(c, x, y, w, h, stroke=INK, fill=None, lw=0.3, r=0, dash=None):
    c.saveState()
    c.setLineWidth(lw * mm)
    if stroke is not None:
        c.setStrokeColor(stroke)
    if fill is not None:
        c.setFillColor(fill)
    if dash:
        c.setDash(dash)
    if r:
        c.roundRect(x * mm, y * mm, w * mm, h * mm, r * mm,
                    stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
    else:
        c.rect(x * mm, y * mm, w * mm, h * mm,
               stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
    c.restoreState()


def circle(c, x, y, r, stroke=INK, fill=None, lw=0.25):
    c.saveState()
    if stroke is not None:
        c.setStrokeColor(stroke)
    if fill is not None:
        c.setFillColor(fill)
    c.setLineWidth(lw * mm)
    c.circle(x * mm, y * mm, r * mm, stroke=1 if stroke is not None else 0,
             fill=1 if fill is not None else 0)
    c.restoreState()


def dot(c, x, y, r=0.55, color=INK):
    c.saveState()
    c.setFillColor(color)
    c.circle(x * mm, y * mm, r * mm, stroke=0, fill=1)
    c.restoreState()


def page_border(c, title, subtitle, sheet, total):
    rect(c, 6, 6, PW - 12, PH - 12, stroke=INK, lw=0.5)
    rect(c, 8, 8, PW - 16, PH - 16, stroke=LGRAY, lw=0.22)
    txt(c, 12, PH - 11, title, 15, INK, bold=True)
    txt(c, 12, PH - 16.5, subtitle, 6.8, GRAY)
    txt(c, PW - 12, PH - 11, f"图 {sheet} / {total}", 10, INK, align="r")
    txt(c, PW - 12, PH - 16.5, "数字电子技术课程设计 · 2026.12", 6.5, GRAY, align="r")
    line(c, [(12, PH - 18.5), (PW - 12, PH - 18.5)], LGRAY, 0.22)


def section(c, x, y, s, size=8.2, color=INK):
    txt(c, x, y, s, size, color, bold=True)
    w = pdfmetrics.stringWidth(s, FONT, size) / mm
    line(c, [(x, y - 1.6), (x + min(w, 110), y - 1.6)], BLUE, 0.4)


def table(c, x, y, widths, rows, size=5.0, rh=4.2, header=True):
    cx = [x]
    for w in widths:
        cx.append(cx[-1] + w)
    for ri, row in enumerate(rows):
        yy = y - ri * rh
        if header and ri == 0:
            rect(c, x, yy - rh + 0.8, sum(widths), rh, stroke=HexColor("#DDE5EE"),
                 fill=HexColor("#E8EEF5"), lw=0.18)
        for ci, cell in enumerate(row):
            col = INK if (header and ri == 0) else GRAY
            txt(c, cx[ci] + 0.8, yy - rh + 1.5, str(cell), size, col, bold=(header and ri == 0))
    for i in range(len(rows) + 1):
        yy = y - i * rh + 0.8
        line(c, [(x, yy), (x + sum(widths), yy)], HexColor("#CCCCCC"), 0.15)
    for xx in cx:
        line(c, [(xx, y + 0.8), (xx, y - len(rows) * rh + 0.8)], HexColor("#CCCCCC"), 0.15)
