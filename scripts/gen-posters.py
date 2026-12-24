#!/usr/bin/env python3
"""生成首页三张海报：assets/svg/hero.svg、poster-shuorenhua.svg、poster-santi.svg。

文字全部转成轮廓，访客没装思源宋体也不会变形。需要 fontTools 和字体文件（均为 OFL）：
  FONT_DIR=<放 serif-900.ttf / sans-600.ttf / mono-600.ttf 的目录> python3 scripts/gen-posters.py
只在改海报时本地运行，不进 CI。版色和字号约定见 DESIGN.md。
"""
import os
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

OUT = Path(__file__).resolve().parent.parent / "assets" / "svg"
FONT_DIR = Path(os.environ["FONT_DIR"])
FILES = {"serif": "serif-900.ttf", "sans": "sans-600.ttf", "mono": "mono-600.ttf"}
FONTS = {}

INK, PAPER, RED = "#171716", "#ffffff", "#d8321f"
YELLOW, GREEN, NIGHT = "#ffc928", "#125244", "#1d2a6b"


def glyphs(family):
    if family not in FONTS:
        f = TTFont(FONT_DIR / FILES[family])
        FONTS[family] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)
    return FONTS[family]


def text(s, x, y, size, fill=INK, family="serif", track=0, anchor="start"):
    """返回 (path, 宽度)，y 是基线。"""
    gs, cmap, upm = glyphs(family)
    k = size / upm
    names = [cmap[ord(c)] for c in s]
    w = sum(gs[n].width * k + track for n in names) - track
    cx = x - {"start": 0, "middle": w / 2, "end": w}[anchor]
    parts = []
    for n in names:
        pen = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
        gs[n].draw(TransformPen(pen, (k, 0, 0, -k, cx, y)))
        parts.append(pen.getCommands())
        cx += gs[n].width * k + track
    return f'<path fill="{fill}" d="{" ".join(p for p in parts if p)}"/>', w


def t(*a, **k):
    return text(*a, **k)[0]


def stroke(d, color, w):
    return f'<path fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" d="{d}"/>'


def save(name, h, title, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {h}" width="1200" height="{h}" role="img">\n'
           f"<title>{title}</title>\n<!-- Typeset in Noto Serif SC, Noto Sans SC and JetBrains Mono (OFL). -->\n"
           + "\n".join(body) + "\n</svg>\n")
    (OUT / name).write_text(svg, encoding="utf-8")
    print(name, len(svg) // 1024, "KB")


def hero():
    h = 520
    b = [f'<rect width="1200" height="{h}" fill="{YELLOW}"/>']
    # 右上角露出半张改稿纸，两句套话被红笔划掉
    b.append('<g transform="rotate(5 960 110)">')
    b.append(f'<rect x="792" y="-88" width="520" height="326" fill="{INK}"/>')
    b.append(f'<rect x="780" y="-100" width="520" height="326" fill="{PAPER}"/>')
    for y, s in ((92, "值得注意的是，"), (174, "综上所述，")):
        line, w = text(s, 822, y, 44, "#8a8a85")
        b += [stroke(f"M780 {y + 24}H1300", "#d5d5d0", 2), line,
              stroke(f"M810 {y - 12}C900 {y - 26} 980 {y - 6} {822 + w - 8:.0f} {y - 22}", RED, 7)]
    b.append("</g>")
    b += [t("ZOEUS / MRGEDIAO", 60, 82, 27, family="mono", track=3),
          t("受不了 AI 腔，", 52, 236, 108, track=-3),
          t("写了个「说人话」", 52, 376, 108, track=-3),
          t("前字节 AI 产品经理，现在自己做 AI 工具", 60, 464, 29, family="sans", track=.5)]
    save("hero.svg", h, "受不了 AI 腔，写了个「说人话」。Zoeus，前字节 AI 产品经理，现在自己做 AI 工具。", b)


def shuorenhua():
    h = 400
    b = [f'<rect width="1200" height="{h}" fill="{GREEN}"/>',
         t("说人话", 56, 176, 126, PAPER, track=-3)]
    b.append('<circle cx="462" cy="155" r="17" fill="none" stroke="#ff704f" stroke-width="8"/>')
    b.append(t("改稿，也起草", 1140, 160, 34, "#b9d8cd", "sans", 1, "end"))
    b.append(stroke("M60 222H1140", "#3f7a6b", 2))
    old, w = text("接下来，我将为大家展开详细分享。", 60, 288, 43, "#8fb8ab")
    b += [old, stroke(f"M50 276C300 262 500 284 {60 + w - 10:.0f} 266", "#ff704f", 7)]
    b.append(t("写到一半我就后悔了。真的，后悔了。", 60, 358, 49, PAPER))
    save("poster-shuorenhua.svg", h, "说人话：划掉「接下来，我将为大家展开详细分享。」，留下「写到一半我就后悔了。真的，后悔了。」", b)


def santi():
    h = 400
    b = [f'<rect width="1200" height="{h}" fill="{NIGHT}"/>']
    # 三颗太阳：大小和位置都不同，互相压住一点
    b.append(f'<circle cx="1010" cy="250" r="215" fill="{YELLOW}"/>')
    b.append('<circle cx="760" cy="120" r="92" fill="#ff704f"/>')
    b.append(f'<circle cx="700" cy="318" r="42" fill="{PAPER}"/>')
    b.append('<clipPath id="c"><circle cx="760" cy="120" r="92"/></clipPath>')
    b.append(f'<circle cx="1010" cy="250" r="215" fill="{NIGHT}" clip-path="url(#c)"/>')
    b.append(t("三体", 52, 262, 184, PAPER, track=-4))
    save("poster-santi.svg", h, "三体", b)


if __name__ == "__main__":
    hero()
    shuorenhua()
    santi()
