<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/banner-top-dark.svg">
  <img alt="MrGeDiao · 前字节 AI 产品经理，现在自己写 AI 工具" src="assets/svg/banner-top.svg" width="100%">
</picture>

Ex-ByteDance AI product manager, now building my own agent tools and the evals that keep them honest.

## 关于我

以前在字节跳动做 AI 产品经理。现在遇到觉得值得解决的问题，自己定需求、设计评测、验收结果，代码交给 Claude Code、Codex 这些编程 Agent 写，从需求一路做到上线和维护。

手上的东西大多围着同一个问题转：**怎么知道模型交出来的东西靠不靠得住**——改过的文字有没有丢原意，几个 agent 分头干活时由谁来验收，哪种活该交给哪个模型、要花多少钱。

主力环境：Claude Code · Codex · Antigravity · DeepSeek Harness · Grok CLI · Python / TypeScript / SQLite / PostgreSQL / Docker

## 代表作

<a href="https://github.com/MrGeDiao/shuorenhua">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/svg/card-shuorenhua-dark.svg">
    <img alt="代表作：说人话 / shuorenhua" src="assets/svg/card-shuorenhua.svg" width="100%">
  </picture>
</a>

<p>
  <a href="https://github.com/MrGeDiao/shuorenhua/stargazers"><img src="https://img.shields.io/github/stars/MrGeDiao/shuorenhua?style=flat-square&logo=github&logoColor=858c99&label=stars&labelColor=161b22&color=0044cc" alt="Stars"></a>
  <a href="https://github.com/MrGeDiao/shuorenhua/releases"><img src="https://img.shields.io/github/v/release/MrGeDiao/shuorenhua?style=flat-square&label=release&labelColor=161b22&color=4a505c" alt="Release"></a>
</p>

[`说人话`](https://github.com/MrGeDiao/shuorenhua) 是一份中文优先的去 AI 味 skill，起因是我自己受不了 AI 腔。改稿时先保住事实、数字、条件和作者原本的口气，再删套话和重复铺垫；本来没问题的文字不动。`v3.0.0` 起不用先有稿子：扔几行笔记进去也能起草，笔记里没写的事留 `[待补]`，不替人编。长文修订先交改动清单，拿不准的「猜的」排在最前，一句话就能全撤；产品名、术语这类反复叮嘱的话，可以记进项目里的 `.shuorenhua.md`。

规则怎么改靠测出来：主集 123 条（65 条该改、58 条不该动），`v2.6.0` 时 58 条正常文本 0 误改；`v2.8.0` 做规则消融，删掉一段编辑边界说明后，Claude 在同一道题上连续两次判错，那段说明就留着；`v3.0.0` 第一轮长文盲审对比 2.8 是 20 胜 6 平 3 负，合进新功能后没达到事先定的全部标准，修了一轮、用 Codex 复查 12 题后发版，没重跑完整测试。这些原始记录都在[公开评测目录](https://github.com/MrGeDiao/shuorenhua/tree/main/evals)里。支持 `npx skills add MrGeDiao/shuorenhua` 装进 Claude Code、Codex、Cursor，也可直接贴精简规则进 ChatGPT / Claude 网页端。

<a href="https://github.com/MrGeDiao/shuorenhua/stargazers">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/svg/star-growth-dark.svg">
    <img alt="「说人话」star 增长曲线" src="assets/svg/star-growth.svg" width="100%">
  </picture>
</a>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/card-santi-dark.svg">
  <img alt="代表作：三体 / santi" src="assets/svg/card-santi.svg" width="100%">
</picture>

`三体 / santi` 是我自用的多 Agent 调度 skill，仓库私有。高能力模型贵，亲自读每个文件、写每行代码既费上下文又费额度，所以把「判断」和「干活」拆开：Antigravity 或 Claude Code 当主控，只拆任务、写任务卡、读压缩报告和拍板；读代码、写代码和风险审计派给 Codex、DeepSeek、Grok、Gemini 和 Claude 顾问并行去跑，先花已付费订阅的余量，再用按量计费的模型。

几条硬规矩：每个写代码的任务一个 git worktree；审查方必须和实现方不同模型家族；每个 pass 按执行日志核验实际答复的模型，静默兜底、模型漂移都不算数；agent 之间意见一致不算放行，可复现的测试跑通才合并。v3 重构后用这套流程审三体自己，修了二十多个问题。

派活规则也是测出来的：在自建的实现、修 bug 和审查题上，Codex 和 DeepSeek Flash 正确率接近，但两道耗时较长的实现题 Codex 快 2–4 倍（题量小，只当派活参考）。所以小任务优先给 DeepSeek，Codex 额度留给大任务。

## 其他项目

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/lab-notes-dark.svg">
  <img alt="其他项目：realzoeus、paper-reading-zh" src="assets/svg/lab-notes.svg" width="100%">
</picture>

[`paper-reading-zh`](https://github.com/MrGeDiao/paper-reading-zh) 开源，支持 Codex、Claude Code、Claude Project 和 ChatGPT Project。`realzoeus` 是我 X 账号的编辑台，仓库私有：选题用 Grok 带 X 搜索抓热点并逐条核验链接，飞书定时推必回热帖、选题日报和发帖数据，回复编号就能拿到带联网核查的备选回复。它只读 X、只推草稿给我，帖子由我自己写、自己发。

<p>
  <a href="https://github.com/MrGeDiao/paper-reading-zh/stargazers"><img src="https://img.shields.io/github/stars/MrGeDiao/paper-reading-zh?style=flat-square&label=stars&labelColor=161b22&color=0044cc" alt="paper-reading-zh stars"></a>
  <a href="https://github.com/MrGeDiao/paper-reading-zh/releases"><img src="https://img.shields.io/github/v/release/MrGeDiao/paper-reading-zh?include_prereleases&style=flat-square&label=release&labelColor=161b22&color=4a505c" alt="paper-reading-zh release"></a>
</p>

---

[![Email](https://img.shields.io/badge/Email-zcoeus%40protonmail.com-0044CC?style=flat-square&labelColor=161b22&logo=protonmail&logoColor=858c99)](mailto:zcoeus@protonmail.com)
