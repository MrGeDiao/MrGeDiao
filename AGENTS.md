# AGENTS.md — MrGeDiao/MrGeDiao

GitHub 个人首页仓库：`README.md` + `assets/svg/` 双主题资源（Swiss Editorial × Architectural Grid，支持亮/暗自动切换）。

## 设计系统

- 设计系统单源在 `DESIGN.md`（双主题 tokens、字体、网格轴线、模块与 Avoid 清单）。改视觉前先读 `DESIGN.md`，本文件不重复维护设计值。

## 维护要点

- `assets/svg/star-growth{,-dark}.svg` 由 `.github/workflows/refresh-star-growth.yml` 每日运行 `python3 scripts/gen-star-growth.py`（依赖 `gh` CLI）更新 `data/star-history.json` 并重绘。不要改回拉取 stargazers 列表：`GITHUB_TOKEN` 无跨仓权限，匿名端点也拒绝。
- `README.md` 中所有 SVG 均通过 `<picture>` + `prefers-color-scheme: dark` 引用亮/暗两版，改动时同步维护两套文件。
- `paper-reading-zh` 的 release 徽章若用 prerelease 需带 `include_prereleases`。
- SVG 内 CJK 无自动布局，修改中文文案后核对列宽、换行和 x 坐标；`banner-top`、`card-shuorenhua`、`card-santi`、`star-growth`、`lab-notes` 共用 1200px 水平网格。
- 改完 SVG 后用 Chrome headless 或 `rsvg-convert` 在亮色（`#ffffff`）与暗色（`#0d1117`）下渲染整页预览（约 900px 宽），确认无截断、无重叠且对比度正常。

## 口径与隐私边界

- 身份写「前字节 AI 产品经理」（不写真名、城市、任职时间、职级、业务指标，暂不带求职信号）；联系邮箱：`zcoeus@protonmail.com`。
- 首页项目只列：说人话、santi（两者为代表作）、realzoeus、paper-reading-zh。2026-12-15 本人决定：真活（zhenhuo）与企业 AI 落地咨询不上首页，与简历口径一致；已归档项目与内部/运维仓库也不上首页。
- 说人话的场景样本标注为高拟真合成，不写成「真实样本」。
- `paper-reading-zh` 覆盖平台固定为 Codex、Claude Code、Claude Project、ChatGPT Project（不漏 Claude Project）。
- 私有项目只公开用途、方法、取舍与边界，不公开凭证、主机地址、内部路径或未核验数据。

## 协作约定

- 以仓库所有者名义提交，commit message 用中文、`docs:` 前缀、不加 AI 署名。
- 涉及视觉的改动先出渲染预览给作者确认再 push；纯数据刷新可直接提交。
