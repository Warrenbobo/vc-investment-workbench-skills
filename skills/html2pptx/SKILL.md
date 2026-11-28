---
name: html2pptx
description: Use when 将 HTML/WebDeck 幻灯片转为可编辑 PowerPoint PPTX。
---

# HTML2PPTX

将浏览器渲染的 HTML 幻灯片（WebDeck 风格）转换为可编辑的 PowerPoint PPTX。管线三步：

1. `html_dom_to_editable_svg.js`：启动 Chromium，渲染 deck，抽取 DOM/CSS/SVG/ECharts 为可编辑 SVG 图元。
2. `svg_to_pptx`：将 SVG 图元转为 PowerPoint 原生 DrawingML 形状。
3. `html2pptx.py`：包装 CLI，串联前两步并校验生成的 PPTX 结构。

## 前置依赖
- Node.js ≥ 21（脚本使用全局 `WebSocket`）
- Chrome / Chromium（自动探测常见路径，也可 `--chrome` 显式指定）
- Python 依赖 `python-pptx>=1.0.2`

## How to Run
在本 skill 目录（`skills/productivity/html2pptx/`）下运行：

```bash
python scripts/html2pptx.py input.html -o output.pptx
```

Chromium 无法自动发现或启动失败时显式指定：

```bash
python scripts/html2pptx.py input.html -o output.pptx --chrome "C:/Program Files/Google/Chrome/Application/chrome.exe"
```

保留中间 SVG 以便排查（`--chrome-path` 是 `--chrome` 的别名）：

```bash
python scripts/html2pptx.py input.html -o output.pptx --workdir /tmp/html2pptx-debug --keep-workdir
```

## 推荐工作流
1. 确认输入是 HTML 幻灯片（通常含 `.deck-slide` / `.deck-stage` / `.deck-page` 等固定尺寸容器）；普通单页 HTML 会被自动包裹为单张 1280×720 幻灯片。
2. 运行 `scripts/html2pptx.py`。
3. 检查命令摘要：`pictures=0` 为理想的全可编辑输出；`shapes` 数大说明 deck 已转为原生形状/文本。
4. 特定页效果不对时，用 `--keep-workdir` 复跑并检查 `svg_output/NN_slide.svg`。
5. 源 deck 格式异常时读 `references/troubleshooting.md`。

## 输出预期
生成的 PPTX 是可编辑的，非像素级还原。保留项：
- 尽可能保留为可编辑文本框的文本；
- 矩形、直线、圆、路径及多数 SVG 图元转为可编辑形状；
- 统一 CSS 边框的圆角框转为可编辑圆角矩形；
- ECharts 图表（可在 SVG 模式渲染/重建时）转为矢量 SVG 图元；
- 常见 Font Awesome Free solid `<i class="fa-...">` 图标经离线子集转为可编辑 SVG 路径；
- 从幻灯片文本生成演讲者备注。

已知限制：
- 每页内嵌套的完整 HTML 文档可能仍需预处理；
- 长滚动页面布局会被裁剪到 1280×720 视口；
- CSS 伪元素、滤镜、阴影、复杂蒙版、不支持的外部图标字体、高级渐变可能降级；
- 需本地 Chromium/Chrome 与 Node.js。

## 与 Hermes 工作流的衔接
典型用途：将 IC-Deck 交付用的 `presentation.html`（见 `ic-deck-writing` skill）转成可编辑 PPTX，供投资人/投委会二次编辑；与 `html-to-pdf`（导出 PDF）互补。
