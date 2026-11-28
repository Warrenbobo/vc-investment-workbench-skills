---
name: md-to-docx
description: Use when converting Markdown to .docx (Word) documents.
---

# Markdown to Word (.docx) Skill

Convert Markdown (`.md`) files into professionally formatted Word (`.docx`) documents with embedded PNG/JPG images. Uses **pure JavaScript** via the `docx` and `marked` npm packages — no Pandoc, LibreOffice, or any native binary required.

## How to Convert

```bash
# Install dependencies (one-time, from the scripts folder)
cd skills/md-to-docx/scripts && npm install

# Convert (run from workspace root)
node skills/md-to-docx/scripts/md-to-docx.mjs <input.md> [output.docx]
```

If `output.docx` is omitted, it defaults to `<input-basename>.docx` in the current directory.

## Skill Folder Contents

| File | Purpose |
|------|---------|
| `SKILL.md` | This instruction file |
| `scripts/md-to-docx.mjs` | Node.js Markdown-to-Word converter |
| `scripts/package.json` | Dependencies (`docx`, `marked`) |

## Prerequisites

| Requirement | Version | Notes |
|-------------|---------|-------|
| **Node.js** | 18+ | Required runtime |
| **`docx`** | 9+ | Pure JS Word document generator |
| **`marked`** | 15+ | Markdown parser |

No native binaries. No system-level installs. Works on Windows, macOS, and Linux.

## Features

The converter:

- **Extracts YAML front-matter** — uses `title`, `date`, `version`, `audience` for the title page
- **Generates a title page** — with project name, subtitle, date, version, and audience
- **Generates a table of contents** — built from H1-H3 headings
- **Embeds PNG/JPG images** — resolves `![alt](path)` references relative to the input `.md` file, reads the image, and embeds it inline（alt 不渲染为图注，图注由源文件的图注段落承担）
- **First-line indent** — 段首 `&emsp;&emsp;` 转为 Word 首行缩进 2 字符（`firstLineChars`），不保留字面 `&emsp;`
- **Styled output** — 中文字体（正文宋体、标题微软雅黑，西文 Calibri/Consolas），纯文本统一黑色，隔行着色表格，代码块 Consolas
- **Handles all Markdown elements** — headings, paragraphs, tables, code blocks, lists, images, links, horizontal rules

## Image Embedding

The converter automatically embeds PNG/JPG images referenced in the Markdown:

```markdown
![High-Level Architecture](diagrams/high-level-architecture.drawio.png)
```

The image path is resolved **relative to the input Markdown file**. The image is read, dimensions are extracted from the file header (PNG IHDR / JPEG SOF), and the image is scaled to fit within 6 inches width while preserving aspect ratio.

Image `alt` text is **not** rendered as a caption — captions must come from an explicit caption paragraph in the source Markdown (e.g. `*图 2-1　…*`). If an image file is not found, a placeholder `[Image not found: <path>]` is inserted.

## Front-Matter Format

```yaml
---
title: Project Name — Project Summary
date: 2025-01-15
version: 1.0
audience: Engineering Team, Architects, Stakeholders
---
```

The title is split on `—`、`–` or `·` into main title and subtitle for the title page.
