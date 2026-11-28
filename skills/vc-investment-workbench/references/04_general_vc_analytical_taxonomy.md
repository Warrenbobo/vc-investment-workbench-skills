# 04 — General-Purpose VC Analytical Taxonomy

## Architecture rule

The default architecture has 17 stable core dimensions. It is extensible (Step 3 decision Q1=B), not a compulsory checklist. Preserve D01–D17 identifiers and meanings. User-supplied architecture takes precedence. Add an extension dimension only with unique ID (e.g. X01), rationale, independent analytical question, parent domain, scope, hypothesis mapping and applicability statement. Do not force an extension when a section in an existing dimension is sufficient.

## Seven domains and 17 core dimensions

### Domain 01 — Company Foundation and Governance
- **D01 Company Profile and Development**: legal entities and group scope; company history; milestones; business scope; subsidiaries/JVs; historical strategic changes.
- **D02 Ownership and Corporate Governance**: shareholding/cap table; ultimate control; capital history; shareholder rights; board/governance; related-party relationships; equity incentives; ownership/legal structure.
- **D03 Management and Organization**: founders and executives; role coverage; relevant experience; organizational structure; talent; incentives; succession/key-person dependencies; demonstrated execution. Preserve attributed leadership beliefs separately from proof of capability.

### Domain 02 — Products, Technology and Market
- **D04 Products and Services**: portfolio; use cases; customer problem; value proposition; performance/quality; product maturity; roadmap; substitutes; customer adoption requirements.
- **D05 Technology, R&D and Intellectual Property**: technical architecture; technology origin/control; R&D capability; technical validation; maturity; patents/trade secrets/software; IP ownership/licensing; freedom-to-operate issues where evidence permits; technical dependencies.
- **D06 Industry and Market**: industry boundaries; value chain; market sizing and definitions; demand drivers; growth; segmentation; customer budgets; regulation/policy context; industry cycles; timing; market accessibility. Clearly distinguish TAM/SAM/SOM assumptions and avoid unsupported top-down arithmetic.

### Domain 03 — Commercialization and Competition
- **D07 Business Model and Commercialization**: revenue model; pricing; sales/GTM; delivery; gross contribution; unit economics; recurring/transactional mix; scalability; monetization dependencies.
- **D08 Customers, Channels and Commercial Traction**: customer segments; named customers where authorized; qualification; pilots; orders; backlog; shipment/acceptance; revenue/collection; repeat purchase; channel economics; concentration and pipeline quality.
- **D09 Competitive Landscape and Defensibility**: direct competitors; substitutes; incumbent response; relative positioning; differentiation; barriers; switching costs; network/data/scale/regulatory advantages; durability and erosion risks.

### Domain 04 — Operations and Financials
- **D10 Operations and Supply Chain**: production/service capacity; utilization; yield; quality; delivery; suppliers; sourcing concentration; inventory; assets; capex; operating resilience; bottlenecks.
- **D11 Historical Financial Performance**: revenue quality; growth; gross margin; operating expenses; profitability; cash flow; working capital; balance sheet; debt; accounting policies/quality; related-party transactions; reconciliation of management and statutory data.
- **D12 Financial Forecast and Operating Plan**: revenue drivers; capacity/customer assumptions; pricing; margin evolution; headcount/capex; cash needs; forecast consistency; scenarios/sensitivities; milestones. Label actuals, budgets and forecasts distinctly.

### Domain 05 — Legal and Compliance
- **D13 Legal, Regulatory and Compliance**: licenses/permits; regulatory pathways; litigation/disputes; IP/legal exposure; employment/data/privacy/competition/export controls as relevant; tax and government support; remediation. Do not make unsupported legal determinations; identify counsel verification needs.

### Domain 06 — Transaction, Valuation and Exit
- **D14 Financing History and Transaction Structure**: prior rounds; capitalization; current round terms; instrument; pre/post-money; use of proceeds; liquidation preferences/rights; dilution; shareholder agreements; transaction conditions.
- **D15 Valuation Analysis**: known transaction price; method and assumptions; relevant comparables/transactions; metric suitability; multiples; DCF where supportable; sensitivity; round-to-round changes; dilution and downside provisions. N/A when a reliable valuation analysis cannot be performed; explain why.
- **D16 Exit Path and Return Mechanics**: plausible IPO/M&A/secondary/other pathways; market/listing criteria where relevant; strategic buyers; timing and constraints; cap-table dilution; proceeds waterfall; MOIC/IRR scenarios when inputs support them. Distinguish company value growth from investor proceeds. Avoid false precision.

### Domain 07 — Risk and Due Diligence
- **D17 Risks and Due Diligence**: cross-cutting risk register; thesis-breaking conditions; evidence gaps; source conflicts; verification questions; diligence workstreams; owners/priority if supplied; closure evidence. Dimension-specific risks must also remain in their relevant dimension files.

## Applicability and status fields

Keep three independent classifications:
- `applicability`: applicable / not_applicable / undetermined;
- `analysis_status`: not_started / in_progress / completed / blocked;
- `evidence_coverage`: sufficient / partial / insufficient / not_assessed.

Missing information is not N/A. A dimension is N/A only when its analytical question genuinely does not apply; explain why.

## Stage-sensitive depth

Seed: emphasize team, problem, product/technical feasibility, market and early validation; forecasts are assumption-heavy. Series A: add repeatability, GTM, retention/unit economics and early financial quality. Series B/C: emphasize scaling, competitive response, operations and financial performance. Growth: emphasize sustainable growth, profitability, cash generation and capital efficiency. Pre-IPO: emphasize financial quality, governance, compliance, readiness, valuation and exit mechanics. These are depth cues, not fixed weights or mandatory scoring.

## Industry-specific adaptation

The core is general-purpose. Add sector-specific subdimensions only when material (e.g. clinical/regulatory milestones for biotech; utilization/yield for manufacturing; retention/cohort economics for SaaS; content rights for media; underwriting/loss ratios for insurance). Do not impose a fixed hard-tech whitelist. Use extension dimensions only for distinct analytical questions not adequately represented in D01–D17.

## Granularity

Default: one Markdown file per dimension; subdimensions are sections. Split a subdimension into a child file only when it has a distinct material question, its own conclusion and meaningful evidence base. If split, parent file retains its synthesis and links to Wiki pages only through the Obsidian service's declared genuine relations; do not create analysis-to-analysis wikilinks by default.
