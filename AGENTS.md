# AGENTS.md — MrGeDiao/MrGeDiao

GitHub 个人首页仓库：`README.md` + `assets/svg/` 定制双主题资源。当前视觉系统是 2026-12-09 重设计的「Swiss Editorial × Architectural Grid（瑞士极简刊物 × 建筑蓝图）」，支持 GitHub 亮/暗双主题自动切换。

## 设计系统（改动必须遵守）

设计系统单源在 `DESIGN.md`：双主题 tokens、字体、网格轴线、模块清单和 Avoid 清单都以它为准。改视觉前先读 `DESIGN.md`，本文件不重复维护设计值。

## 页面结构

刊头首屏（身份 + 规格表）→ 英文一行 → 关于我（两段 + 工具链）→ 代表作说人话（规格表 + shields + star 曲线）→ 还在做的四个项目（瑞士索引表 + 私有项目展开细节）→ AI 落地咨询 → Email

## 维护点

- `assets/svg/star-growth.svg` 和 `assets/svg/star-growth-dark.svg` 由 `.github/workflows/refresh-star-growth.yml` 每天 09:23（北京时间）自动重绘，星数有变化才提交（github-actions[bot] 名义），无需任何 secret。逐日累计存在 `data/star-history.json`，脚本每次只读一次 shuorenhua 的 `stargazers_count` 补上当天再同时重绘亮/暗两版 SVG，和 JSON 一起提交。不要改回按 starredAt 拉 stargazers 列表：那个端点 REST 和 GraphQL 都拒绝 Actions 自带的 GITHUB_TOKEN（作用域只覆盖本仓库），匿名也不放行。本地手动刷新同样是 `python3 scripts/gen-star-growth.py`（依赖已登录的 gh CLI）。
- `README.md` 中所有 SVG 都通过 `<picture>` + `prefers-color-scheme: dark` 同时引用亮/暗两版，新增或改动 SVG 时必须同步维护亮、暗两套文件。
- shields 徽章实时，无需维护；`paper-reading-zh` 的 release 徽章若使用 prerelease 需带 `include_prereleases`。
- SVG 里 CJK 没有自动布局；修改中文标题或字段后要同步检查列宽、换行和 x 坐标。
- 改完 SVG 必须用 Chrome headless 或 `rsvg-convert` 分别在亮色（`#ffffff`）和暗色（`#0d1117`）背景下渲染整页预览（约 900px 内容宽），确认无文字截断、无重叠、双主题对比度正常。
- `banner-top`、`card-shuorenhua`、`star-growth`、`lab-notes`、`consulting` 共用同一套 1200px 水平网格，改列宽时要一起核对。

## 文案

- 中文为主，过「说人话」标准：具体、直接、有作者判断，不写宣传腔、价值拔高或空总结。
- 第一屏说清作者是谁、做什么、关注哪些问题；代表作说清问题、做法、验证和平台。
- 身份写「前字节 AI 产品经理」（2026-10-26 用户决定公开公司名，与 X 简介一致）：不写真名、城市，暂不带求职信号。
- 说人话的场景样本是高拟真合成，不能写成「真实样本」。
- 首页项目只列说人话、santi、zhenhuo（真活）、realzoeus、paper-reading-zh；已归档的项目（model-forensics、x-pipeline、DreamMem、guoxuqiu 等）不上首页，home-network、debian-ops、OpenClaw 生产仓库、taobeibei-project、ai-relay-station 和咨询项目仓库也不上首页。咨询只写做法，不写城市、客户、价格。
- paper-reading-zh 的覆盖平台固定为 Codex、Claude Code、Claude Project、ChatGPT Project 四个，不能漏 Claude Project。
- 私有项目可以公开用途、实现方法、设计取舍和明确边界；不要公开凭证、主机地址、内部敏感路径或没有核验的数据。
- 除「前字节 AI 产品经理」外，不写任职时间、职级和业务指标等简历级细节；联系邮箱：zcoeus@protonmail.com。

## 协作约定

- 以仓库所有者名义提交，commit message 用中文、`docs:` 前缀、不加 AI 署名。
- 涉及视觉的改动先出渲染预览给作者确认再 push；纯数据刷新可直接提交。
