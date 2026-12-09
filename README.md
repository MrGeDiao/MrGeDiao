<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/banner-top-dark.svg">
  <img alt="MrGeDiao · 前字节 AI 产品经理，现在自己写 AI 工具，也做企业 AI 落地咨询" src="assets/svg/banner-top.svg" width="100%">
</picture>

Ex-ByteDance AI product manager. Now building my own AI tools and helping small businesses put AI to work.

## 关于我

以前在字节跳动做 AI 产品经理。现在遇到觉得值得解决的问题，自己从需求写到代码、测试和上线维护。

手上的东西大多围着同一个问题转：**怎么知道模型交出来的东西靠不靠得住**——改过的文字有没有丢原意，新模型上真活到底行不行、要花多少钱，几个 agent 分头干活时由谁来验收。平时也在帮中小企业做 AI 落地的培训和咨询。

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

[`说人话`](https://github.com/MrGeDiao/shuorenhua) 是一份中文优先的去 AI 味改稿 skill，起因是我自己受不了 AI 腔。它会先保住事实、数字、条件和作者原本的口气，再删套话和重复铺垫；本来没问题的文字不动。到 `v2.8.0`，除了日常去套话、写平实和只标问题，长文修订模式也支持直接改本地文件，回复里只交改动清单，报编号就能逐字还原。

规则改动前跑回归测试与跨模型对照：123 条主回归（`v2.6.0` 中 58 条正常文本 0 误改、1 条信息丢失）、`v2.8.0` 的规则消融实验与文件修订实测，所有原始记录都在[公开评测目录](https://github.com/MrGeDiao/shuorenhua/tree/main/evals)里。支持 `npx skills add MrGeDiao/shuorenhua` 装进 Claude Code、Codex、Cursor，也可直接贴精简规则进 ChatGPT / Claude 网页端。

<a href="https://github.com/MrGeDiao/shuorenhua/stargazers">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/svg/star-growth-dark.svg">
    <img alt="「说人话」star 增长曲线" src="assets/svg/star-growth.svg" width="100%">
  </picture>
</a>

## 还在做的事

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/lab-notes-dark.svg">
  <img alt="还在做的四个项目：santi、zhenhuo、realzoeus、paper-reading-zh" src="assets/svg/lab-notes.svg" width="100%">
</picture>

前三个仓库暂时私有；开源的 [`paper-reading-zh`](https://github.com/MrGeDiao/paper-reading-zh) 支持 Codex、Claude Code、Claude Project 和 ChatGPT Project。

<p>
  <a href="https://github.com/MrGeDiao/paper-reading-zh/stargazers"><img src="https://img.shields.io/github/stars/MrGeDiao/paper-reading-zh?style=flat-square&label=stars&labelColor=161b22&color=0044cc" alt="paper-reading-zh stars"></a>
  <a href="https://github.com/MrGeDiao/paper-reading-zh/releases"><img src="https://img.shields.io/github/v/release/MrGeDiao/paper-reading-zh?include_prereleases&style=flat-square&label=release&labelColor=161b22&color=4a505c" alt="paper-reading-zh release"></a>
</p>

<details>
<summary>展开看三个私有项目的做法和边界</summary>

### `santi` / 三体

高能力模型贵，亲自读每个文件、写每行代码既费上下文又费额度。`santi` 把「判断」和「干活」拆开：Antigravity 或 Claude Code 只当主控，负责拆任务、写任务卡、读压缩报告和拍板；读代码、写代码和风险审计派给 Codex、DeepSeek Harness、Grok、Agy 和 Claude 顾问并行去跑，按已付费订阅余量和任务成本自动选模型。写入隔离在各自的 git worktree 里，每个 pass 核验真实答复模型，审查方必须来自不同模型家族，最终放行只认实际跑过的验证，agent 之间意见一致不算数。

### `zhenhuo` / 真活

不做综合排行榜，只回答一个问题：新模型发布当天，把真活交给它行不行、多快、多少钱。用纯 Python 标准库跑一套固定任务，覆盖代码实现、代码审查、产品评审、中文改写、材料抽取与计算，以及 6 道真实修 bug 题——直接取自 `santi` 和说人话的真实修复提交，把补丁打回修复前的代码，跑当时补的隐藏回归测试。题目和判分 KEY 不公开，避免被训练集吃进去。

### `realzoeus` / X 编辑台

我 X 账号的编辑台。选题用 Grok 带 X 搜索抓热点并逐条核验链接，原创和长文由多模型并行出底稿、审稿过五关，飞书定时推必回热帖、选题日报和发帖数据；回复编号就能在一分钟内拿到带联网核查的备选回复。所有工具只读 X、只推草稿给我，绝不替我发帖、回帖、点赞、关注或私信。

</details>

## AI 落地咨询

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/svg/consulting-dark.svg">
  <img alt="AI 落地咨询：看流程、挑单点、带上手" src="assets/svg/consulting.svg" width="100%">
</picture>

面向中小企业做 AI 落地的培训与咨询，有合作或交流的想法直接发邮件。

---

[![Email](https://img.shields.io/badge/Email-zcoeus%40protonmail.com-0044CC?style=flat-square&labelColor=161b22&logo=protonmail&logoColor=858c99)](mailto:zcoeus@protonmail.com)
