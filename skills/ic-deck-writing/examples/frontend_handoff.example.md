# Synthetic example — frontend-slides handoff

```yaml
handoff:
  project_id: exampleco-ic-v1
  spec_version: v1.0
  spec_sha256: "<hash of canonical spec JSON>"
  spec_status: approved
  pagination_design: {version: "Pagination Design v1.0", sha256: "<hash of exact Markdown bytes>"}
  waiver_instruction: null
  language: en
  audience: Investment committee
  density: reading-first
  canvas: 1920x1080 fixed stage; uniform scaling
  viewport_base_css: "copy current installed file verbatim into inline style block"
  no_external_investment_facts: true
  offline_and_confidential: true
  content_lock: "titles, claims, values, units, dates, caveats, attribution and citations"
  slides: "canonical approved slide objects and exact text/data"
  assets: "approved memo-derived assets only"
  output_contract: "one presentation.html; optional assets/ images only"
```

The renderer may change visual design but must not alter investment content or citations. The writing skill must run the mandatory finalizer with the installed `viewport-base.css` and exact approved Pagination Design Document before validation.
