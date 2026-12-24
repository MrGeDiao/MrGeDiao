# AGENTS.md — MrGeDiao/MrGeDiao

GitHub 个人首页仓库：`README.md` + `assets/svg/` 海报和 star 曲线。

## 设计系统

- 设计系统单源在 `DESIGN.md`（主线、图文分工、版色、字体与不做清单）。改视觉前先读 `DESIGN.md`，本文件不重复维护设计值。

## 维护要点

- `assets/svg/star-growth{,-dark}.svg` 由 `.github/workflows/refresh-star-growth.yml` 每日运行 `python3 scripts/gen-star-growth.py`（依赖 `gh` CLI）更新 `data/star-history.json` 并重绘。不要改回拉取 stargazers 列表：`GITHUB_TOKEN` 无跨仓权限，匿名端点也拒绝。
- 三张海报由 `scripts/gen-posters.py` 本地生成，自带底色，亮暗共用；只有 `star-growth` 分亮/暗两版，通过 `<picture>` 引用。改图改脚本，不手改 SVG。
- 改完按 `DESIGN.md` 的「检查」一节渲染亮色、暗色和手机宽三版，确认无截断、无重叠。

## 口径与隐私边界

- 身份写「前字节 AI 产品经理」（不写真名、城市、任职时间、职级、业务指标，暂不带求职信号）；联系邮箱：`zcoeus@protonmail.com`。
- 首页项目：说人话、santi（两者为代表作）、paper-reading-zh、realzoeus、debian-ops、home-network。2026-12-24 本人决定：运维仓库可以提；真活（zhenhuo）与企业 AI 落地咨询不对外。客户、合伙项目和已归档项目不上首页。
- debian-ops、home-network 只写做法，不写地址、域名、线路、服务商和设备型号。
- 说人话的场景样本标注为高拟真合成，不写成「真实样本」。
- `paper-reading-zh` 覆盖平台固定为 Codex、Claude Code、Claude Project、ChatGPT Project（不漏 Claude Project）。
- 私有项目只公开用途、方法、取舍与边界，不公开凭证、主机地址、内部路径或未核验数据。

## 协作约定

- 以仓库所有者名义提交，commit message 用中文、`docs:` 前缀、不加 AI 署名。
- 涉及视觉的改动先出渲染预览给作者确认再 push；纯数据刷新可直接提交。
