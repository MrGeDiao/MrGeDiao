#!/usr/bin/env python3
"""重绘 assets/svg/star-growth.svg（亮）与 star-growth-dark.svg（暗）：
「说人话」的 star 累计增长曲线，版式约定见 DESIGN.md。只用系统字体，CI 上不需要额外依赖。

用法：python3 scripts/gen-star-growth.py   （依赖已登录的 gh CLI 或 GH_TOKEN）
历史逐日累计存在 data/star-history.json，每次运行只读一次 stargazers_count 补上当天。
"""
import json
import math
import subprocess
from datetime import date
from pathlib import Path

REPO = "MrGeDiao/shuorenhua"
ROOT = Path(__file__).resolve().parent.parent
HISTORY = ROOT / "data" / "star-history.json"
OUT_DIR = ROOT / "assets" / "svg"
OPEN_DATE = date(2026, 3, 22)  # 开源日
EVENTS = [
    (date(2026, 6, 18), "v1.9 加评测"),
    (date(2026, 12, 14), "v3.0 能起草"),
]

THEMES = {
    "light": {"filename": "star-growth.svg", "ink": "#171716", "mute": "#5f5f5c",
              "grid": "#e2e2e0", "line": "#125244", "ring": "#ffffff", "area": "0.10"},
    "dark": {"filename": "star-growth-dark.svg", "ink": "#ebebe8", "mute": "#a8a8a4",
             "grid": "#30363d", "line": "#5fbfa5", "ring": "#0d1117", "area": "0.14"},
}

X0, X1, Y0, PLOT_H = 92, 1180, 330, 210
SERIF = "'Songti SC', 'Noto Serif CJK SC', 'Source Han Serif SC', SimSun, serif"
SANS = "-apple-system, BlinkMacSystemFont, 'PingFang SC', 'Microsoft YaHei', 'Noto Sans CJK SC', sans-serif"


def load_history():
    """读逐日累计存档，用当前 stargazers_count 补上今天这条，回写后返回。"""
    data = json.loads(HISTORY.read_text(encoding="utf-8"))
    total = int(subprocess.run(
        ["gh", "api", f"repos/{REPO}", "--jq", ".stargazers_count"],
        stdout=subprocess.PIPE, text=True, check=True).stdout.strip())

    data["cumulative"][date.today().isoformat()] = total
    data["cumulative"] = dict(sorted(data["cumulative"].items()))
    HISTORY.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return {date.fromisoformat(d): v for d, v in data["cumulative"].items()}


def pick_y_scale(total: int):
    """按当前星数自适应挑选 4–6 条清爽刻度线，避免高星数时横线过密。"""
    raw_step = max(total / 5.0, 50)
    nice_steps = [50, 100, 200, 250, 500, 1000, 2000, 2500, 5000, 10000]
    step = next((s for s in nice_steps if s >= raw_step), 10000)
    ymax = math.ceil(total * 1.08 / step) * step
    return ymax, step


def render_svg(cum_at: dict, today: date, theme: str) -> str:
    t = THEMES[theme]
    total = cum_at[max(cum_at)]
    span = max((today - OPEN_DATE).days, 1)
    ymax, step = pick_y_scale(total)

    def xs(d):
        return X0 + (X1 - X0) * (d - OPEN_DATE).days / span

    def ys(v):
        return Y0 - PLOT_H * v / ymax

    points = [(OPEN_DATE, 0)] + sorted((d, v) for d, v in cum_at.items() if d > OPEN_DATE)
    line = "M" + " L".join(f"{xs(d):.1f} {ys(v):.1f}" for d, v in points)
    end_x, end_y = xs(points[-1][0]), ys(points[-1][1])

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="440" viewBox="0 0 1200 440" role="img" '
        f'aria-label="说人话 star 增长曲线：开源 {span} 天，{total:,} stars，截至 {today}">',
        f'<text x="0" y="62" font-family="{SERIF}" font-size="68" font-weight="900" fill="{t["ink"]}">{total:,}'
        f'<tspan dx="16" font-family="{SANS}" font-size="26" font-weight="400" fill="{t["mute"]}">'
        f'stars，开源第 {span} 天</tspan></text>',
        f'<g font-family="{SANS}" font-size="22" fill="{t["mute"]}">',
    ]
    for v in range(0, ymax + 1, step):
        y = ys(v)
        out.append(f'<path d="M{X0} {y:.1f}H{X1}" stroke="{t["grid"]}" stroke-width="1.5"/>')
        out.append(f'<text x="{X0 - 14}" y="{y + 8:.1f}" text-anchor="end">{v:,}</text>')
    year, m = OPEN_DATE.year, OPEN_DATE.month
    n = 0
    while True:
        year, m = (year + 1, 1) if m == 12 else (year, m + 1)
        tick = date(year, m, 1)
        if tick > today:
            break
        # 开源久了月份会变密，隔月或隔季标
        if n % max(1, math.ceil(span / 300)) == 0 and X1 - xs(tick) > 24:
            out.append(f'<text x="{xs(tick):.1f}" y="370" text-anchor="middle">{m}月</text>')
        n += 1
    out.append("</g>")
    out.append(f'<path d="{line} L{end_x:.1f} {Y0} L{X0} {Y0}Z" fill="{t["line"]}" fill-opacity="{t["area"]}"/>')
    out.append(f'<path d="{line}" fill="none" stroke="{t["line"]}" stroke-width="5" stroke-linejoin="round"/>')
    for ev_date, label in EVENTS:
        if ev_date > today:
            continue
        cum_v = max((c for d, c in cum_at.items() if d <= ev_date), default=0)
        ex, ey = xs(ev_date), ys(cum_v)
        out.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="8" fill="{t["ring"]}" stroke="{t["line"]}" stroke-width="4"/>')
        out.append(f'<text x="{ex:.1f}" y="{ey - 22:.1f}" text-anchor="end" font-family="{SANS}" font-size="24" '
                   f'fill="{t["ink"]}">{label}</text>')
    out.append("</svg>\n")
    return "\n".join(out)


def main():
    cum_at = load_history()
    today = date.today()
    total = cum_at[max(cum_at)]
    span = (today - OPEN_DATE).days
    ymax, step = pick_y_scale(total)

    for theme_name, cfg in THEMES.items():
        svg = render_svg(cum_at, today, theme_name)
        out = OUT_DIR / cfg["filename"]
        out.write_text(svg, encoding="utf-8")
        print(f"written {out} ({theme_name}) — {total:,} stars, {span} days, ymax {ymax}, step {step}")


if __name__ == "__main__":
    main()
