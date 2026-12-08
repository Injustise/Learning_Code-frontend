# -*- coding: utf-8 -*-
"""
前端知识手册排版引擎
------------------
把 build/src/*.md（受限 Markdown 子集）排版成一份带目录、书签、页内跳转与索引的 PDF。

两遍构建：
  第 1 遍 -> 收集 (标题 -> 页码) 映射与目录条目
  第 2 遍 -> 用上遍的映射渲染目录/索引/页眉，页码全部真实可点击

依赖：reportlab（已安装）
用法：python typeset.py --src build/src --out 前端学习手册.pdf
"""
import os
import re
import sys
import glob
import argparse

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, PageBreak,
    Table, TableStyle, KeepTogether, Flowable, CondPageBreak,
)
from reportlab.pdfgen import canvas as pdfcanvas

# ---------------------------------------------------------------- 字体
FONT_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("YH", os.path.join(FONT_DIR, "msyh.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("YHB", os.path.join(FONT_DIR, "msyhbd.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("MONO", os.path.join(FONT_DIR, "consola.ttf")))
pdfmetrics.registerFont(TTFont("MONOB", os.path.join(FONT_DIR, "consolab.ttf")))
pdfmetrics.registerFontFamily("YH", normal="YH", bold="YHB", italic="YH", boldItalic="YHB")
pdfmetrics.registerFontFamily("MONO", normal="MONO", bold="MONOB", italic="MONO", boldItalic="MONOB")

# ---------------------------------------------------------------- 版式常量
PAGE_W, PAGE_H = A4
M_LEFT, M_RIGHT = 17.5 * mm, 15.5 * mm
M_TOP, M_BOT = 19.5 * mm, 16.5 * mm
FRAME_W = PAGE_W - M_LEFT - M_RIGHT

ACCENT = colors.HexColor("#1B4F6B")
ACCENT_SOFT = colors.HexColor("#5D8CA6")
ACCENT_TINT = colors.HexColor("#EAF1F5")
INK = colors.HexColor("#23282E")
INK_SOFT = colors.HexColor("#4C555F")
MUTED = colors.HexColor("#7C8794")
RULE = colors.HexColor("#D5DDE3")
CODE_BG = colors.HexColor("#F4F6F8")
CODE_EDGE = colors.HexColor("#DFE5EA")
CODE_TXT = colors.HexColor("#26313B")
TIP_BG, TIP_EDGE = colors.HexColor("#EDF5EE"), colors.HexColor("#4E8C5F")
WARN_BG, WARN_EDGE = colors.HexColor("#FCF3E6"), colors.HexColor("#C1812F")
NOTE_BG, NOTE_EDGE = colors.HexColor("#EEF3F8"), colors.HexColor("#4A7396")
KEY_BG, KEY_EDGE = colors.HexColor("#F1EEF7"), colors.HexColor("#6B5B95")

BODY_SIZE, BODY_LEAD = 9.1, 15.0
CODE_SIZE, CODE_LEAD = 8.0, 11.4
TABLE_SIZE = 8.3

# ---------------------------------------------------------------- 文本工具
CJK_RE = re.compile(r"[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef\u3000-\u303f]")

def is_cjk(ch):
    return bool(CJK_RE.match(ch))

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace("\u00a0", " "))

def smart_join(a, b):
    """中文之间不加空格，其余加一个空格"""
    if not a:
        return b
    if not b:
        return a
    if is_cjk(a[-1]) or is_cjk(b[0]):
        return a + b
    return a + " " + b

INLINE_RE = re.compile(
    r"(`[^`]+`|\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\))"
)

CODE_RE = re.compile(r"`([^`]+)`")
BOLD_RE = re.compile(r"\*\*(.+?)\*\*", re.S)
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

CODE_COLOR = "#8A3B2E"


def _code_span(inner, code_size):
    sz = ' size="%.1f"' % code_size if code_size else ""
    pieces = []
    for seg, ascii_ in runs_of(inner):
        fnt = "MONO" if ascii_ else "YH"
        pieces.append('<font name="%s" color="%s"%s>%s</font>'
                      % (fnt, CODE_COLOR, sz, esc(seg)))
    return "".join(pieces)


def _links(s):
    out, pos = [], 0
    for m in LINK_RE.finditer(s):
        out.append(esc(s[pos:m.start()]))
        out.append('<link href="%s" color="#1B4F6B">%s</link>'
                   % (esc(m.group(2)), esc(m.group(1))))
        pos = m.end()
    out.append(esc(s[pos:]))
    return "".join(out)


def _plain(s, code_size):
    """处理代码片段与链接（不含加粗）"""
    out, pos = [], 0
    for m in CODE_RE.finditer(s):
        out.append(_links(s[pos:m.start()]))
        out.append(_code_span(m.group(1), code_size))
        pos = m.end()
    out.append(_links(s[pos:]))
    return "".join(out)


def inline_md(text, accent=ACCENT, code_size=None):
    """受限行内标记 -> reportlab Paragraph 标记（支持加粗内嵌代码）"""
    out, pos = [], 0
    for m in BOLD_RE.finditer(text):
        out.append(_plain(text[pos:m.start()], code_size))
        out.append("<b>" + _plain(m.group(1), code_size) + "</b>")
        pos = m.end()
    out.append(_plain(text[pos:], code_size))
    return "".join(out)

# ---------------------------------------------------------------- 预包装行宽
def char_width(ch, font, size):
    return pdfmetrics.stringWidth(ch, font, size)

def runs_of(s):
    """切分为 ASCII / 非 ASCII 片段"""
    rs, cur, cur_ascii = [], "", None
    for ch in s:
        a = ord(ch) < 128
        if cur_ascii is None or a == cur_ascii:
            cur += ch
            cur_ascii = a
        else:
            rs.append((cur, cur_ascii))
            cur, cur_ascii = ch, a
    if cur:
        rs.append((cur, cur_ascii))
    return rs

def width_of(s, size):
    w = 0.0
    for seg, ascii_ in runs_of(s):
        w += pdfmetrics.stringWidth(seg, "MONO" if ascii_ else "YH", size)
    return w

def wrap_code_line(line, avail, size=CODE_SIZE):
    if width_of(line, size) <= avail:
        return [line]
    out, cur = [], ""
    for ch in line:
        if width_of(cur + ch, size) > avail and cur:
            cut = max(cur.rfind(" "), cur.rfind(","), cur.rfind(";"),
                      cur.rfind(")"), cur.rfind("("))
            if cut > len(cur) * 0.55:
                out.append(cur[:cut + 1])
                cur = "    " + cur[cut + 1:]
            else:
                out.append(cur)
                cur = "    " + ch
        else:
            cur += ch
    if cur.strip():
        out.append(cur)
    return out or [""]

def code_markup(line, size=CODE_SIZE):
    """代码行 -> 保留空格、CJK 走中文字体的 markup"""
    parts = []
    for seg, ascii_ in runs_of(line):
        s = esc(seg).replace(" ", "&nbsp;")
        if ascii_:
            parts.append(s)
        else:
            parts.append('<font name="YH">%s</font>' % s)
    return "".join(parts)

# ---------------------------------------------------------------- 样式
def ps(name, **kw):
    base = dict(fontName="YH", fontSize=BODY_SIZE, leading=BODY_LEAD, textColor=INK,
                spaceBefore=0, spaceAfter=0, wordWrap="CJK")
    base.update(kw)
    return ParagraphStyle(name, **base)

# 排版档位：手册版 / 精简版
CFG = {}


def build_styles(compact=False):
    """重建全部段落样式。compact=True 时使用精简版档位。"""
    global ST_BODY, ST_LEAD, ST_BULLET, ST_NUM, ST_CODE, ST_TH, ST_TD
    global ST_CAL_T, ST_CAL_B, ST_H1T, ST_H1N, ST_H2, ST_H3, ST_H4
    global BODY_SIZE, BODY_LEAD, CODE_SIZE, CODE_LEAD, TABLE_SIZE

    if compact:
        BODY_SIZE, BODY_LEAD = 8.55, 13.1
        CODE_SIZE, CODE_LEAD = 7.35, 10.0
        TABLE_SIZE = 7.9
    else:
        BODY_SIZE, BODY_LEAD = 9.1, 15.0
        CODE_SIZE, CODE_LEAD = 8.0, 11.4
        TABLE_SIZE = 8.3

    CFG.clear()
    CFG.update(dict(
        compact=compact,
        cell_tb=2.5 if compact else 4.2,
        cell_lr=4.0 if compact else 5.0,
        code_pad=3.8 if compact else 5.6,
        ch_h=33 if compact else 46,
        ch_num=20 if compact else 30,
        ch_title=13.6 if compact else 18.5,
        ch_gap=6 if compact else 9,
        h2_before=8.0 if compact else 13,
        h2_after=3.4 if compact else 5,
        h3_before=5.0 if compact else 9.5,
        h3_after=2.2 if compact else 3.6,
        h4_before=3.5 if compact else 6,
        h4_after=1.8 if compact else 2.5,
        body_after=2.6 if compact else 4.0,
        bullet_tb=1.0 if compact else 2.2,
        cal_tb=3.6 if compact else 6,
    ))

    ST_BODY = ps("body", spaceAfter=CFG["body_after"], firstLineIndent=0)
    ST_LEAD = ps("lead", fontSize=BODY_SIZE + 0.5, leading=BODY_LEAD + 1.4,
                 textColor=INK_SOFT, spaceAfter=4)
    ST_BULLET = ps("bullet", leftIndent=13, bulletIndent=2.5,
                   spaceBefore=CFG["bullet_tb"], spaceAfter=CFG["bullet_tb"],
                   bulletFontName="YH", bulletFontSize=7.2, bulletColor=ACCENT)
    ST_NUM = ps("num", leftIndent=16, bulletIndent=1.5,
                spaceBefore=CFG["bullet_tb"], spaceAfter=CFG["bullet_tb"],
                bulletFontName="MONO", bulletFontSize=7.6, bulletColor=ACCENT)
    ST_CODE = ps("code", fontName="MONO", fontSize=CODE_SIZE, leading=CODE_LEAD,
                 textColor=CODE_TXT, wordWrap=None)
    ST_TH = ps("th", fontSize=TABLE_SIZE, leading=CODE_LEAD + 1.2, textColor=colors.white)
    ST_TD = ps("td", fontSize=TABLE_SIZE, leading=CODE_LEAD + 1.2, textColor=INK)
    ST_CAL_T = ps("calt", fontSize=BODY_SIZE - 0.2, leading=BODY_LEAD - 1.4, textColor=INK)
    ST_CAL_B = ps("calb", fontSize=BODY_SIZE - 0.35, leading=BODY_LEAD - 0.6,
                  textColor=INK_SOFT)

    ST_H1T = ps("h1t", fontName="YHB", fontSize=CFG["ch_title"], leading=CFG["ch_title"] + 4,
                textColor=ACCENT)
    ST_H1N = ps("h1n", fontName="YHB", fontSize=CFG["ch_num"], leading=CFG["ch_num"],
                textColor=colors.HexColor("#C3D4DE"))
    ST_H2 = ps("h2", fontName="YHB",
               fontSize=BODY_SIZE + 3.4 if compact else 12.6,
               leading=BODY_SIZE + 8.0 if compact else 17.5,
               textColor=INK, spaceBefore=CFG["h2_before"], spaceAfter=CFG["h2_after"],
               keepWithNext=1)
    ST_H3 = ps("h3", fontName="YHB",
               fontSize=BODY_SIZE + 1.2 if compact else 10.3,
               leading=BODY_SIZE + 5.0 if compact else 15,
               textColor=ACCENT, spaceBefore=CFG["h3_before"], spaceAfter=CFG["h3_after"],
               keepWithNext=1)
    ST_H4 = ps("h4", fontName="YHB", fontSize=BODY_SIZE + 0.5, leading=BODY_LEAD,
               textColor=INK_SOFT, spaceBefore=CFG["h4_before"], spaceAfter=CFG["h4_after"],
               keepWithNext=1)


build_styles(False)

# ---------------------------------------------------------------- 流式元素
class HR(Flowable):
    def __init__(self, w=FRAME_W, thick=0.5, color=RULE, pad=4):
        Flowable.__init__(self)
        self.w, self.thick, self.color, self.pad = w, thick, color, pad
        self.height = thick + pad * 2

    def wrap(self, aw, ah):
        self.width_ = min(self.w, aw)
        return self.width_, self.height

    def draw(self):
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thick)
        self.canv.line(0, self.pad, self.width_, self.pad)


class ChapterHead(Flowable):
    """章标题：大号浅色编号 + 标题 + 装饰线"""
    def __init__(self, number, title):
        Flowable.__init__(self)
        self.number, self.title = number, title
        self.height = CFG.get("ch_h", 46)

    def wrap(self, aw, ah):
        self.width_ = aw
        return aw, self.height

    def draw(self):
        c = self.canv
        h = self.height
        num_size = CFG.get("ch_num", 30)
        numw = 0
        if self.number:
            c.setFont("YHB", num_size)
            c.setFillColor(colors.HexColor("#C9D8E1"))
            c.drawString(0, h * 0.26, "%02d" % int(self.number))
            numw = pdfmetrics.stringWidth("%02d" % int(self.number), "YHB", num_size) + 15
        # 标题（自动缩放到可用宽度）
        size = CFG.get("ch_title", 18.5) if self.number else CFG.get("ch_title", 18.5) - 1.5
        while pdfmetrics.stringWidth(self.title, "YHB", size) > self.width_ - numw - 2 and size > 10:
            size -= 0.6
        c.setFont("YHB", size)
        c.setFillColor(ACCENT)
        c.drawString(numw, h * 0.37, self.title)
        # 线下装饰
        c.setStrokeColor(ACCENT)
        c.setLineWidth(1.5)
        c.line(0, 2, 24, 2)
        c.setStrokeColor(RULE)
        c.setLineWidth(0.6)
        c.line(24, 2, self.width_, 2)


class BoxModelFigure(Flowable):
    """盒模型四层结构示意图（矢量绘制）"""
    def __init__(self, width=FRAME_W):
        Flowable.__init__(self)
        self.width_ = width
        self.height = 150

    def wrap(self, aw, ah):
        return self.width_, self.height

    def draw(self):
        c = self.canv
        x0, y0 = 4, 8
        bw, bh = 268, self.height - 16

        # margin（最外层，虚线）
        c.setStrokeColor(colors.HexColor("#B9C6CF"))
        c.setLineWidth(0.7)
        c.setDash(2.2, 2.2)
        c.rect(x0, y0, bw, bh, stroke=1, fill=0)
        c.setDash()

        # border 带
        c.setFillColor(colors.HexColor("#8FA9BA"))
        c.setStrokeColor(colors.HexColor("#8FA9BA"))
        c.rect(x0 + 20, y0 + 17, bw - 40, bh - 34, stroke=0, fill=1)

        # padding 带
        c.setFillColor(colors.HexColor("#D8E6EE"))
        c.rect(x0 + 27, y0 + 24, bw - 54, bh - 48, stroke=0, fill=1)

        # content
        c.setFillColor(colors.white)
        c.setStrokeColor(colors.HexColor("#6F8B9C"))
        c.setLineWidth(0.6)
        c.rect(x0 + 62, y0 + 50, bw - 124, bh - 100, stroke=1, fill=1)
        c.setFillColor(INK)
        c.setFont("YHB", 8.2)
        c.drawCentredString(x0 + bw / 2, y0 + bh / 2 - 3, "content")
        c.setFont("YH", 7.4)
        c.setFillColor(INK_SOFT)
        c.drawCentredString(x0 + bw / 2, y0 + bh / 2 - 14, "内容区")

        # 右侧图例
        lx = x0 + bw + 26
        items = [("margin", "外边距（盒子外面，不撑大盒子）", colors.HexColor("#B9C6CF")),
                 ("border", "边框线（撑大盒子）", colors.HexColor("#8FA9BA")),
                 ("padding", "内边距（撑大盒子）", colors.HexColor("#D8E6EE")),
                 ("content", "内容区（width / height）", colors.white)]
        ty = y0 + bh - 12
        for name, desc, col in items:
            c.setFillColor(col)
            c.setStrokeColor(colors.HexColor("#9FB0BB"))
            c.setLineWidth(0.5)
            c.rect(lx, ty - 2.5, 7, 7, stroke=1, fill=1)
            c.setFillColor(INK)
            c.setFont("MONO", 8.0)
            c.drawString(lx + 12, ty, name)
            c.setFillColor(MUTED)
            c.setFont("YH", 7.3)
            c.drawString(lx + 12, ty - 9.5, desc)
            ty -= 25


class FlexFigure(Flowable):
    """Flex 主轴 / 侧轴 / 容器 / 项目 示意图（矢量绘制）"""
    def __init__(self, width=FRAME_W):
        Flowable.__init__(self)
        self.width_ = width
        self.height = 158

    def wrap(self, aw, ah):
        return self.width_, self.height

    def draw(self):
        c = self.canv
        x0, y0 = 26, 26
        bw, bh = 420, 104

        # 容器
        c.setFillColor(colors.HexColor("#F2F7FA"))
        c.setStrokeColor(ACCENT)
        c.setLineWidth(0.9)
        c.rect(x0, y0, bw, bh, stroke=1, fill=1)

        # 三个项目
        iw, ih, gap = 108, 52, 20
        ix = x0 + 26
        for i in range(3):
            c.setFillColor(colors.white)
            c.setStrokeColor(colors.HexColor("#7A97A8"))
            c.setLineWidth(0.7)
            c.rect(ix, y0 + 26, iw, ih, stroke=1, fill=1)
            c.setFillColor(INK_SOFT)
            c.setFont("MONO", 7.6)
            c.drawCentredString(ix + iw / 2, y0 + 26 + ih / 2 - 2, "item %d" % (i + 1))
            ix += iw + gap

        # 主轴箭头
        ay = y0 + bh + 12
        c.setStrokeColor(colors.HexColor("#C1682E"))
        c.setLineWidth(1.0)
        c.line(x0 + 8, ay, x0 + bw - 8, ay)
        for xx, sign in ((x0 + 8, 1), (x0 + bw - 8, -1)):
            c.setFillColor(colors.HexColor("#C1682E"))
            p = c.beginPath()
            p.moveTo(xx, ay)
            p.lineTo(xx + 5 * sign, ay + 2.6)
            p.lineTo(xx + 5 * sign, ay - 2.6)
            p.close()
            c.drawPath(p, stroke=0, fill=1)
        c.setFont("YH", 7.6)
        c.setFillColor(colors.HexColor("#C1682E"))
        c.drawCentredString(x0 + bw / 2, ay + 5, "main axis 主轴（默认水平，从左到右）")

        # 侧轴箭头
        ax = x0 - 12
        c.setStrokeColor(colors.HexColor("#3E7F63"))
        c.setLineWidth(1.0)
        c.line(ax, y0 + 6, ax, y0 + bh - 6)
        for yy, sign in ((y0 + 6, 1), (y0 + bh - 6, -1)):
            c.setFillColor(colors.HexColor("#3E7F63"))
            p = c.beginPath()
            p.moveTo(ax, yy)
            p.lineTo(ax - 2.6, yy + 5 * sign)
            p.lineTo(ax + 2.6, yy + 5 * sign)
            p.close()
            c.drawPath(p, stroke=0, fill=1)
        c.saveState()
        c.translate(ax - 5, y0 + bh / 2)
        c.rotate(90)
        c.setFont("YH", 7.6)
        c.setFillColor(colors.HexColor("#3E7F63"))
        c.drawCentredString(0, 0, "cross axis 侧轴（默认垂直）")
        c.restoreState()

        # 标注
        c.setFillColor(MUTED)
        c.setFont("YH", 7.4)
        c.drawString(x0, y0 - 13, "容器 = 设了 display: flex 的父元素　|　项目 = 容器的直接子元素（孙子元素不算）")


class TocRow(Flowable):
    """目录行：编号 + 标题 + 点线 + 页码，整行可点击"""
    def __init__(self, level, number, title, page, key, width):
        Flowable.__init__(self)
        self.level, self.number, self.title = level, number, title
        self.page, self.key, self.width_ = page, key, width
        self.h = {0: 15.0, 1: 12.4, 2: 11.0, 3: 11.0}[level]

    def wrap(self, aw, ah):
        return self.width_, self.h

    def draw(self):
        c = self.canv
        indent = {0: 0, 1: 13, 2: 30, 3: 44}[self.level]
        size = {0: 9.6, 1: 8.9, 2: 8.4, 3: 8.2}[self.level]
        bold = "YHB" if self.level == 0 else "YH"
        base = self.h - 3.6

        x = indent
        if self.number:
            c.setFont("MONO" if self.level <= 2 else "YH", size - 0.4)
            c.setFillColor(ACCENT_SOFT if self.level else ACCENT)
            c.drawString(x, base, self.number)
            x += pdfmetrics.stringWidth(self.number, "MONO", size - 0.4) + 6
        c.setFont(bold, size)
        c.setFillColor(INK if self.level == 0 else INK_SOFT)
        c.drawString(x, base, self.title)
        tw = pdfmetrics.stringWidth(self.title, bold, size)
        x_end = x + tw

        # 页码
        pstr = str(self.page) if self.page else ""
        pw = pdfmetrics.stringWidth(pstr, "MONO", size - 0.4)
        c.setFont("MONO", size - 0.4)
        c.setFillColor(ACCENT if self.level == 0 else MUTED)
        c.drawRightString(self.width_, base, pstr)

        # 点线
        c.setFillColor(colors.HexColor("#BFCBD3"))
        dot = 1.5
        start, stop = x_end + 4, self.width_ - pw - 5
        if stop > start:
            n = int((stop - start) // (dot + 2.0))
            for i in range(n):
                c.circle(start + i * (dot + 2.0) + dot / 2, base + 1.2, 0.42, stroke=0, fill=1)

        if self.key and self.page:
            c.linkRect("", self.key, (0, 1, self.width_, self.h - 0.5), relative=0)


class IndexRow(Flowable):
    """索引行：条目 + 若干页码（两栏并排）"""
    def __init__(self, entries, width):
        Flowable.__init__(self)
        self.entries, self.width_ = entries, width
        self.h = 14.2

    def wrap(self, aw, ah):
        return self.width_, self.h

    def draw(self):
        c = self.canv
        colw = self.width_ / 2.0
        for i, (term, refs) in enumerate(self.entries):
            x0 = i * colw
            base = 3.4
            c.setFont("YH", 8.0)
            c.setFillColor(INK_SOFT)
            t = term
            maxw = colw - 62
            while pdfmetrics.stringWidth(t, "YH", 8.0) > maxw and len(t) > 3:
                t = t[:-1]
            c.drawString(x0, base, t)

            parts = [str(p) for (_lab, p, _k) in refs if p]
            pstr = " · ".join(parts[:4]) if parts else "—"
            c.setFont("MONO", 7.4)
            c.setFillColor(ACCENT_SOFT)
            c.drawRightString(x0 + colw - 5, base, pstr)

            key = next((k for (_l, p, k) in refs if p), None)
            if key:
                c.setStrokeColor(colors.HexColor("#E6EBEF"))
                c.setLineWidth(0.4)
                c.line(x0, base - 2.8, x0 + colw - 12, base - 2.8)
                c.linkRect("", key, (x0, 0.6, x0 + colw - 8, self.h - 1.0), relative=0)


# ---------------------------------------------------------------- 解析器
class Block:
    def __init__(self, kind, **kw):
        self.kind = kind
        self.__dict__.update(kw)


def parse_cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]

def is_sep_row(cells):
    return all(re.fullmatch(r":?-{2,}:?", c.strip()) for c in cells if c.strip() != "") and cells

def parse(src_text):
    blocks, lines = [], src_text.split("\n")
    i, n = 0, len(lines)
    para = []

    def flush():
        if para:
            txt = para[0]
            for more in para[1:]:
                txt = smart_join(txt, more)
            blocks.append(Block("p", text=txt))
            para.clear()

    while i < n:
        raw = lines[i]
        line = raw.rstrip()
        st = line.strip()

        # 围栏代码
        if st.startswith("```"):
            flush()
            lang = st[3:].strip()
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(lines[i].rstrip("\n"))
                i += 1
            i += 1
            blocks.append(Block("code", lines=buf, lang=lang))
            continue

        # 目录占位
        if st == "::toc::":
            flush()
            blocks.append(Block("toc"))
            i += 1
            continue

        # 索引占位
        if st == "::index::":
            flush()
            i += 1
            ent = []
            while i < n and "||" in lines[i]:
                t, s2 = lines[i].split("||", 1)
                ent.append((t.strip(), s2.strip()))
                i += 1
            blocks.append(Block("index", entries=ent))
            continue

        if st == "::pagebreak::":
            flush()
            blocks.append(Block("pagebreak"))
            i += 1
            continue

        if st == "---":
            flush()
            blocks.append(Block("hr"))
            i += 1
            continue

        # 标题
        if st.startswith("#! "):
            flush()
            blocks.append(Block("h1u", text=st[3:].strip()))
            i += 1
            continue
        m = re.match(r"^(#{1,4})\s+(.*)$", st)
        if m:
            flush()
            blocks.append(Block("h%d" % len(m.group(1)), text=m.group(2).strip()))
            i += 1
            continue

        # 表格
        if st.startswith("|") and i + 1 < n and is_sep_row(parse_cells(lines[i + 1])):
            flush()
            header = parse_cells(line)
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(parse_cells(lines[i]))
                i += 1
            blocks.append(Block("table", header=header, rows=rows))
            continue

        # 引用 / 提示框
        if st.startswith(">"):
            flush()
            buf = []
            while i < n and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip()[1:].strip())
                i += 1
            kind, title = "note", ""
            if buf:
                mm2 = re.match(r"^\[!(TIP|WARN|NOTE|KEY|QUOTE)\]\s*(.*)$", buf[0])
                if mm2:
                    kind = mm2.group(1).lower()
                    title = mm2.group(2).strip()
                    buf = buf[1:]
            blocks.append(Block("callout", ctype=kind, title=title, lines=buf))
            continue

        # 列表
        m = re.match(r"^(\s*)[-*]\s+(.*)$", line)
        if m:
            flush()
            depth = len(m.group(1)) // 2
            items = [(depth, m.group(2))]
            i += 1
            while i < n:
                l2 = lines[i]
                m2 = re.match(r"^(\s*)[-*]\s+(.*)$", l2)
                if m2:
                    items.append((len(m2.group(1)) // 2, m2.group(2)))
                    i += 1
                elif l2.strip() and l2.startswith("    ") and not l2.strip().startswith(("|", "```", "#")):
                    d, t = items[-1]
                    items[-1] = (d, smart_join(t, l2.strip()))
                    i += 1
                else:
                    break
            blocks.append(Block("ul", items=items))
            continue

        m = re.match(r"^(\s*)(\d+)\.\s+(.*)$", line)
        if m:
            flush()
            items = [(len(m.group(1)) // 2, m.group(2), m.group(3))]
            i += 1
            while i < n:
                m2 = re.match(r"^(\s*)(\d+)\.\s+(.*)$", lines[i])
                if m2:
                    items.append((len(m2.group(1)) // 2, m2.group(2), m2.group(3)))
                    i += 1
                else:
                    break
            blocks.append(Block("ol", items=items))
            continue

        if st == "":
            flush()
            i += 1
            continue

        para.append(st)
        i += 1

    flush()
    return blocks


# ---------------------------------------------------------------- 索引计算
CODE_SPAN_RE = re.compile(r"`([^`]+)`")
TOKEN_SPLIT_RE = re.compile(r"[^A-Za-z-]+")

INDEX_CODE_TERMS = [
    # 字体与文本
    "font", "font-family", "font-size", "font-style", "font-weight", "line-height",
    "text-align", "text-decoration", "text-indent", "text-overflow", "white-space",
    # 盒模型 / 背景
    "width", "height", "margin", "padding", "border", "border-top", "border-right",
    "border-bottom", "border-left", "border-radius", "border-collapse", "box-sizing",
    "box-shadow", "overflow", "outline", "opacity",
    "background", "background-color", "background-image", "background-repeat",
    "background-position", "background-size", "background-attachment",
    # 布局
    "display", "position", "relative", "absolute", "fixed", "static",
    "top", "right", "bottom", "left", "z-index", "float", "clear",
    "flex", "flex-direction", "flex-wrap", "flex-shrink", "justify-content",
    "align-items", "align-self", "align-content",
    # 交互
    "transition", "cursor", "vertical-align", "content", "list-style",
    # 常用取值
    "border-box", "inline-block", "no-repeat", "cover", "contain",
    "space-between", "space-around", "space-evenly", "flex-start", "flex-end",
    "stretch", "hidden", "scroll", "pointer", "baseline",
    # HTML 标签
    "html", "head", "body", "title", "meta", "link", "div", "span",
    "ul", "ol", "li", "dl", "dt", "dd", "table", "thead", "tbody", "tfoot",
    "tr", "td", "th", "rowspan", "colspan",
    "form", "input", "label", "select", "option", "textarea", "button",
    "img", "video", "hr", "strong", "em", "ins", "del", "a", "br",
    "type", "name", "checked", "selected", "multiple", "placeholder",
    "src", "alt", "href", "target", "controls",
]

INDEX_CONCEPT_TERMS = [
    "选择器", "伪类", "伪元素", "权重", "优先级", "继承", "层叠",
    "盒模型", "外边距合并", "外边距塌陷", "清除浮动", "浮动", "脱标",
    "定位", "子绝父相", "弹性容器", "主轴", "侧轴", "换行",
    "精灵图", "字体图标", "版心", "图标", "基线",
    "过渡", "透明度", "光标", "溢出", "圆角", "阴影", "背景图",
    "表单", "表格", "列表", "行内元素", "块级元素", "行内块",
    "标准流", "SEO", "Emmet", "favicon", "iconfont", "编码",
]


def block_text(b):
    if b.kind in ("h1", "h1u", "h2", "h3", "h4", "p"):
        return getattr(b, "text", "")
    if b.kind == "ul":
        return " ".join(t for _d, t in b.items)
    if b.kind == "ol":
        return " ".join(t for _d, _n, t in b.items)
    if b.kind == "callout":
        return " ".join([b.title] + b.lines)
    if b.kind == "table":
        return " ".join(b.header) + " " + " ".join(" ".join(r) for r in b.rows)
    return ""


def compute_index(blocks):
    counters = [0, 0, 0]
    hits = {}

    def sec():
        if not counters[0]:
            return None
        s = "%d" % counters[0]
        if counters[1]:
            s += ".%d" % counters[1]
        if counters[2]:
            s += ".%d" % counters[2]
        return s

    for b in blocks:
        if b.kind == "h1":
            counters[0] += 1
            counters[1] = 0
            counters[2] = 0
        elif b.kind == "h2":
            counters[1] += 1
            counters[2] = 0
        elif b.kind == "h3":
            counters[2] += 1
        s = sec()
        if not s:
            continue
        text = block_text(b)
        if not text:
            continue
        is_head = b.kind in ("h1", "h2", "h3", "h4")
        head_text = getattr(b, "text", "")

        toks = set()
        for m in CODE_SPAN_RE.finditer(text):
            for t in TOKEN_SPLIT_RE.split(m.group(1)):
                if t:
                    toks.add(t)
        for term in INDEX_CODE_TERMS:
            if term in toks:
                d = hits.setdefault(term, {})
                d[s] = max(d.get(s, 0), 2 if is_head else 1)
        for term in INDEX_CONCEPT_TERMS:
            if term in text:
                d = hits.setdefault(term, {})
                pri = 2 if (is_head and term in head_text) else 1
                d[s] = max(d.get(s, 0), pri)

    return hits


def index_entries(hits):
    latin, cjk = [], []
    for term, d in hits.items():
        refs = sorted(d.items(), key=lambda kv: (-kv[1],
                                                 [int(x) for x in kv[0].split(".")]))
        secs = [s for s, _p in refs][:4]
        if re.match(r"^[A-Za-z]", term):
            latin.append((term, secs))
        else:
            cjk.append((term, secs))
    latin.sort(key=lambda e: e[0].lower())
    cjk.sort(key=lambda e: (e[1][0] if e[1] else "999", e[0]))
    return latin, cjk


# ---------------------------------------------------------------- 渲染器
class Renderer:
    def __init__(self, page_map, toc_entries, page_chapter):
        self.page_map = page_map          # key -> page
        self.toc_entries = toc_entries    # [(level, number, title, key)]
        self.page_chapter = page_chapter  # page -> 章标题
        self.counters = [0, 0, 0]
        self.collected = []
        self.chapter_seen = []

    def num_for(self, level):
        if level == 1:
            self.counters[0] += 1
            self.counters[1] = 0
            self.counters[2] = 0
            return str(self.counters[0])
        if level == 2:
            self.counters[1] += 1
            self.counters[2] = 0
            return "%d.%d" % (self.counters[0], self.counters[1])
        self.counters[2] += 1
        return "%d.%d.%d" % (self.counters[0], self.counters[1], self.counters[2])

    # ---- 各类块 -> flowables
    def heading(self, level, text, first=False):
        if level == 0:
            fl = ChapterHead("", text)
            fl.chapter_mark = text
            return [Spacer(1, 10), fl, Spacer(1, 9)]
        if level == 4:
            return [Paragraph(inline_md(text), ST_H4)]
        num = self.num_for(level)
        key = "sec-" + num
        if level == 1:
            fl = ChapterHead(num, text)
            fl.toc = (0, num, text, key)
            lead = [] if first else [PageBreak()]
            return lead + [fl, Spacer(1, 9)]
        if level == 2:
            p = Paragraph('<font name="MONO" size="9.4" color="#5D8CA6">%s</font>&nbsp;&nbsp;%s'
                          % (num, inline_md(text, code_size=8.6)), ST_H2)
            p.toc = (1, num, text, key)
            return [p]
        if level == 3:
            p = Paragraph('<font name="MONO" size="8.6" color="#1B4F6B">%s</font>&nbsp;&nbsp;%s'
                          % (num, inline_md(text, code_size=8.2)), ST_H3)
            p.toc = (2, num, text, key)
            return [p]
        p = Paragraph(inline_md(text), ST_H4)
        return [p]

    def paragraph(self, text):
        return [Paragraph(inline_md(text), ST_BODY)]

    def bullets(self, items):
        out = []
        for depth, txt in items:
            st = ST_BULLET if depth == 0 else ParagraphStyle(
                "b2", parent=ST_BULLET, leftIndent=26, bulletIndent=15)
            mark = "▪" if depth == 0 else "·"
            p = Paragraph(inline_md(txt), st, bulletText=mark)
            out.append(p)
        return out

    def ordered(self, items):
        out = []
        for depth, n, txt in items:
            p = Paragraph(inline_md(txt), ST_NUM, bulletText="%s." % n)
            out.append(p)
        return out

    def code(self, lines, lang=""):
        if lang in ("figure-box", "figure-flex"):
            fig = BoxModelFigure(FRAME_W) if lang == "figure-box" else FlexFigure(FRAME_W)
            return [Spacer(1, 3), fig, Spacer(1, 8)]
        avail = FRAME_W - 2 * 7.2 - 3.2
        wrapped = []
        for ln in lines:
            ln = ln.replace("\t", "    ")
            wrapped.extend(wrap_code_line(ln, avail))
        if not wrapped:
            wrapped = [""]
        # 行长上限（避免超长块）
        paras = []
        for ln in wrapped:
            paras.append(Paragraph(code_markup(ln), ST_CODE))
        t = Table([[paras]], colWidths=[FRAME_W])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), CODE_BG),
            ("BOX", (0, 0), (-1, -1), 0.4, CODE_EDGE),
            ("LINEBEFORE", (0, 0), (0, -1), 2.2, ACCENT_SOFT),
            ("LEFTPADDING", (0, 0), (-1, -1), 8.2),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6.5),
            ("TOPPADDING", (0, 0), (-1, -1), CFG.get("code_pad", 5.6)),
            ("BOTTOMPADDING", (0, 0), (-1, -1), CFG.get("code_pad", 5.6)),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ]))
        return [Spacer(1, 1.2), t, Spacer(1, CFG.get("body_after", 4) + 2)]

    def callout(self, ctype, title, lines):
        palette = {"tip": (TIP_BG, TIP_EDGE, "提示"),
                   "warn": (WARN_BG, WARN_EDGE, "易错"),
                   "note": (NOTE_BG, NOTE_EDGE, "说明"),
                   "key": (KEY_BG, KEY_EDGE, "要点"),
                   "quote": (ACCENT_TINT, ACCENT, "注")}
        bg, edge, default_label = palette.get(ctype, palette["note"])
        label = title if title else default_label
        inner = [Paragraph('<font name="YHB" size="8.6" color="%s">%s</font>'
                           % (edge.hexval().replace("0x", "#"), label), ST_CAL_T)]
        for ln in lines:
            if ln.strip() == "":
                continue
            inner.append(Spacer(1, 1.6))
            inner.append(Paragraph(inline_md(ln), ST_CAL_B))
        t = Table([[inner]], colWidths=[FRAME_W])
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), bg),
            ("BOX", (0, 0), (-1, -1), 0.4, colors.Color(
                edge.red, edge.green, edge.blue, 0.35)),
            ("LINEBEFORE", (0, 0), (0, -1), 2.6, edge),
            ("LEFTPADDING", (0, 0), (-1, -1), 9),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), CFG.get("cal_tb", 6)),
            ("BOTTOMPADDING", (0, 0), (-1, -1), CFG.get("cal_tb", 6) + 0.5),
        ]))
        return [Spacer(1, 2), t, Spacer(1, 7)]

    def table(self, header, rows):
        ncol = len(header)
        # 估算列宽
        ideal = []
        for ci in range(ncol):
            mx = pdfmetrics.stringWidth(re.sub(r"[`*]", "", header[ci]), "YHB", TABLE_SIZE) + 12
            for r in rows:
                if ci < len(r):
                    w = pdfmetrics.stringWidth(re.sub(r"[`*]", "", r[ci]), "YH", TABLE_SIZE) + 12
                    mx = max(mx, w)
            ideal.append(mx)
        total = sum(ideal)
        if total > FRAME_W:
            k = FRAME_W / total
            widths = [max(34, w * k) for w in ideal]
            s = sum(widths)
            widths = [w * FRAME_W / s for w in widths]
        else:
            widths = [w * FRAME_W / total for w in ideal]

        data = [[Paragraph(inline_md(c, accent=colors.white), ST_TH) for c in header]]
        for r in rows:
            r = r + [""] * (ncol - len(r))
            data.append([Paragraph(inline_md(c), ST_TD) for c in r[:ncol]])

        t = Table(data, colWidths=widths, repeatRows=1)
        style = [
            ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), CFG.get("cell_tb", 4.2)),
            ("BOTTOMPADDING", (0, 0), (-1, -1), CFG.get("cell_tb", 4.2)),
            ("LEFTPADDING", (0, 0), (-1, -1), CFG.get("cell_lr", 5)),
            ("RIGHTPADDING", (0, 0), (-1, -1), CFG.get("cell_lr", 5)),
            ("LINEBELOW", (0, 0), (-1, -1), 0.4, RULE),
            ("BOX", (0, 0), (-1, -1), 0.4, RULE),
        ]
        for i in range(1, len(data)):
            if i % 2 == 0:
                style.append(("BACKGROUND", (0, i), (-1, i), colors.HexColor("#F7F9FA")))
        t.setStyle(TableStyle(style))
        return [Spacer(1, 1.2), t, Spacer(1, CFG.get("body_after", 4) + 3)]

    def toc_block(self):
        out = []
        if not self.toc_entries:
            out.append(Paragraph("（目录将在第二遍生成）", ST_BODY))
            return out
        last_level0 = None
        for level, number, title, key in self.toc_entries:
            page = self.page_map.get(key, 0)
            if level == 0 and last_level0 is not None:
                out.append(Spacer(1, 3.2))
            last_level0 = number if level == 0 else last_level0
            out.append(TocRow(level, number, title, page, key, FRAME_W))
        return out

    def index_block(self, entries):
        latin, cjk = self.auto_index
        out = []
        for label, group in (("属性 / 标签索引　A – Z", latin),
                             ("概念索引　按首次出现章节排序", cjk)):
            if not group:
                continue
            out.append(Spacer(1, 5))
            out.append(Paragraph('<font name="YHB" size="9.4" color="#1B4F6B">%s</font>'
                                 % label, ST_H4))
            out.append(Spacer(1, 3))
            rows = []
            for term, secs in group:
                refs = []
                for s in secs:
                    key = "sec-" + s
                    p = self.page_map.get(key, 0)
                    if p:
                        refs.append((s, p, key))
                # 按页码升序排列并去重（同一页只出现一次）
                refs.sort(key=lambda r: r[1])
                dedup, seen = [], set()
                for r in refs:
                    if r[1] in seen:
                        continue
                    seen.add(r[1])
                    dedup.append(r)
                rows.append((term, dedup))
            for i in range(0, len(rows), 2):
                out.append(IndexRow(rows[i:i + 2], FRAME_W))
        return out

    def build(self, blocks):
        story = []
        first_chapter = True
        self.auto_index = index_entries(compute_index(blocks))
        for b in blocks:
            if b.kind == "h1":
                story.extend(self.heading(1, b.text, first=first_chapter))
                first_chapter = False
            elif b.kind == "h1u":
                story.extend(self.heading(0, b.text))
                first_chapter = False
            elif b.kind == "h2":
                story.extend(self.heading(2, b.text))
            elif b.kind == "h3":
                story.extend(self.heading(3, b.text))
            elif b.kind == "h4":
                story.extend(self.heading(4, b.text))
            elif b.kind == "p":
                story.extend(self.paragraph(b.text))
            elif b.kind == "ul":
                story.extend(self.bullets(b.items))
            elif b.kind == "ol":
                story.extend(self.ordered(b.items))
            elif b.kind == "code":
                story.extend(self.code(b.lines, b.lang))
            elif b.kind == "table":
                story.extend(self.table(b.header, b.rows))
            elif b.kind == "callout":
                story.extend(self.callout(b.ctype, b.title, b.lines))
            elif b.kind == "hr":
                story.append(Spacer(1, 2))
                story.append(HR())
                story.append(Spacer(1, 5))
            elif b.kind == "pagebreak":
                story.append(PageBreak())
            elif b.kind == "toc":
                story.extend(self.toc_block())
            elif b.kind == "index":
                story.extend(self.index_block(b.entries))
        return story


# ---------------------------------------------------------------- 文档模板
class ManualDoc(BaseDocTemplate):
    def __init__(self, fn, renderer, page_chapter_prev, **kw):
        BaseDocTemplate.__init__(self, fn, pagesize=A4,
                                 leftMargin=M_LEFT, rightMargin=M_RIGHT,
                                 topMargin=M_TOP, bottomMargin=M_BOT,
                                 title=CFG.get("doc_title", "前端基础速查手册 · HTML + CSS"),
                                 author="整理自个人学习笔记",
                                 subject="HTML / CSS 知识点、代码细节与实战应用速查",
                                 creator="typeset.py")
        self.renderer = renderer
        self.page_chapter_prev = page_chapter_prev
        self.page_chapter = {}
        self.page_keys = {}
        frame = Frame(M_LEFT, M_BOT, FRAME_W, PAGE_H - M_TOP - M_BOT,
                      id="main", leftPadding=0, rightPadding=0,
                      topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="cover", frames=[Frame(M_LEFT, M_BOT, FRAME_W,
                                                  PAGE_H - M_TOP - M_BOT, id="c")],
                         onPage=self.cover_deco),
            PageTemplate(id="body", frames=[frame], onPage=self.body_deco),
        ])

    # ---- 装饰
    def cover_deco(self, canv, doc):
        pass

    def body_deco(self, canv, doc):
        p = doc.page
        ch = self.chapter_for_page(p)
        canv.saveState()
        # 页眉
        canv.setFont("YH", 7.0)
        canv.setFillColor(MUTED)
        canv.drawString(M_LEFT, PAGE_H - M_TOP + 13,
                        CFG.get("doc_header", "前端基础速查手册  ·  HTML + CSS"))
        if ch:
            canv.drawRightString(PAGE_W - M_RIGHT, PAGE_H - M_TOP + 13, ch)
        canv.setStrokeColor(RULE)
        canv.setLineWidth(0.5)
        canv.line(M_LEFT, PAGE_H - M_TOP + 8.5, PAGE_W - M_RIGHT, PAGE_H - M_TOP + 8.5)
        # 页脚
        canv.line(M_LEFT, M_BOT - 9, PAGE_W - M_RIGHT, M_BOT - 9)
        canv.setFont("MONO", 7.4)
        canv.setFillColor(ACCENT)
        canv.drawCentredString(PAGE_W / 2, M_BOT - 19, "— %d —" % p)
        canv.restoreState()

    def chapter_for_page(self, p):
        best = ""
        for pg in sorted(self.page_chapter_prev):
            if pg <= p:
                best = self.page_chapter_prev[pg]
        return best

    def afterFlowable(self, flowable):
        mark = getattr(flowable, "chapter_mark", None)
        if mark:
            self.page_chapter[self.page] = mark
        toc = getattr(flowable, "toc", None)
        if toc:
            level, number, title, key = toc
            self.renderer.collected.append((level, number, title, key, self.page))
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(("%s  %s" % (number, title)) if number else title,
                                      key, level=min(level, 3), closed=0)
            if level == 0:
                self.page_chapter[self.page] = title


# ---------------------------------------------------------------- 封面
def cover_flowables():
    cv = CFG.get("cover") or {}
    title = cv.get("title", "前端基础速查手册")
    sub = cv.get("sub", "HTML + CSS 知识点 · 代码细节 · 实战应用")
    eyebrow = cv.get("eyebrow", "个 人 学 习 成 果 整 理")
    intro = cv.get("intro") or [
        "这份手册由这段时间的全部学习痕迹整理而成：94 张课堂笔记截图、19 个 HTML 与 5 个 CSS 代码文件。",
        "目标只有一个——忘记某个属性、想不起某段布局怎么写的时候，能在 30 秒内翻到并直接抄走。",
    ]
    feats = cv.get("feats") or [
        ("三层内容", "知识点 · 代码细节 · 应用配方", "每个属性都给出“是什么 / 怎么写 / 什么时候用”"),
        ("四级编号", "章 → 节 → 小节 → 要点", "编号即坐标，口头或笔记里都能直接引用"),
        ("三种检索", "目录 · 索引 · 场景", "知道名字查索引，知道问题查场景，都不确定翻目录"),
    ]
    foot = cv.get("foot", "整理时间：2026 年 12 月　|　素材：html笔记 94 张 · css笔记 与代码 25 个文件")

    out = [Spacer(1, 96)]
    out.append(Paragraph('<font name="YH" size="9" color="#7C8794">%s</font>' % eyebrow,
                         ps("cv0", alignment=TA_LEFT)))
    out.append(Spacer(1, 14))
    out.append(Paragraph('<font name="YHB" size="31" color="#1B4F6B">%s</font>' % title,
                         ps("cv1", leading=38)))
    out.append(Spacer(1, 6))
    out.append(Paragraph('<font name="YH" size="13.5" color="#5D8CA6">%s</font>' % sub,
                         ps("cv2", leading=20)))
    out.append(Spacer(1, 16))
    out.append(HR(thick=1.6, color=ACCENT, pad=0))
    out.append(Spacer(1, 26))

    for t in intro:
        out.append(Paragraph('<font size="9.6" color="#4C555F">%s</font>' % t,
                             ps("cvi", leading=17, spaceAfter=3)))
    out.append(Spacer(1, 34))

    # 封面特性卡
    data = []
    for a, b, c in feats:
        data.append([
            Paragraph('<font name="YHB" size="9.2" color="#1B4F6B">%s</font>' % a, ps("f0", leading=13)),
            Paragraph('<font size="8.8" color="#23282E">%s</font>' % b, ps("f1", leading=13)),
            Paragraph('<font size="8.2" color="#7C8794">%s</font>' % c, ps("f2", leading=13)),
        ])
    t = Table(data, colWidths=[52, 168, FRAME_W - 52 - 168])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("LINEBELOW", (0, 0), (-1, -2), 0.4, RULE),
        ("LINEABOVE", (0, 0), (-1, 0), 0.4, RULE),
        ("LINEBELOW", (0, -1), (-1, -1), 0.4, RULE),
    ]))
    out.append(t)
    out.append(Spacer(1, 40))
    out.append(Paragraph('<font size="8.2" color="#9AA5B1">%s</font>' % foot,
                         ps("cvf", leading=13)))
    return out


# ---------------------------------------------------------------- 主流程
def load_sources(src_dir):
    files = sorted(glob.glob(os.path.join(src_dir, "*.md")))
    parts = []
    for f in files:
        with open(f, "r", encoding="utf-8") as fh:
            parts.append(fh.read())
    return "\n\n".join(parts)


def build_once(out_path, blocks, page_map, toc_entries, page_chapter_prev, dry=False):
    r = Renderer(page_map, toc_entries, page_chapter_prev)
    story = [Paragraph("", ps("x"))]
    # 封面单独一页
    cover = cover_flowables()
    body = r.build(blocks)

    doc = ManualDoc(out_path, r, page_chapter_prev)

    def run():
        # 用 NextPageTemplate 切换到正文模板
        from reportlab.platypus import NextPageTemplate
        story2 = [NextPageTemplate("body")] + cover + [PageBreak()] + body
        doc.multiBuild(story2) if False else doc.build(story2)

    run()
    return r.collected, doc.page_chapter


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", default="build/src")
    ap.add_argument("--out", default="前端基础速查手册.pdf")
    ap.add_argument("--compact", action="store_true", help="精简版排版档位")
    ap.add_argument("--preset", default="manual", choices=["manual", "outline", "plan", "growth"])
    args = ap.parse_args()

    if args.preset == "outline":
        build_styles(True)
        CFG["doc_header"] = "前端知识清单  ·  HTML + CSS"
        CFG["doc_title"] = "前端知识清单 · HTML + CSS"
        CFG["cover"] = dict(
            eyebrow="个 人 学 习 成 果 · 精 简 版",
            title="前端知识清单",
            sub="HTML + CSS　只留结论的复习版",
            intro=[
                "88 页那本是讲清楚，这一本是过一遍。同样的知识点，去掉解释、案例和推导，只留结论。",
                "9 章、21 页。一章 4–5 节，一节 8–12 条，每条一个判断——适合已经学过、需要快速回忆和自查的时候翻。",
            ],
            feats=[
                ("7 章知识", "结构 → 规则 → 盒子 → 布局 → 文字 → 视觉 → 工程",
                 "按从结构到呈现的推理链排，不按学习顺序"),
                ("一条一结论", "没有解释、没有案例、没有推导",
                 "带 ▲ 的是易错点，带表格的是枚举型知识"),
                ("2 章速查", "第 8 章属性表 · 第 9 章易错点",
                 "知道名字查第 8 章，页面不对查第 9 章"),
            ],
            foot="精简版　|　完整讲解见《前端基础速查手册》　|　2026 年 12 月",
        )
    elif args.preset == "plan":
        CFG["doc_header"] = "前端实习上岸计划  ·  2026.12 – 2028.08"
        CFG["doc_title"] = "前端实习上岸计划 · 19 个月路线"
        CFG["cover"] = dict(
            eyebrow="学 习 规 划 · 2026.12 – 2028.08",
            title="前端实习上岸计划",
            sub="大一 → 大二暑假实习　19 个月可执行路线",
            intro=[
                "这份计划解决的问题是：从现在（大一上，2026 年 12 月）到大二暑假（2028 年 7 月），"
                "每一步该做什么、做到什么程度算过关。",
                "它按招聘时间倒推——2028 年 3 月是投递高峰，所有准备必须在 2028 年 2 月底前完成。",
            ],
            feats=[
                ("6 个阶段", "19 个月，每段都有验收标准", "做不到就不许往下走"),
                ("3 个项目", "业务型 · 技术型 · 亮点型", "面试官只会问简历上写的东西"),
                ("4 个检查点", "2027.02 / 06 / 08 / 12", "按招聘时间倒推，而不是按兴趣推进"),
            ],
            foot="规划时间：2026 年 12 月　|　适用对象：大一在读、已学完 HTML + CSS",
        )
    elif args.preset == "growth":
        CFG["doc_header"] = "能力成长路线  ·  大一 → 大二"
        CFG["doc_title"] = "大学能力成长路线"
        CFG["cover"] = dict(
            eyebrow="能 力 成 长 · 2026.12 – 2028.08",
            title="不止一门技术",
            sub="大一到大二的能力路线　·　为更多选择保留可能",
            intro=[
                "上一份解决“怎么拿到一份前端实习”，这一份解决更上层的问题："
                "怎么让自己两年后有得选——就业、保研、考研、出国，都走得动。",
                "结论先给：所谓全面，不是“什么都会一点”，而是“想换方向的时候换得动”。",
            ],
            feats=[
                ("四层能力", "地基 / 主干 / 广度 / 软实力", "按 30 / 35 / 20 / 15 分配时间"),
                ("四条路径", "就业 · 保研 · 考研 · 出国", "先做交集，到大二下再分叉"),
                ("六个学期", "每学期一个可交付物", "做不出来，说明这一学期白过了"),
            ],
            foot="规划时间：2026 年 12 月　|　起点：大一上，已学完 HTML + CSS",
        )
    elif args.compact:
        build_styles(True)

    src = load_sources(args.src)
    blocks = parse(src)

    page_map, toc_entries, page_chapter = {}, [], {}
    tmp = args.out + ".pass.pdf"

    for it in range(6):
        collected, pch = build_once(tmp, blocks, page_map, toc_entries, page_chapter)
        new_map = {key: page for (lvl, num, title, key, page) in collected}
        new_entries = [(lvl, num, title, key) for (lvl, num, title, key, page) in collected]
        print("pass %d: %d headings, map %s" %
              (it, len(collected), "stable" if new_map == page_map else "changed"))
        if new_map == page_map and new_entries == toc_entries:
            page_map, toc_entries, page_chapter = new_map, new_entries, pch
            break
        page_map, toc_entries, page_chapter = new_map, new_entries, pch

    for it in range(3):
        collected, pch = build_once(args.out, blocks, page_map, toc_entries, page_chapter)
        new_map = {key: page for (lvl, num, title, key, page) in collected}
        if new_map == page_map:
            print("final pass stable")
            break
        page_map, page_chapter = new_map, pch

    if os.path.exists(tmp):
        try:
            os.remove(tmp)
        except OSError:
            pass
    print("done ->", args.out)


if __name__ == "__main__":
    main()
