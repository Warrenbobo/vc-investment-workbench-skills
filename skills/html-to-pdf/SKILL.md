---
name: html-to-pdf
description: Use when exporting HTML slide decks/reports to PDF.
---

# HTML → PDF export (headless Chrome)

Convert a local HTML file (slide deck, presentation, report) into a pixel-faithful PDF. Use for IC decks (`presentation.html`), `frontend-slides` output, or any HTML the user wants as a PDF. Delivery is via `MEDIA:<abs path>`.

## Procedure

1. **Find where the content/assets actually live.** The HTML references images by relative path (`assets/`, `img/`). Render from a directory where those resolve. If the real content/assets sit in a `_working/` sibling folder, render from THERE, not from a freshly-scaffolded delivery folder whose `assets/` may be empty or stale.

2. **Make a temporary print copy** (never edit the source): copy the HTML to a sibling temp file and inject immediately before `</head>`:
   ```html
   <style>@page{size:1920px 1080px;margin:0;}</style>
   ```
   Match the size to the deck's authored canvas (usually 1920×1080). Chrome maps CSS px → PDF pt at 72/96, so 1920×1080px lands as a `1440×810` pt MediaBox (still 16:9).

3. **Run headless Chrome:**
   ```bash
   "C:/Program Files/Google/Chrome/Application/chrome.exe" \
     --headless=new --disable-gpu --no-pdf-header-footer \
     --virtual-time-budget=20000 --run-all-compositor-stages-before-draw \
     --print-to-pdf="<abs path>/out.pdf" "file:///<percent-encoded-abs-path>/temp.html"
   ```
   Percent-encode non-ASCII (Chinese) path segments in the `file://` URL, or Chrome may open a blank/unrelated page. Use Python's `urllib.parse.quote(path, safe='/:')` to encode reliably — manual percent-encoding of Chinese characters is error-prone.

4. **Verify the PDF before delivering** (see Verification). If the source lacks a print stylesheet, add a minimal one that un-stacks slides into one page each.

5. **Clean up** the temp copy and any verification images; deliver the source-adjacent PDF.

## Pitfalls

- **Reveal/animation CSS leaves content hidden in print → an "empty" PDF.** Slide decks wrap body text and images in a class like `.reveal { opacity:0; transform:translateY(n) }` that JS flips visible only on the active slide. `@media print` usually resets the outer `.slide` visibility but NOT inner reveal nodes, so every page renders with only footer/source text and zero images. Scan the HTML for content under `opacity:0` / `display:none` that reveals via JS, and inject a print override next to the `@page` rule:
   ```css
   @media print{.reveal{opacity:1 !important;transform:none !important;transition:none !important;visibility:visible !important;}}
   ```
   Confirm signal: the PDF jumps from a few KB to multi-MB after the fix (images finally embed).

- **Exit 0 and a small file do not prove content rendered.** `--print-to-pdf` succeeds while producing a near-empty PDF when assets or JS-hidden content fail to draw. Never accept by size alone — run verification.

## Verification (PyMuPDF / fitz)

```python
import pymupdf
d = pymupdf.open(pdf)
for i, pg in enumerate(d):
    t = pg.get_text().strip(); im = len(pg.get_images())
    print(i+1, len(t), im)
```

Accept only when: page count == expected slide count, per-page char count reflects real body text (not just the footer/source/page-number lines), and total embedded images == number of `<img>` references. An "empty" export shows ~0 images and every page collapsed to its footer text. Rendering a suspect page to PNG and eyeballing it is the final confirmation.

## Markdown source (report/memo, not slides)

When the source is a Markdown report (e.g. an IC 投资建议书文档版 `.md`), convert with `python-markdown` first, then print the same headless-Chrome way — no pandoc required.

- **`&emsp;` gets escaped by python-markdown.** `markdown.markdown()` turns `&emsp;` into literal `&amp;emsp;` text. Replace `&emsp;` → full-width space `　` in the source BEFORE conversion so Chinese first-line indents render.
- **Write the temp HTML next to `assets/`.** Markdown image refs are relative (`assets/fig_x.png`); the temp HTML must sit in the same directory so they resolve. Same rule as step 1 for HTML sources.
- **Use a portrait A4 `@page` (`size:A4;margin:22mm 18mm`), not the 1920×1080 slide page.** A memo is a continuous document, not a deck.
- Full conversion script + Chinese-report CSS (navy table headers, zebra rows, full-width punctuation) in `references/markdown-to-pdf.md`.
