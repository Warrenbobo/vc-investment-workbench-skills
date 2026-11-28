# Content Neutrality Validation

## 1. Required checks

Inspect both the HTML source and its rendered appearance. Text scanning alone cannot detect image-based content or logos.

Verify that the neutral base contains no:

- source company/fund/institution/project names or logos;
- source-case headlines, claims, recommendations, or quotations;
- actual financial/operating data, dates, valuations, or forecasts;
- customer, supplier, partner, competitor, investor, or employee identities;
- factual relationships in diagrams, maps, and architecture graphics;
- source URLs, contact details, QR codes, or proprietary footers;
- case-specific screenshots or photographs.

## 2. Allowed retained information

The neutral base may retain:

- reusable colors, typography, spacing, grid, and visual effects;
- qualifying recurring layout archetypes;
- qualifying recurring abstract decorative motifs;
- generic chart/table/diagram frames without actual data;
- generic placeholders and structural labels.

## 3. Logo rules

The base always uses `[LOGO]`. Source logos must be removed. A logo variant is allowed only after explicit user approval and must be packaged separately. A PPTX candidate is not authorization. PDF logo extraction is not supported.

## 4. Result

Report `CONTENT_NEUTRALITY_PASS` only after source text, asset inspection, metadata, comments, and rendered slides have been checked. If a suspected source identity cannot be confidently classified, remove or neutralize it and record the uncertainty.
