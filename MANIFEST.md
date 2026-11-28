# VC Investment 插件包清单

- 生成时间：2026-11-28 20:53:16
- 插件名：`vc-investment`（Agent Plugins v1.0.0，skills-only）
- 核心投资 skill：10 个
- 支撑 skill：8 个
- 已排除：`mineru-pdf-parser`、`whisper-transcription`（推荐配套 harness，用户自选）

## 顶层文件

- `plugin.json` — 643.0 B
- `README.md` — 8.3 KB
- `USER_MANUAL.md` — 7.3 KB
- `SOUL.md` — 7.6 KB

## 核心投资 Skill（10）

- `company-wiki-curator` — 26 个文件，188.7 KB
- `csrc-fd-scraper` — 3 个文件，34.9 KB
- `fetch-a-share-abstract-data` — 7 个文件，49.1 KB
- `ic-deck-template-extraction` — 26 个文件，146.7 KB
- `ic-deck-writing` — 46 个文件，315.3 KB
- `media-asset-organizer` — 54 个文件，275.5 KB
- `vc-investment-assessment` — 25 个文件，186.4 KB
- `vc-investment-workbench` — 34 个文件，103.7 KB
- `visual-design-template-extraction` — 27 个文件，128.9 KB
- `yfinance-us-stock-data` — 7 个文件，18.5 KB

## 支撑 Skill（8）

- `html2pptx` — 23 个文件，256.6 KB
- `html-to-pdf` — 2 个文件，6.9 KB
- `resumable-background-jobs` — 1 个文件，2.6 KB
- `obsidian-markdown` — 4 个文件，9.5 KB
- `web-evidence-capture` — 3 个文件，12.0 KB
- `frontend-slides` — 79 个文件，1.7 MB
- `md-to-docx` — 253 个文件，23.4 MB
- `merge-reconciler` — 1 个文件，7.4 KB

## 说明

- 所有 skill 平铺于 `skills/` 一级子目录（Agent Plugins v1.0.0 发现规则），原分类（investment/productivity/research/creative/…）不保留在插件内。
- 已排除 `__pycache__`、`.pyc`、`.git`、`tests/` 与开发用元数据文件。
