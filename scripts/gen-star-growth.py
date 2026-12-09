#!/usr/bin/env python3
"""重绘 assets/svg/star-growth.svg（亮）与 star-growth-dark.svg（暗）：
按 Swiss Editorial × Architectural Grid 设计生成 shuorenhua 的 star 累计增长曲线。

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
    (date(2026, 6, 18), "v1.9 · Eval Harness"),
    (date(2026, 11, 30), "v2.8 · 本地文件修订"),
]

THEMES = {
    "light": {
        "filename": "star-growth.svg",
        "ink": "#0F1115",
        "body": "#4A505C",
        "muted": "#858C99",
        "rule": "#DCDEE4",
        "rule_strong": "#0F1115",
        "grid": "#ECEEF2",
        "accent": "#0044CC",
        "dot_ring": "#FFFFFF",
        "area_opacity": "0.06",
    },
    "dark": {
        "filename": "star-growth-dark.svg",
        "ink": "#F0F2F5",
        "body": "#9CA3AF",
        "muted": "#6E7681",
        "rule": "#2A313C",
        "rule_strong": "#E6EDF3",
        "grid": "#1F2630",
        "accent": "#4D8BFF",
        "dot_ring": "#0D1117",
        "area_opacity": "0.10",
    },
}

X0, X1, Y0, PLOT_H = 64, 1184, 304, 184
SANS = "-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'PingFang SC', 'Hiragino Sans GB', 'Segoe UI', sans-serif"
MONO = "ui-monospace, 'SF Mono', 'JetBrains Mono', 'Menlo', monospace"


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


def render_svg(cum_at, today, theme_name):
    t = THEMES[theme_name]
    span = (today - OPEN_DATE).days
    total = cum_at[max(cum_at)]
    ymax, step = pick_y_scale(total)

    def xs(d):
        return X0 + (d - OPEN_DATE).days / span * (X1 - X0)

    def ys(v):
        return Y0 - v * PLOT_H / ymax

    pts = [(xs(OPEN_DATE), ys(0))] + [(xs(d), ys(cum_at[d])) for d in sorted(cum_at)]
    line = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    area = line + f" L{X1},{Y0} L{X0},{Y0} Z"
    end_x, end_y = pts[-1]

    gridlines, ylabels = [], []
    for v in range(step, ymax + 1, step):
        y = ys(v)
        if y < Y0 - PLOT_H - 2:
            continue
        gridlines.append(
            f'<line x1="{X0}" y1="{y:.1f}" x2="{X1}" y2="{y:.1f}" stroke="{t["grid"]}" stroke-width="1" stroke-dasharray="3 4"/>'
        )
        label = f"{v:,}"
        ylabels.append(f'<text x="{X0 - 12}" y="{y + 4:.1f}">{label}</text>')

    xticks = [f'<text x="{X0}" y="330" text-anchor="start">{OPEN_DATE.month}/{OPEN_DATE.day}</text>']
    m = OPEN_DATE.month % 12 + 1
    year = OPEN_DATE.year + (OPEN_DATE.month == 12)
    while date(year, m, 1) <= today:
        tx = xs(date(year, m, 1))
        if tx - X0 > 72 and X1 - tx > 24:
            xticks.append(f'<text x="{tx:.1f}" y="330">{m}月</text>')
        year, m = (year + 1, 1) if m == 12 else (year, m + 1)

    events_svg = []
    for ev_date, label in EVENTS:
        if ev_date > today:
            continue
        cum_v = max((c for d, c in cum_at.items() if d <= ev_date), default=0)
        ex, ey = xs(ev_date), ys(cum_v)
        # 靠右的标注向左偏移，避免与终点重叠
        anchor = "end"
        tx = ex - 12
        ty = max(ey - 22, 126)
        events_svg.append(
            f'  <line x1="{ex:.1f}" y1="{ey + 5:.1f}" x2="{ex:.1f}" y2="{Y0}" stroke="{t["rule"]}" stroke-width="1" stroke-dasharray="2 4"/>\n'
            f'  <circle cx="{ex:.1f}" cy="{ey:.1f}" r="3.5" fill="{t["ink"]}" stroke="{t["dot_ring"]}" stroke-width="2"/>\n'
            f'  <text x="{tx:.1f}" y="{ty:.1f}" font-family="{SANS}" font-size="13" fill="{t["body"]}" text-anchor="{anchor}">{label}</text>'
        )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="348" viewBox="0 0 1200 348" role="img" aria-label="说人话 star 增长曲线：开源 {span} 天，0 到 {total:,} stars，数据截至 {today}">
  <line x1="0" y1="1" x2="1200" y2="1" stroke="{t["rule"]}" stroke-width="1"/>

  <text x="0" y="28" font-family="{MONO}" font-size="11.5" font-weight="600" letter-spacing="1.2" fill="{t["accent"]}">FIG. 01  /  CUMULATIVE STARGAZERS</text>
  <text x="0" y="60" font-family="{SANS}" font-size="22" font-weight="700" fill="{t["ink"]}">「说人话」star 增长曲线</text>
  <text x="0" y="84" font-family="{MONO}" font-size="13" fill="{t["muted"]}">开源 {span} 天  ·  0 → {total:,}  ·  截至 {today}</text>

  <text x="1200" y="58" font-family="{MONO}" font-size="44" font-weight="700" letter-spacing="-1.5" fill="{t["accent"]}" text-anchor="end">{total:,}</text>
  <text x="1200" y="82" font-family="{MONO}" font-size="11.5" letter-spacing="1.2" fill="{t["muted"]}" text-anchor="end">STARGAZERS</text>

  <line x1="0" y1="98" x2="1200" y2="98" stroke="{t["rule"]}" stroke-width="1"/>

  <g>
    {''.join(gridlines)}
    <line x1="{X0}" y1="{Y0}" x2="{X1}" y2="{Y0}" stroke="{t["rule_strong"]}" stroke-width="1.2"/>
  </g>
  <g font-family="{MONO}" font-size="12" fill="{t["muted"]}" text-anchor="end">
    {''.join(ylabels)}
    <text x="{X0 - 12}" y="{Y0 + 4}">0</text>
  </g>
  <g font-family="{MONO}" font-size="12" fill="{t["muted"]}" text-anchor="middle">
    {''.join(xticks)}
  </g>

  <path d="{area}" fill="{t["accent"]}" fill-opacity="{t["area_opacity"]}"/>
  <path d="{line}" fill="none" stroke="{t["accent"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>

{chr(10).join(events_svg)}

  <circle cx="{end_x:.1f}" cy="{end_y:.1f}" r="4.5" fill="{t["accent"]}" stroke="{t["dot_ring"]}" stroke-width="2"/>
  <line x1="0" y1="347" x2="1200" y2="347" stroke="{t["rule"]}" stroke-width="1"/>
</svg>
'''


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
