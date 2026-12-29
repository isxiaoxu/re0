# -*- coding: utf-8 -*-
"""Perfboard grid, component footprints and wire drawing."""
from perf_helpers import *


class Board:
    def __init__(self, c, x0, y0, cols, rows, pitch=4.6):
        self.c = c
        self.x0, self.y0 = x0, y0
        self.cols, self.rows = cols, rows
        self.p = pitch
        self.w = cols * pitch
        self.h = rows * pitch

    def xy(self, col, row):
        return (self.x0 + (col - 0.5) * self.p, self.y0 + (self.rows - row + 0.5) * self.p)

    def draw(self, title=""):
        c = self.c
        rect(c, self.x0 - 1.2, self.y0 - 1.2, self.w + 2.4, self.h + 2.4,
             stroke=HexColor("#8A7A4A"), fill=BOARD, lw=0.45, r=0.8)
        # grid holes
        for col in range(1, self.cols + 1):
            for row in range(1, self.rows + 1):
                x, y = self.xy(col, row)
                circle(c, x, y, 0.38, stroke=None, fill=HexColor("#D9D2BE"), lw=0.1)
        # coordinate ticks every 5
        for col in range(1, self.cols + 1, 5):
            x, _ = self.xy(col, 1)
            txt(c, x, self.y0 - 3.2, str(col), 3.6, LGRAY, align="c")
        for row in range(1, self.rows + 1, 5):
            _, y = self.xy(1, row)
            txt(c, self.x0 - 2.4, y - 0.6, str(row), 3.6, LGRAY, align="r")
        if title:
            txt(c, self.x0, self.y0 + self.h + 2.6, title, 6.2, GRAY)

    # ---------------- footprints ----------------
    def dip(self, col, row, pins, label, names=None, color=INK):
        """Horizontal DIP: bottom pin row at `row` (pins 1..n/2 L->R),
        top pin row at row-3 (pins n/2+1..n R->L)."""
        c = self.c
        half = pins // 2
        x1, yb = self.xy(col, row)
        x2, yt = self.xy(col + half - 1, row - 3)
        rect(c, x1 - 0.9, yt - 0.4, x2 - x1 + 1.8, yb - yt + 0.8,
             stroke=color, fill=HexColor("#2B2B2B"), lw=0.35, r=0.3)
        # notch + pin1 dot
        circle(c, x1 - 0.1, (yb + yt) / 2, 0.75, stroke=None, fill=HexColor("#F0F0F0"))
        circle(c, x1, yb, 0.62, stroke=WHITE, fill=HexColor("#E8E8E8"), lw=0.25)
        # label
        txt(c, (x1 + x2) / 2, (yb + yt) / 2 - 0.8, label, 4.8, WHITE, align="c", bold=True)
        for i in range(half):
            px, py = self.xy(col + i, row)
            circle(c, px, py, 0.5, stroke=WHITE, fill=HexColor("#C9C9C9"), lw=0.2)
            txt(c, px, py + 0.9, str(i + 1), 3.3, WHITE, align="c")
            px2, py2 = self.xy(col + half - 1 - i, row - 3)
            circle(c, px2, py2, 0.5, stroke=WHITE, fill=HexColor("#C9C9C9"), lw=0.2)
            txt(c, px2, py2 - 1.8, str(pins - i), 3.3, WHITE, align="c")
        if names:
            for pin, nm in names.items():
                if pin <= half:
                    px, py = self.xy(col + pin - 1, row)
                    txt(c, px, py - 2.5, nm, 3.8, BLUE, align="c")
                else:
                    px, py = self.xy(col + pins - pin, row - 3)
                    txt(c, px, py + 1.7, nm, 3.8, BLUE, align="c")

    def display(self, col, row, label, seg_marks=True):
        """CL5011AH top view: bottom pins 1-5 at row, top pins 6-10 at row-3."""
        c = self.c
        x1, yb = self.xy(col, row)
        x2, yt = self.xy(col + 4, row - 3)
        rect(c, x1 - 2.6, yt - 1.6, x2 - x1 + 5.2, yb - yt + 3.2,
             stroke=INK, fill=HexColor("#F7F7F7"), lw=0.35, r=0.5)
        # 7-seg sketch
        sx, sy = (x1 + x2) / 2, (yb + yt) / 2
        rect(c, sx - 3.0, sy - 4.4, 6.0, 8.8, stroke=HexColor("#BBBBBB"), fill=WHITE, lw=0.2, r=0.3)
        # segments as small bars
        for (dx, dy, w, h) in [(0, 3.3, 3.2, 0.55), (0, -3.3, 3.2, 0.55), (0, 0, 3.2, 0.55),
                               (-1.6, 1.65, 0.55, 2.4), (1.6, 1.65, 0.55, 2.4),
                               (-1.6, -1.65, 0.55, 2.4), (1.6, -1.65, 0.55, 2.4)]:
            rect(c, sx + dx - w / 2, sy + dy - h / 2, w, h, stroke=None,
                 fill=HexColor("#C0392B") if seg_marks else HexColor("#E0E0E0"), lw=0.1)
        txt(c, sx, yt + 2.8, label, 4.6, INK, align="c", bold=True)
        for i in range(5):
            px, py = self.xy(col + i, row)
            circle(c, px, py, 0.5, stroke=WHITE, fill=HexColor("#BDBDBD"), lw=0.2)
            txt(c, px, py - 2.0, str(i + 1), 3.3, GRAY, align="c")
            px2, py2 = self.xy(col + 4 - i, row - 3)
            circle(c, px2, py2, 0.5, stroke=WHITE, fill=HexColor("#BDBDBD"), lw=0.2)
            txt(c, px2, py2 + 1.4, str(6 + i), 3.3, GRAY, align="c")

    def res_v(self, col, r1, r2, label="", value=""):
        c = self.c
        x, y1 = self.xy(col, r1)
        _, y2 = self.xy(col, r2)
        line(c, [(x, y1), (x, y2)], INK, 0.28)
        ym = (y1 + y2) / 2
        bh = max(abs(y1 - y2) * 0.62, 3.2)
        rect(c, x - 0.95, ym - bh / 2, 1.9, bh, stroke=INK, fill=HexColor("#D9C08A"), lw=0.25, r=0.2)
        if value:
            txt(c, x, ym - 0.7, value, 3.4, INK, align="c")

    def res_h(self, c1, c2, row, label="", value=""):
        c = self.c
        x1, y = self.xy(c1, row)
        x2, _ = self.xy(c2, row)
        line(c, [(x1, y), (x2, y)], INK, 0.28)
        xm = (x1 + x2) / 2
        bw = max(abs(x2 - x1) * 0.62, 3.4)
        rect(c, xm - bw / 2, y - 0.95, bw, 1.9, stroke=INK, fill=HexColor("#D9C08A"), lw=0.25, r=0.2)
        if value:
            txt(c, xm, y + 1.5, value, 3.4, INK, align="c")

    def cap_v(self, col, r1, r2, label="", value=""):
        c = self.c
        x, y1 = self.xy(col, r1)
        _, y2 = self.xy(col, r2)
        ym = (y1 + y2) / 2
        line(c, [(x, y1), (x, ym + 0.7)], INK, 0.28)
        line(c, [(x, y2), (x, ym - 0.7)], INK, 0.28)
        line(c, [(x - 1.5, ym + 0.7), (x + 1.5, ym + 0.7)], INK, 0.5)
        line(c, [(x - 1.5, ym - 0.7), (x + 1.5, ym - 0.7)], INK, 0.5)
        if value:
            txt(c, x + 1.8, ym - 0.7, value, 3.5, INK)

    def diode_h(self, c1, c2, row, label="", value=""):
        c = self.c
        x1, y = self.xy(c1, row)
        x2, _ = self.xy(c2, row)
        xm = (x1 + x2) / 2
        line(c, [(x1, y), (xm - 1.4, y)], INK, 0.28)
        line(c, [(xm + 1.4, y), (x2, y)], INK, 0.28)
        # triangle pointing right
        p = c.beginPath()
        p.moveTo((xm - 1.4) * mm, (y + 1.4) * mm)
        p.lineTo((xm - 1.4) * mm, (y - 1.4) * mm)
        p.lineTo((xm + 1.2) * mm, y * mm)
        p.close()
        c.saveState()
        c.setFillColor(HexColor("#333333"))
        c.setStrokeColor(INK)
        c.setLineWidth(0.25 * mm)
        c.drawPath(p, stroke=1, fill=1)
        c.restoreState()
        line(c, [(xm + 1.2, y - 1.5), (xm + 1.2, y + 1.5)], INK, 0.5)
        if value:
            txt(c, xm, y + 1.9, value, 3.4, INK, align="c")

    def button(self, c1, c2, row, label=""):
        c = self.c
        x1, y = self.xy(c1, row)
        x2, _ = self.xy(c2, row)
        xm = (x1 + x2) / 2
        line(c, [(x1, y), (xm - 1.6, y)], INK, 0.28)
        line(c, [(xm + 1.6, y), (x2, y)], INK, 0.28)
        rect(c, xm - 1.6, y - 1.5, 3.2, 3.0, stroke=INK, fill=HexColor("#4A4A4A"), lw=0.3, r=0.3)
        circle(c, xm, y, 0.7, stroke=WHITE, fill=HexColor("#D0D0D0"), lw=0.2)
        if label:
            txt(c, xm, y + 2.4, label, 4.0, INK, align="c", bold=True)

    def led(self, col, r1, r2, label=""):
        c = self.c
        x, y1 = self.xy(col, r1)
        _, y2 = self.xy(col, r2)
        ym = (y1 + y2) / 2
        line(c, [(x, y1), (x, ym + 1.2)], INK, 0.28)
        line(c, [(x, y2), (x, ym - 1.2)], INK, 0.28)
        circle(c, x, ym, 1.5, stroke=RED, fill=HexColor("#F6D5D2"), lw=0.3)
        line(c, [(x - 1.0, ym - 1.0), (x + 1.0, ym + 1.0)], RED, 0.3)
        line(c, [(x - 1.0, ym + 1.0), (x + 1.0, ym - 1.0)], RED, 0.3)
        if label:
            txt(c, x + 2.0, ym - 0.6, label, 3.6, GRAY)

    def header(self, col, row, n, label="", vertical=True, pin1_left=True):
        c = self.c
        x1, y1 = self.xy(col, row)
        if vertical:
            x2, y2 = self.xy(col, row + n - 1)
            rect(c, x1 - 1.1, y2 - 1.0, 2.2, y1 - y2 + 2.0, stroke=INK, fill=HexColor("#2B2B2B"), lw=0.25, r=0.2)
            for i in range(n):
                px, py = self.xy(col, row + i)
                circle(c, px, py, 0.45, stroke=None, fill=HexColor("#D8D8D8"))
                txt(c, px + 1.8, py - 0.6, str(i + 1), 3.4, GRAY)
        else:
            x2, y2 = self.xy(col + n - 1, row)
            rect(c, x1 - 1.0, y1 - 1.1, x2 - x1 + 2.0, 2.2, stroke=INK, fill=HexColor("#2B2B2B"), lw=0.25, r=0.2)
            for i in range(n):
                px, py = self.xy(col + i, row)
                circle(c, px, py, 0.45, stroke=None, fill=HexColor("#D8D8D8"))
                txt(c, px, py - 1.9, str(i + 1), 3.4, GRAY)
        if label:
            if vertical:
                txt(c, x1, y1 + 2.0, label, 4.2, INK, align="c", bold=True)
            else:
                txt(c, (x1 + x2) / 2, y1 + 2.0, label, 4.2, INK, align="c", bold=True)

    def tp(self, col, row, name="TP"):
        c = self.c
        x, y = self.xy(col, row)
        circle(c, x, y, 0.85, stroke=ORANGE, fill=HexColor("#FDEBD0"), lw=0.3)
        txt(c, x, y - 2.6, name, 3.2, ORANGE, align="c")

    # ---------------- wiring ----------------
    def wire(self, pts, color=GREEN, width=0.32, label="", lab_at=None):
        c = self.c
        pp = [self.xy(col, row) for col, row in pts]
        line(c, pp, color, width)
        if label:
            lx, ly = lab_at if lab_at else (pp[0][0], pp[0][1] + 1.2)
            txt(c, lx, ly, label, 3.6, color)
        return pp
