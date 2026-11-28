# Default IC Deck template location

Place the user-approved default templates at:

- `assets/templates/default_ic_deck_template.md` — 内容结构模板（章节规范、25 页逐页规范、图表 schema）
- `assets/templates/default_visual_template.html` — 视觉模板（色彩体系、字号层级、版式常量、布局原型 VD-* / 逻辑布局原型 VL-*、装饰母题）

The current configured content default is `ic-deck-template-hongjun-1028.md`, a Chinese slide-oriented hard-tech core-chip investment template. Its SHA-256 is recorded in `template_manifest.json`.

The visual default (`default_visual_template.html`) records the source visual style — color system, type scale, layout archetypes and logical layout archetypes. It is a reference for visual rendering, not a factual source about the target company, and its archetypes are optional references rather than mandatory components.

Do not replace either file without updating and reviewing the manifest. Run `python scripts/validate_default_template.py` after any intentional update. Templates are structural guidance, not factual sources about the target company.
