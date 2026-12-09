# MrGeDiao Profile — Swiss Editorial × Architectural Grid

## 1. Purpose

个人 GitHub 首页，先让人看懂作者是谁、在意什么问题，再看代表作与正在维护的项目。访客在第一屏就能确认：前字节 AI 产品经理，现在自己写 AI 工具，也给中小企业做 AI 落地咨询。

2026-12-09 全面重设计：摒弃旧版「灰框 + 顶条」的仪表盘卡片套路，转向**瑞士极简刊物 × 建筑蓝图**（亮/暗双主题自适应），彻底去除模板感与宣传腔。

## 2. Visual Direction

方向：**瑞士极简刊物 × 建筑蓝图（Swiss Editorial × Architectural Grid）**。

核心特征：
- **去盒化**：不使用外框灰卡片、顶部 4px 装饰彩条、圆角堆砌或阴影；用通栏 1px 细线（Hairline Rules）、留白、字号跨度和建筑制图十字准星（`+`）建立秩序。
- **双主题原生融合**：所有 SVG 均提供 Light / Dark 双版本，画布透明（直接承接 GitHub 亮/暗页面底色），在 `README.md` 中通过 `<picture>` + `prefers-color-scheme` 自动切换，消除暗色模式下的白块割裂感。
- **单一网格轴线**：全页 SVG 统一 `viewBox="0 0 1200 H"`，左右边距 `0`（与 GitHub 内容区通栏对齐）或内收对齐同一套垂直参考线（`x=0 / 32 / 300 / 740 / 1168 / 1200`），自上而下形成建筑立面般的对齐节奏。
- **克制留白与高对比**：大号紧字距标题与极小等宽坐标形成强烈尺度对比；不放花哨彩色技术栈方块图标，不放凑数的通用四步流程图。

## 3. Tokens

### Light Theme（默认，承接 GitHub `#FFFFFF`）

| Token | Value | Role |
| --- | --- | --- |
| `bg` | `transparent` | 画布透明，直融 GitHub 亮色背景 |
| `surface` | `#F5F5F2` | 极少量结构浅灰纸面（仅用于局部信息带/焦点底） |
| `ink` | `#0F1115` | 主标题、核心正文、实线强调 |
| `body` | `#4A505C` | 正文、说明 |
| `muted` | `#858C99` | 索引号、坐标、日期、次级标注 |
| `rule` | `#DCDEE4` | 常规水平/垂直细线 |
| `rule-strong` | `#0F1115` | 刊头与分区主分隔线 |
| `accent` | `#0044CC` | 全页唯一强调色（国际建筑蓝，仅用于关键索引、折线、锚点） |

### Dark Theme（承接 GitHub `#0D1117`）

| Token | Value | Role |
| --- | --- | --- |
| `bg` | `transparent` | 画布透明，直融 GitHub 暗色背景 |
| `surface` | `#161B22` | 极少量暗室结构底面 |
| `ink` | `#F0F2F5` | 主标题、核心正文 |
| `body` | `#9CA3AF` | 正文、说明 |
| `muted` | `#6E7681` | 索引号、坐标、日期、次级标注 |
| `rule` | `#2A313C` | 常规水平/垂直细线 |
| `rule-strong` | `#E6EDF3` | 刊头与分区主分隔线 |
| `accent` | `#4D8BFF` | 暗底高对比钴蓝 |

严禁引入第二强调色。

## 4. Typography

- Sans：`-apple-system, BlinkMacSystemFont, 'SF Pro Display', 'PingFang SC', 'Hiragino Sans GB', 'Segoe UI', sans-serif`
- Mono：`ui-monospace, 'SF Mono', 'JetBrains Mono', 'Menlo', monospace`
- 刊头姓名：sans 76px / 700，字距 `-2.5px`
- 大号数据 / 索引号：mono 44–56px / 600–700，紧字距
- 分区标题 / 项目名：sans 22–26px / 700
- 正文：sans 15–17px / 400–500（缩放至 GitHub 约 896px 内容宽时仍清晰易读）
- 元数据 / 字段名 / 坐标：mono 12–13px / 500，字距 `0.8–1.2px`
- SVG 不对 CJK 自动换行；写入前按字号与字数估算宽度，并在 Chrome 实际渲染后检查每列右边界。

## 5. Modules

1. **`banner-top.svg` / `banner-top-dark.svg`**（1200×290）：刊头首屏。顶部细标尺 + 编号，左侧超大号 `MrGeDiao` 与一句中文定位，右侧无框建筑规格表（身份 / 当前重心 / 联系方式），底部通栏粗细双线收口。
2. **`card-shuorenhua.svg` / `card-shuorenhua-dark.svg`**（1200×310）：代表作「说人话」规格表。顶部 `01` 序号 + 项目名 + 核心实证指标，下方三栏细线网格交代问题、做法与验证。
3. **`star-growth.svg` / `star-growth-dark.svg`**（1200×340）：由 `scripts/gen-star-growth.py` 自动生成。无外框通栏精密折线图，自适应 Y 轴步长（避免高星数时网格过密），标注关键发版节点。
4. **`lab-notes.svg` / `lab-notes-dark.svg`**（1200×440）：其余四个活跃项目（`santi`、`zhenhuo`、`realzoeus`、`paper-reading-zh`）的瑞士索引表，四列（项目 / 状态 / 做法 / 边界），以 1px 横线分隔。
5. **`consulting.svg` / `consulting-dark.svg`**（1200×210）：企业 AI 落地咨询三栏文字版面（看流程 / 挑单点 / 带上手），无装饰图标盒子，直白交代做法。

## 6. Motion & QA

- 全页静态，无 SMIL 动画，无阴影，无渐变，无圆角卡片。
- 视觉改动必须同时渲染 **Light（白底）** 与 **Dark（`#0D1117` 底）** 整页预览，以 GitHub 实际约 896px 内容宽检查：对比度、列宽溢出、中英混排对齐、数据准确性。

## 7. Avoid

- 灰框套娃卡片、顶部 4px 彩色横杠、圆角气泡、投影、玻璃态
- 彩色技术栈小图标堆、凑数的通用流程四宫格
- 宣传腔、空口号、未核验的数字、AI 自我吹捧
