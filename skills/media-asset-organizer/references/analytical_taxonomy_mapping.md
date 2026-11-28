# Analytical Taxonomy Mapping

## 1. Authority

Use the supplied `04_general_vc_analytical_taxonomy.md` as the primary classification authority. Preserve all 17 stable dimension identifiers and their meanings. This skill does not replace, merge, redefine or impersonate D01–D17.

The taxonomy is designed to be extensible, but an extension must have a distinct analytical question and an authorized rationale. Do not invent extensions merely because an image is difficult to classify.

## 2. D01–D17 dimensions

| ID | Canonical dimension |
|---|---|
| D01 | Company Profile and Development |
| D02 | Ownership and Corporate Governance |
| D03 | Management and Organization |
| D04 | Products and Services |
| D05 | Technology, R&D and Intellectual Property |
| D06 | Industry and Market |
| D07 | Business Model and Commercialization |
| D08 | Customers, Channels and Commercial Traction |
| D09 | Competitive Landscape and Defensibility |
| D10 | Operations and Supply Chain |
| D11 | Historical Financial Performance |
| D12 | Financial Forecast and Operating Plan |
| D13 | Legal, Regulatory and Compliance |
| D14 | Financing History and Transaction Structure |
| D15 | Valuation Analysis |
| D16 | Exit Path and Return Mechanics |
| D17 | Risks and Due Diligence |

## 3. Classification model

Each canonical image record has:

- `status`: `classified`, `unclassified`, `not_applicable` or `blocked`.
- `primary_dimension_id`: one D01–D17 identifier or `null`.
- `secondary_dimension_ids`: zero or more distinct D01–D17 identifiers.
- `tags`: descriptive discovery terms.
- `rationale`: concise reason for the primary classification.
- `not_applicable_reason`: required when status is `not_applicable`.

Exactly one primary dimension is allowed when status is `classified`. Secondary dimensions do not create additional asset records.

## 4. Primary classification rule

Choose the dimension that best represents the image's principal analytical subject or the enduring question it most directly helps answer.

Examples:

| Image subject | Suggested primary | Possible secondary |
|---|---|---|
| Product architecture diagram | D05 | D04 |
| Wafer fabrication process | D05 | D10, D04 |
| Market sizing chart | D06 | D07 |
| Pricing and revenue model diagram | D07 | D04, D12 |
| Customer concentration chart | D08 | D11, D17 |
| Competitor positioning matrix | D09 | D06 |
| Factory capacity/utilization chart | D10 | D11 |
| Historical income statement chart | D11 | D12 |
| Forecast cash runway chart | D12 | D11 |
| License or regulatory certificate | D13 | D17 |
| Cap table | D02 or D14, depending on whether it depicts current ownership or a financing event | D14 or D02 |
| Valuation comparable chart | D15 | D09, D16 |
| Exit waterfall diagram | D16 | D14, D15 |
| Risk matrix | D17 | Relevant risk-specific dimension |

These are guidance examples, not hard-coded mappings. Use the actual content and context.

## 5. Cross-dimensional relevance

A single image can support multiple analytical dimensions. Record one primary dimension and secondary dimensions for discoverability. Do not duplicate its detailed record under each topic.

For the generated Markdown catalog:

- Place the full record under its primary dimension heading.
- List secondary dimensions in the record.
- Optionally include a compact secondary-dimension cross-reference index.
- Do not create independent canonical copies or separately edited topic catalogs.

## 6. Non-analytical and uncertain assets

Decorative backgrounds, logos, generic illustrations or assets with no investment-analysis subject may be `not_applicable`. State why.

Use `unclassified` when the image appears analytically relevant but the available content/context is insufficient to select a dimension.

Use `blocked` when visual analysis or required context is unavailable. Do not force a classification from filename or OCR alone.

## 7. Taxonomy extensions

Do not create project extensions automatically. If no D01–D17 dimension adequately represents a genuinely distinct analytical question, record the classification as unresolved and propose an extension separately. Any extension proposal must preserve the core taxonomy and include a unique ID, rationale, independent analytical question, parent domain, scope and applicability statement.

## 8. Classification is not validation

A D dimension indicates topic relevance, not factual reliability. Do not infer that an image is accurate, current, official or independently verified because it is classified under a particular dimension.
