# -*- coding: utf-8 -*-
"""Overview page + entry point for the perfboard diagram set."""
from perf_helpers import *
from perf_board import Board
import perf_module
import perf_main


def draw_overview(c):
    page_border(c, "数字电子钟  万用板总体搭建图（分板方案）",
                "主控板 + 秒板 + 分板 + 时板  |  2.54mm 万用板  |  J0~J3 排针/排母连接  |  每块板先单独调试，再联调",
                1, 5)

    def thumb(x, y, w, h, title, lines):
        rect(c, x, y, w, h, stroke=INK, fill=WHITE, lw=0.45, r=1.2)
        txt(c, x + w / 2, y + h - 8, title, 8.4, INK, align="c", bold=True)
        for i, t in enumerate(lines):
            txt(c, x + w / 2, y + h - 17 - i * 5.4, t, 4.6, GRAY, align="c")

    thumb(16, 196, 92, 64, "主控 / 秒脉冲板", [
        "40×30 孔 ≈102×76mm", "NE555 + CD4081", "K4 暂停 + 4×LED",
        "J0 + B1~B4 断点", "J1/J2/J3 6P 排针"])
    thumb(114, 196, 92, 64, "秒板", [
        "48×36 孔 ≈122×91mm", "CD4518 + 2×CD4543", "DS5/DS6 + 14×220Ω",
        "K1 + R_S1 100K", "J1 + B2 断点"])
    thumb(212, 196, 92, 64, "分板", [
        "48×36 孔 ≈122×91mm", "CD4518 + 2×CD4543", "DS3/DS4 + 14×220Ω",
        "K2 + D3 + R_M1 100K", "J2 + B3 断点"])
    thumb(310, 196, 92, 64, "时板", [
        "48×36 孔 ≈122×91mm", "CD4518 + 2×CD4543", "DS1/DS2 + 14×220Ω",
        "K3 + D4 + R_H1 220K", "J3 + B4 断点"])
    txt(c, 16, 190, "连接关系：主控板 J1 ↔ 秒板 J1、J2 ↔ 分板 J2、J3 ↔ 时板 J3（每根 6P：+5V、GND 和 4 根信号）；"
                    "J0 为 2P 电源输入，B1 为总电源断点。", 4.8, BLUE)

    # BOM table
    rect(c, 12, 96, 396, 88, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    section(c, 16, 177, "整机元件清单（万用板用）", 7.6)
    rows = [("类别", "元件", "数量", "装在哪块板"),
            ("IC", "CD4518（DIP-16 座）", "3", "秒 / 分 / 时各 1"),
            ("IC", "CD4543（DIP-16 座）", "6", "秒 / 分 / 时各 2"),
            ("IC", "CD4081（DIP-14 座）", "1", "主控"),
            ("IC", "NE555（DIP-8 座）", "1", "主控"),
            ("显示", "CL5011AH 共阴数码管", "6", "秒 / 分 / 时各 2"),
            ("电阻", "220Ω（段限流 42 + LED 4 + R_A 1）", "47", "各板（余 3 只备用）"),
            ("电阻", "1K / 100K / 220K", "1 / 2 / 1", "主控 1K；R_S1、R_M1 100K；R_H1 220K"),
            ("电位器", "100K 可调", "1", "主控 RP1"),
            ("电容", "10µF 电解 / 10nF 瓷片", "1 / 1", "主控 C1 / C2"),
            ("按键", "轻触按键", "4（K1~K4，K5 备用）", "秒 / 分 / 时 / 主控"),
            ("二极管", "1N4148", "2（D3、D4，余 3 备用）", "分板 D3 / 时板 D4"),
            ("LED", "红色 LED", "4", "主控（两处冒号）"),
            ("连接器", "6P 排针/排母、2P 排针、跳线帽", "3 / 5 / 5", "J1~J3、J0/B1~B4、断点"),
            ("板材", "万用板 122×91mm ×3 + 102×76mm ×1", "4", "或 15×18cm 单板 1 块")]
    table(c, 16, 171, [20, 108, 52, 204], rows, size=4.6, rh=4.9)

    # two ways + sequence
    rect(c, 12, 14, 396, 78, stroke=INK, fill=WHITE, lw=0.35, r=1.0)
    txt(c, 16, 85, "两种装法与焊接顺序", 7.8, INK, bold=True)
    lines = [
        "① 分板（推荐）：按本套图做 4 块板，用 J1~J3 排针/排母对插或杜邦线连接，单板调好再联调；拆装方便，坏了只换一块。",
        "② 单板：把 4 块板的区域按同样布局摆到一块 15×18cm 万用板上，区域之间保留 B2/B3/B4 三个 2P 跳线作为断点，J1~J3 可省略。",
        "电源：+5V/GND 先用粗线（0.5~0.8mm 漆包线或镀锡铜线）做母线；每个 IC 的 VDD/VSS 就近接 0.1µF 去耦（可选，建议加）。",
        "焊接顺序：IC 座 → 排针/断点 → 电阻/电容/按键/LED → 数码管 → 电源母线 → 信号线 → 检查 → 插 IC 上电。",
        "先焊低矮元件（电阻、二极管），再焊 IC 座、排针，最后装数码管和电解电容，避免挡住烙铁。",
        "读图：本套图为元件面顶视，连线在背面焊接；交叉线不焊接（用绝缘线跨过），只有同一网络才可焊在一起。",
        "调试：B1 先不插，量 +5V/GND 不短路 → 插 B1 测 5V → 主控 1Hz → 断 B2/B3/B4 逐板调 → 全部插回联调。",
    ]
    for i, t in enumerate(lines):
        txt(c, 16, 77 - i * 8.2, t, 4.8, GRAY)
    txt(c, 12, 3.2, "万用板总体搭建图 1/5", 5.6, GRAY)
    txt(c, PW - 12, 3.2, "数字电子钟 · 万用板", 5.6, GRAY, align="r")


def main():
    out = "/workspace/out/数字电子钟_万用板搭建图.pdf"
    from reportlab.pdfgen import canvas as cv
    c = cv.Canvas(out, pagesize=(PW * mm, PH * mm))
    c.setTitle("数字电子钟 万用板搭建图（分板方案）")
    c.setAuthor("数字电子技术课程设计")
    draw_overview(c)
    c.showPage()
    perf_main.draw_main(c)
    c.showPage()
    for key in ("sec", "min", "hour"):
        perf_module.draw_module(c, key)
        c.showPage()
    c.save()
    print("wrote", out)


if __name__ == "__main__":
    main()
