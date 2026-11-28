# Synthetic example — appended Markdown visual inventory

The following is what the **end** of a parsed investment memo working file might look like. It is not a factual description of a real company. Every source page is separately accounted for in `visual_asset_manifest.json`, including pages with zero visuals. Source images with logos may be retained as-is when they provide investment evidence; branding is not a reason for exclusion.

```markdown
... [last paragraph of normalized memo]

## Extracted Visual Assets (Agent Inventory)

| Asset ID | PDF page | Type | Description | Visible text/data | Suggested slide/topic | Disposition | Local asset path | Review status / caveat |
|---|---|---|---|---|---|---|
| IMG-001 | 12 | chart | Bar chart of fictional quarterly revenue categories | Q1–Q4 labels | Revenue mix analysis | recreate_from_source | assets/images/img-001.png | reviewed; validate labels against p. 12 table |
| IMG-002 | 23 | diagram | Diagram of fictional delivery process with a company logo | Process labels | Operating model | use_as_is | assets/images/img-002.png | reviewed; preserve original image and logo |
| IMG-003 | 34 | screenshot | Small, illegible screenshot | unreadable | Not yet assigned | not_used | assets/images/img-003.png | unreadable_after_review; request higher resolution; do not infer labels |
```

Record source-page mapping and asset reuse decisions **before** selecting slide visuals. A visual can remain unused; an unavailable chart cannot justify invented numbers.

## Synthetic manifest example

A matching machine-readable manifest should include one page row per source page, including zero-visual pages. See `image_catalog.example.json` for a complete validator-compatible example.
