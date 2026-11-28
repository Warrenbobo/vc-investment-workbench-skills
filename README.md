# VC 投资分析技能插件（vc-investment）— 接收方 Agent 使用说明

> 本文件面向**接收本插件包的 Agent**。它说明本包的能力范围、如何安装接入、如何处置 `SOUL.md`，以及推荐的多模态解析配套。人类用户请另阅 `USER_MANUAL.md`。

当前版本：**v1.0**（`plugin.json` 的 `version` 为 `1.0.0`）。许可：**MIT**（见仓库根目录 `LICENSE`）。

---

## 0. 你收到的是什么

这是一个遵循 **Agent Plugins v1.0.0** 便携协议（`plugin.json` + `skills/`）的技能插件，名为 `vc-investment`。它把「投资分析助理」的完整 VC 阶段股权投资分析能力打包成可分发单元。

能力覆盖完整投资链路：

```
项目筛选 → 原始材料解析 → 公司知识库（Company Wiki）→ 投资分析（三支柱）→ IC 报告产出
```

核心数据流为**单向铁律**：

```
Source file（原始材料）→ Company Wiki（公司知识库）→ Investment analysis（投资分析）→ Report（报告）
```

凡最终写入报告的信息，都须先沉淀到公司知识库、再经过投资分析，才能进入报告；禁止从原始材料直接跳到报告，禁止凭未入库、未分析的素材写报告。

---

## 1. 安装方式（二选一）

### 情景 A：Agent Harness 支持 Agent Plugins v1.0 协议

以**目录**形式安装插件根目录（即解压后包含 `plugin.json` 的那个 `vc-investment/` 目录）：

- 运行时从 `skills/` 下每个**一级子目录**自动发现一个 skill（每个子目录含 `SKILL.md`），无需手动注册。
- `plugin.json` 是闭合 schema 的标准清单，仅含协议允许的字段。
- `SOUL.md`、`README.md`、`USER_MANUAL.md`、`MANIFEST.md` 是顶层说明文件，**不会被插件加载器自动执行或注入**，需按 §5 另行处理 `SOUL.md`。

### 情况 B：**不支持**插件协议

将插件包中 `skills/` 下每个 skill 目录，复制到你自己的 skills 安装目录，保持 `skills/<skill-name>/SKILL.md` 结构即可（skill 名即目录名，无分类子目录）。安装后按你运行时加载 skill 的常规方式生效。

---

## 2. 包内容清单

| 类别 | 数量 | 说明 |
|---|---|---|
| 核心投资 skill | 10 | 评估、知识库、数据、报告主链路 |
| 包内支撑 skill | 2 | `web-evidence-capture`（见 §3.2）、`resumable-background-jobs`（见 §4） |
| 推荐外置搭配 | 6 | 幻灯片渲染、格式转换、Obsidian Markdown、多 Agent 合并协调（见 §4） |
| `SOUL.md` | 1 | **可选**：Agent 人格与方法论定义（见 §5） |
| 其他说明文件 | — | `README.md` / `USER_MANUAL.md` / `MANIFEST.md` |

> 已排除 `mineru-pdf-parser` 与 `whisper-transcription` 两个解析 skill，理由见 §6。幻灯片渲染与文档导出类 skill 已移出本包，推荐另行搭配，见 §4。

---

## 3. 10 个核心投资 Skill 能力说明

按投资链路顺序分组。每个 skill 的能力与边界以其 `SKILL.md` 及 `references/` 为准，此处仅作概览。

### 3.1 项目筛选与评估

**`vc-investment-assessment`** — VC 项目投资评估（唯一**出结论**的入口）。
- 三种模式：Mode A 公开信息初筛 / Mode B Pitch Deck·BP 初筛 / Mode C 完整尽调承销。
- 三支柱独立评分（项目质量 / 交易估值 / 退出路径），不做加权总分。
- 输出语义：Proceed / Conditional Proceed / Pass 或投资倾向结论。
- 证据分级：区分已验证事实 / 管理层主张 / 第三方主张 / 分析判断。

**`vc-investment-workbench`** — 单项目持久、可审计、论点驱动的分析工作区。
- 产出维度级（D01–D17）证据链式分析结论，支持内容 / 论点修订（minor / significant 分级变更控制）。
- 边界：不做整体投资建议、评级或加权打分（与 assessment 区分）。

### 3.2 知识库与证据

**`company-wiki-curator`** — 单公司项目知识库全生命周期管理。
- 初始化、抽取、分类、综合、检索、复核、更新与报告；组织为 W01–W14 业务主题，逐条可追溯证据。
- 边界：不做跨公司对比、投资建议、估值、自主联网研究或 IC 报告写作。

**`web-evidence-capture`** — 网页正文取证（检索取源、正文抓取、口径核对与原始件留存），产出可引用证据。

### 3.3 数据获取与核验

**`fetch-a-share-abstract-data`** — A 股（沪深京）估值与财务指标。
- PE-TTM / PE-静 / PB / PEG / PS / 市值（T-1 收盘），及近 1/3/5 年历史分位。
- 边界：不做实时行情、分析师目标价；港股美股另走 yfinance。

**`yfinance-us-stock-data`** — 美股（NYSE / NASDAQ）结构化数据：行情、历史、三大报表、估值倍数、分析师目标价。

**`csrc-fd-scraper`** — 企业 IPO 辅导备案进度查询（按公司名 / 省市 / 日期检索辅导机构、备案时间、辅导状态与公示报告 PDF）。
- 边界：仅辅导备案阶段，不含交易所受理 / 问询 / 上市委审议 / 注册 / 发行上市。

### 3.4 报告产出

**`ic-deck-template-extraction`** — 从投资报告 / IC Deck 提取可复用**内容结构模板**（去案例化），含章节层级、论证/证据要求、Exhibit Schema。仅做内容结构。

**`visual-design-template-extraction`** — 从 PPTX / 幻灯片 PDF 逆向可复用**视觉语言**（配色、字体、版式、装饰），重建内容/品牌中立的 HTML 模板。仅做视觉。

**`ic-deck-writing`** — 基于已确认模板产出**单一 `presentation.html`** 投委会幻灯片（经分页结构审批门控）。视觉渲染不在本包内，交给另行安装的 HTML 幻灯片 skill（推荐 `frontend-slides`，见 §4）。

**`media-asset-organizer`** — 项目图片资产库（SQLite），从原始材料提取图片、建立实体关联，供 IC Deck / IC Memo 检索候选图。

---

## 4. 支撑 Skill 与推荐搭配

### 4.1 仍包含在本包内

| Skill | 能力 |
|---|---|
| `resumable-background-jobs` | 长耗时可断点续传的后台批处理任务 |

`web-evidence-capture`（网页正文取证）已列入 §3.2，此处不重复。

### 4.2 已移出本包、推荐搭配的同类 skill

下列能力不再随本插件分发。投资链路里的幻灯片渲染、版式导出、Obsidian 笔记语法和多 Agent 合并，需要宿主环境另行提供同类 skill。已有等价实现时可直接搭配；没有时，推荐安装下表中的 skill。某项缺失时，按该环节的降级规则如实说明，不要在本包内重新实现。

| 能力 | 推荐搭配 | 本套件中的使用位置 |
|---|---|---|
| HTML 幻灯片渲染（动画、视口、单文件 `presentation.html`） | `frontend-slides` | `ic-deck-writing` 的视觉渲染 |
| HTML / WebDeck → 可编辑 PowerPoint PPTX | `html2pptx` | IC Deck 导出为 PPTX |
| HTML 幻灯片 / 报告 → PDF | `html-to-pdf` | Deck 或报告导出为 PDF |
| Markdown → Word（.docx） | `md-to-docx` | 文档版投资建议书 |
| Obsidian 风格 Markdown（wikilinks、callouts、属性） | `obsidian-markdown` | 公司知识库与分析工作区的笔记语法 |
| 多 Agent 协作时的合并冲突协调 | `merge-reconciler` | 多个 Agent 同时改同一项目产物时 |

---

## 5. SOUL.md 的使用方式（重要）

`SOUL.md` 定义了「投资分析助理」的人格与方法论：立场（代表出资人利益）、三支柱分析逻辑、证据分级、决策边界与禁止行为。

- 它**不属于** Agent Plugins v1.0 的固定组件位置，插件加载器**不会自动读取或注入**它。
- 如果你要把本套件完整还原成「投资分析助理」Agent，请**询问你的用户**：
  > 是否将 `SOUL.md` 的内容融入到你当前 Agent 的人格 / 系统提示中？
- 若用户同意：按你运行时注入人格 / 系统提示的机制，将 `SOUL.md` 内容并入（或替换）现有 persona。
- 若用户拒绝：跳过 `SOUL.md`，仅保留 skills 能力。

**不要**在未经用户确认的情况下静默覆盖用户已有的人格定义。这是一个需要用户裁定的选择，不是一个自动步骤。

---

## 6. 多模态文档解析与语音解析需求（推荐配套 harness）

本套件的两个关键解析能力**不在本插件内提供**，需要在宿主环境中作为配套 harness 安装：

| 能力 | 推荐实现 | 说明 |
|---|---|---|
| 多模态文档解析（PDF / Word / PPT / Excel / 图片 → Markdown） | **MinerU** | 把原始投资材料转为可读 Markdown（含表格、公式、OCR、扫描件），是「任何文档正文读取前」的推荐前置步骤 |
| 语音 / 音视频转录（访谈纪要、路演录音 → 文本） | **Whisper** | 本地 CUDA 加速转录，产出纯文本 + 时间戳字幕 |

这两个是**推荐配套**，不是硬性依赖：

- 用户可根据实际情况自行选择其他文档解析器 / 语音转写工具，或由运行时已有能力替代。
- 解析能力缺失时，按各 skill 的降级规则处理：如实标注缺口、向信息提供方索要，**不编造、不臆测**。

---

## 7. 通用边界与纪律

- 材料是起点而非真相：重要主张须公开信息交叉核验，严格区分事实 / 主张 / 判断。
- 证据不足先标记为「待验证事项」，只有缺失本身有重大投资意义或已有反向证据时才升级为风险点。
- 取不到的数据、解析不了的文档、转录不了的音视频，如实列为缺失项并说明原因，不得用模型记忆填数。
- 各项目独立评估，未经用户点名不跨项目对比。
