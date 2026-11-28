# VC Investment 插件包清单

- 更新时间：2026-11-28
- 插件名：`vc-investment`（Agent Plugins v1.0.0，skills-only）
- 许可：MIT
- 核心投资 skill：10 个
- 包内支撑 skill：2 个
- 已不包含：`mineru-pdf-parser`、`whisper-transcription`（推荐配套 harness），以及 `frontend-slides`、`html2pptx`、`html-to-pdf`、`md-to-docx`、`obsidian-markdown`、`merge-reconciler`（推荐另行搭配的同类 skill，见 `README.md` §4）

## 顶层文件

- `plugin.json`
- `README.md`
- `USER_MANUAL.md`
- `SOUL.md`
- `LICENSE`
- `MANIFEST.md`

## 核心投资 Skill（10）

- `company-wiki-curator` — 26 个文件，188.7 KB
- `csrc-fd-scraper` — 3 个文件，34.9 KB
- `fetch-a-share-abstract-data` — 7 个文件，49.0 KB
- `ic-deck-template-extraction` — 26 个文件，146.7 KB
- `ic-deck-writing` — 46 个文件，315.3 KB
- `media-asset-organizer` — 54 个文件，275.5 KB
- `vc-investment-assessment` — 25 个文件，180.4 KB
- `vc-investment-workbench` — 34 个文件，103.7 KB
- `visual-design-template-extraction` — 27 个文件，128.9 KB
- `yfinance-us-stock-data` — 7 个文件，18.5 KB

## 包内支撑 Skill（2）

- `web-evidence-capture` — 3 个文件，12.0 KB
- `resumable-background-jobs` — 1 个文件，2.6 KB

## 说明

- 所有 skill 平铺于 `skills/` 一级子目录（Agent Plugins v1.0.0 发现规则），原分类（investment/productivity/research/creative/…）不保留在插件内。
- 已排除 `__pycache__`、`.pyc`、`.git`、`node_modules/`、`tests/` 与开发用元数据文件。
- 报告示例为虚构案例，不对应真实项目。
