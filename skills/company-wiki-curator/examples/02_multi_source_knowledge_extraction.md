# Example 02 — Multi-Source Knowledge Extraction

## Scenario

The user authorizes processing three synthetic source artifacts for one company:

- `product_overview_v2.pdf` — product families, technical architecture and target customers.
- `sales_pipeline_2025.xlsx` — customer stages, orders and expected delivery dates.
- `management_update_2025Q4.pdf` — management's description of product roadmap and commercial milestones.

Existing Wiki pages include a product portfolio page (W05), technology platform page (W06) and commercial overview (W08).

## Expected planning

The main agent inspects the Wiki first, then delegates bounded thematic work:

1. Product/technology synthesis targeting W05 and W06.
2. Commercial progress synthesis targeting W08.
3. Cross-page coordination for product-to-customer relationships and roadmap references.

The same source may be read by more than one bounded task if it supports different subjects. The source itself does not become a Wiki page.

## Expected knowledge decisions

| Candidate | Priority | Destination | Treatment |
|---|---|---|---|
| A new product family with materially different delivery mechanism | High | W05 | Update product portfolio; create a product-family page only if it has an independent lifecycle and sufficient evidence. |
| Technical architecture disclosed in the product overview | High | W06 | Update existing technology page with exact source support. |
| Customer has moved from trial to signed order | Critical or High depending on materiality | W08 | Add dated commercial-stage event; do not infer revenue recognition or cash receipt. |
| Management's planned next-year roadmap | High | W14 or W05/W06 according to primary subject | Preserve as a management plan/forecast, not realized capability. |

## Expected synthesis

- Update existing pages rather than create one page per file.
- Use one primary category per page.
- Link product, technology and customer records without duplicating their canonical identities.
- Preserve the difference between trial, signed order, delivery, revenue recognition and collection.
- Preserve roadmap status as plan/forecast, with speaker and statement date where available.
- Cite material claims to source version and exact location.

## Expected proposal package

- Target W05/W06/W08 pages with expected revisions.
- W14 link or update only if the roadmap represents a material strategic plan.
- New structured event for the customer stage transition if the Wiki service supports it.
- Source references, provenance types and unresolved questions.
- No cross-company comparison or investment conclusion.

## Checks

- [ ] Existing pages searched before creation.
- [ ] One source can contribute to several pages.
- [ ] Multiple sources synthesized into one topic.
- [ ] No page created per source.
- [ ] Management plans are not represented as actual results.
- [ ] Customer stage is not conflated with revenue or cash collection.
- [ ] All material statements have exact citations.

## Evidence presentation check (synthetic)

For two distinct supports from one document, retain two citation keys and two specific briefs; do not collapse them into one filename row. Example brief: “Supports the disclosed launch date of product A”; a later roadmap claim needs its own dated-plan brief and precise support. Use the task taxonomy directory_name, such as `W05-产品、服务与商业模式`, with primary_category W05. Submit `[cite:key]` in prose and exact citation fields plus brief; the service resolves the filename and produces the numbered four-column table. Verify the saved table and source navigation through the actual receipt, not a hand-drawn example table. These are synthetic expectations, not evidence of a real model run.
