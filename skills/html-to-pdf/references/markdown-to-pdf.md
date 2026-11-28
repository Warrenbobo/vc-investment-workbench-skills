# Markdown → PDF (python-markdown + headless Chrome)

Recipe for converting a Markdown investment report / memo (e.g. `联合影像_项目投资建议书_文档版_v3.0.md`) to a pixel-faithful A4 PDF when `pandoc` is NOT installed. `python-markdown` (stdlib-friendly, `import markdown`) plus the same headless-Chrome print path handles it.

## Steps

1. Read the `.md`; replace `&emsp;` → full-width space `　` **before** conversion (python-markdown escapes the `&` to `&amp;`, leaving literal `&emsp;` text).
2. `markdown.markdown(md, extensions=["extra", "sane_lists"])` — `extra` brings `tables`; `sane_lists` keeps ordered lists from renumbering.
3. Wrap the HTML in a full document with an inline `<style>` (see CSS below), write it to a temp file **in the same directory as `assets/`** so relative image refs resolve.
4. Print via headless Chrome with `@page` portrait A4 in the injected stylesheet (same `--print-to-pdf` / `--no-pdf-header-footer` command as the HTML path).
5. Verify with pymupdf (page count, per-page char count, embedded-image total), render a suspect page to PNG and eyeball it, then clean up the temp HTML and any check PNGs.

## Chinese report CSS

```css
@page { size: A4; margin: 22mm 18mm 20mm 18mm; }
body { font-family: "Microsoft YaHei","微软雅黑","PingFang SC",sans-serif;
       font-size: 11pt; line-height: 1.8; color: #1a1a1a; }
h1 { font-size: 20pt; color: #0f274f; border-bottom: 3px solid #0f274f; padding-bottom: 10px; }
h2 { font-size: 15pt; color: #0f274f; border-left: 5px solid #e84f25; padding-left: 12px; margin: 28px 0 12px; }
h3 { font-size: 12.5pt; color: #1e386b; }
h4 { font-size: 11.5pt; color: #2d53a0; }
p { text-align: justify; }
table { border-collapse: collapse; width: 100%; font-size: 9pt; page-break-inside: avoid; }
th { background: #0f274f; color: #fff; padding: 7px 8px; border: 1px solid #0f274f; text-align: center; }
td { border: 1px solid #c9c9c9; padding: 6px 8px; vertical-align: top; }
tr:nth-child(even) td { background: #f4f6fa; }
img { max-width: 100%; height: auto; display: block; margin: 14px auto; page-break-inside: avoid; }
blockquote { border-left: 4px solid #e84f25; background: #eef1f6; padding: 10px 16px; color: #333; }
hr { border: none; border-top: 1px solid #d9d9d9; margin: 22px 0; }
strong { color: #0f274f; }
```

Notes: table font must drop to ~9pt or wide tables (7-column financials) overflow the A4 text column; `page-break-inside: avoid` on `table`/`img` keeps figures from splitting mid-graph. Full-width punctuation is already in the source and passes through untouched.
