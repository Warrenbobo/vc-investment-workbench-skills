# 03 — Taxonomy and Extensions

## 1. Authority and invariants

This reference operationalizes the supplied `WIKI_TAXONOMY.md` (taxonomy version 1.0.0). It is the sole classification authority for the default top-level categories. The stable IDs and meanings of W01–W14 must not be deleted, replaced, merged, redefined or impersonated by project extensions. Display language may change; IDs and definitions remain stable.

The taxonomy defines knowledge organization and canonical first-level directory names, not a report template, database schema or fixed child-directory layout.

Physical roots use the task taxonomy `directory_name`, derived from the stable core ID and canonical Chinese title. For example, W12 maps to `W12-税务与政府支持`; body language does not translate or abbreviate the root. Child directories use readable business names without repeating W IDs. Do not create empty category trees, accept bare-number roots, or migrate old projects as part of curation.

### Mandatory invariants

1. Exactly one `primary_category_id` per page.
2. Secondary discovery uses tags, links and search; it does not create duplicate authoritative copies.
3. A source can contribute to multiple topics; a topic page can synthesize multiple sources.
4. Pages represent persistent business subjects, objects or questions—not source files, source pages, parsing chunks or reporting periods by default.
5. Each confirmed entity has one canonical identity profile. Customer, supplier, shareholder and other roles are relationships, not duplicate identities.
6. A matching name alone never establishes entity identity.
7. Each project records applicability for all 14 categories: `applicable`, `undetermined` or `not_applicable`. `not_applicable` requires evidence and rationale.
8. For an `applicable` category, record coverage separately as `not_started`, `insufficient` or `populated`. These are not review states. `populated` does not mean complete or validated.
9. No empty category tree or blank Markdown page is required. Missing sources, no mention and unreadability do not mean not applicable or non-existent.
10. Any depth of business subdirectory may be used where supported. Directory location does not change category, page identity, entity identity or review status.

## 2. Default first-level categories

The following descriptions preserve the taxonomy's definitions, page guidance, typical sources and presentation rules.

### W01 — Entities and group structure / 主体与集团结构

- **Definition:** Legal identity, basic registration information, group composition and entity roles of the target company and related organizations. Capital changes and ownership rights belong to W02.
- **Page guidance:** One group overview; one page for each entity with substantive information that requires ongoing reference. Do not create a blank profile merely because a customer name appears once.
- **Typical sources:** Business licenses, articles of association, registry records, group charts, outbound investments and counterparty identity materials.
- **Presentation:** Names/aliases, registration number, legal representative, registration and operating status with as-of date, and group relationships. Registered capital and shareholder table must reference W02's current canonical record; do not maintain a second value set here.

### W02 — Ownership and capital / 股权、资本沿革与股东权利

- **Definition:** Capital, contributions, current ownership, control, historical changes and attached shareholder rights/restrictions.
- **Page guidance:** Current ownership structure and ownership history; add a separate shareholder-rights page for special terms. Split by entity when multiple entities have independent capital histories; complex restructurings or rounds may have event pages.
- **Typical sources:** Registry files, shareholder registers, capital verification/contribution evidence, transfer/capital-increase agreements, financing documents, concert-party/nominee arrangements, pledge and freeze documents.
- **Presentation:** Distinguish registered and paid-in capital; state the as-of date and ownership denominator; compare before/after each event; distinguish signing, payment, effectiveness and registration. Historical endpoint and current table must agree or preserve the discrepancy and last supported version.

### W03 — Governance and related parties / 治理与关联关系

- **Definition:** Governance bodies, decision/authorization mechanisms, related-party relationships and conflict-of-interest arrangements.
- **Page guidance:** Governance overview and related-party page; material governance arrangements or competition matters may have separate pages.
- **Typical sources:** Articles, board/shareholder resolutions, appointment and authorization policies, related-party lists, disclosed family/part-time roles and conflict-management documents.
- **Presentation:** Bodies and authority, appointment/removal timeline, related-party paths and basis for identification. Transaction details remain in the relevant business category (sales, procurement, loans, etc.); summarize through links or filters.

### W04 — People and employment / 团队、组织与用工

- **Definition:** People capabilities, organizational responsibilities, personnel changes, employment and incentive arrangements.
- **Page guidance:** Organization overview; individual pages for material founders, executives and key technical personnel; add employment, compensation or incentive topics according to complexity. Do not create a page for every employee.
- **Typical sources:** CVs, organization charts, staff lists, employment/confidentiality/non-compete agreements, compensation and incentive policies, social-security/housing-fund and dispatch records.
- **Presentation:** Disclosed career history, responsibilities and changes, workforce structure, contract/contribution status and incentive terms. Equity dilution and capital records link to W02.
- **Leadership-perspective link:** Use the person's W04 canonical profile as the identity anchor. Their technology views link to W06; market views to W07; company blueprint and strategic views to W14. Do not create a default W15.

### W05 — Products and business model / 产品、服务与商业模式

- **Definition:** Products/services sold, problems addressed, delivery, pricing and payment model.
- **Page guidance:** Product portfolio overview; one page per materially different product/service family. Split variants only when customer, delivery or technology mechanisms differ materially.
- **Typical sources:** Product manuals, business plans, technical specifications, demonstrations, quotations, sales and service contracts.
- **Presentation:** Use, target users, maturity, delivery/billing process, product differences and source-disclosed performance. Link technology, market and customer pages. Do not present marketing claims as verified advantages.

### W06 — Technology, R&D and IP / 技术、研发与知识产权

- **Definition:** Technical capabilities, R&D activities, outputs and rights to own or use those outputs.
- **Page guidance:** R&D/technology overview and IP portfolio page; split by important platform, R&D project or IP type. Normally do not create one Markdown page per patent.
- **Typical sources:** Patent/software-copyright/trademark registers and certificates, legal-status records, R&D lists, test reports, transfer/licence/contract R&D agreements and inventor documents.
- **Presentation:** Map technology to products, R&D milestones, ownership/licence boundaries; show patent counts and distributions by type/theme/legal status and link the cleaned complete register. State declaration date, scope, deduplication key and whether counts mean applications, grants or patent families. Keep model-generated thematic classification separate from registry classification.
- **Leadership-perspective link:** Preserve attributable founder/co-founder/CEO beliefs and predictions about technology evolution, with date, assumptions and forecast horizon where available.

### W07 — Markets and competition / 市场、行业与竞争

- **Definition:** External market boundaries, demand, industry structure and competitive/substitute options.
- **Page guidance:** Market map; one page per materially different target segment; add a market competition page when evidence is sufficient. Important competitor identity links to W01.
- **Typical sources:** Industry reports, statistics, business plans, tenders, competitor disclosures, customer interviews and comparative tests.
- **Presentation:** Geographic/demand/value-chain boundaries, market size and methodology, drivers of change, access requirements and competition; distinguish current entry from planned entry, and management statements from external evidence.
- **Leadership-perspective link:** Preserve management's market-evolution beliefs and forecasts as attributed perspectives, not market facts.
- **Indirect-evidence pointer:** When no direct market/competition source exists, the W07 page records an "Indirect evidence pointer" section listing market-structure or competitive signals found in other categories' sources — e.g. a competitor appearing in a W08 customer list, or W09 supplier concentration reflecting upstream structure. Each entry records: the signal, the originating category, the canonical evidence location, and an open question. Indirect evidence does not change W07's `applicability`/`coverage` from `undetermined`; the canonical fact stays in its home category and W07 links rather than duplicates it. Co-appearance in a customer/supplier list is not proof of a competitive relationship — mark the relationship nature as "to verify".

### W08 — Customers and traction / 客户、渠道与商业进展

- **Definition:** Actual/potential demand, customer and channel relationships, orders and commercial conversion progress.
- **Page guidance:** Commercial overview; customer/channel portfolio pages by materially different market; important customers or complex relationships may have separate pages linked to W01 identity.
- **Typical sources:** Customer lists, sales ledgers, contracts/orders, qualification evidence, acceptance/reconciliation, CRM and collection records.
- **Presentation:** Customer mix, transaction stages, concentration, terms, channels and order progress. Distinguish qualification, trial, signing, delivery, revenue recognition and cash collection. Accounting recognition and gross/net reconciliation belong to W10.

### W09 — Operations and physical assets / 运营、供应链与实物资产

- **Definition:** Actual delivery capability, production/service processes, supplier dependencies, premises, equipment and asset-use arrangements.
- **Page guidance:** Operations overview; separate major sites, supply systems and production/delivery platforms; add supplier or asset portfolio pages when needed.
- **Typical sources:** Procurement contracts/registers, capacity/output, inventory, equipment lists, property rights, leases, construction, quality and insurance records.
- **Presentation:** Process, capacity/output, key suppliers, asset ownership/use rights, project progress, insurance and operating constraints. IP belongs to W06; borrowing and finance-lease obligations belong to W11.

### W10 — Historical financials / 历史财务与会计口径

- **Definition:** Actual historical financial performance, financial position, cash flow, accounting policies and reconciliations.
- **Page guidance:** Financial overview; add accounting-policy, revenue/profit, working-capital and cash-flow pages according to importance. Split by independent reporting scope; do not create a page mechanically for each year.
- **Typical sources:** Audit reports, financial statements and notes, consolidation workpapers, trial balances, ledgers, aging, bank reconciliations and stocktakes.
- **Presentation:** Multi-period comparable summaries linked to cleaned full statements/schedules; distinguish consolidated/standalone, audit scope, original/restated figures. Product/customer descriptions link to W05/W08; financial recognition and gross/net reconciliation belong here.

### W11 — Debt and guarantees / 债务、融资义务与担保

- **Definition:** Borrowings, financing arrangements, credit facilities, guarantees, collateral and related contingent financial obligations.
- **Page guidance:** Debt/guarantee overview; separate material or complex instruments, facilities or guarantees.
- **Typical sources:** Loans and shareholder loans, credit facilities, finance leases, guarantees, mortgages/pledges, credit reports and repayment schedules.
- **Presentation:** Principal, balance, term, interest, repayment/commitment terms, guarantee chain and default. Separate company obligations from shareholder/controller personal exposure. Ordinary trade payables belong to W10.

### W12 — Tax and government support / 税务与政府支持

- **Definition:** Tax types/rates, filing/payment, clearance obligations, tax incentives and fiscal subsidies.
- **Page guidance:** One continuing tax page for each taxpayer/jurisdiction with material differences; a government-support page when applicable. Add reporting periods to the same page; do not create a page per form.
- **Typical sources:** Tax returns, annual tax reconciliation, payment evidence, incentive approvals, subsidy agreements/details and receipt evidence.
- **Presentation:** Periodic tax base/payable/paid/outstanding summary, incentive conditions, subsidy use and obligations; link financial reconciliation differences. Penalty cases belong to W13 and are linked from the tax page.

### W13 — Compliance and disputes / 合规、争议与整改

- **Definition:** Operating licences, compliance obligations, incidents, litigation/arbitration, administrative enforcement and remediation.
- **Page guidance:** Compliance overview; create environmental/safety, product regulation, data privacy, export or other domain pages as the business requires; material cases/remediation may have separate pages.
- **Typical sources:** Licences/qualifications, inspections/tests, environmental approvals/emissions, accidents, litigation/arbitration, penalties and remediation documents.
- **Presentation:** Applicable requirements, licence scope/expiry, event timeline, disclosed responsibility/amount, handling and open actions. Separate a source's legal position from an adjudicated outcome; the agent must not infer legal conclusions.

### W14 — Strategy and forecasts / 战略、预测与拟议交易

- **Definition:** Future objectives, assumptions, budgets/forecasts, expansion plans, proposed financing/exit transactions and valuation bases stated by sources.
- **Page guidance:** Strategy overview; separate material plans, transactions or materially different forecast scenarios/versions; preserve superseded versions.
- **Typical sources:** Business plans, budgets/forecast models, feasibility studies, proposed investment documents, use of proceeds, valuation and IPO-preparation materials.
- **Presentation:** Objectives, assumptions, scenarios, milestones, funding and dependencies; link actual performance to W10. Valuation records only the source-stated basis and is not an investment recommendation. Completed transactions are recorded in W02/W11 as appropriate, while original plan history is retained.
- **Leadership-perspective link:** Preserve a founder/co-founder/CEO's company blueprint and strategic beliefs with attribution and time context; distinguish the speaker's aspiration from approved company plan or realized outcome.

## 3. Classification decision procedure

For each page or knowledge candidate:

1. Identify the enduring business question/object and relevant legal or operating entity.
2. Determine the primary subject of the page, not merely the source's document type.
3. Select one primary W01–W14 category using the definitions and boundary rules above.
4. Check whether an existing page already covers the same subject, entity, period series and lifecycle.
5. Use links/tags for secondary relevance. Do not duplicate canonical facts.
6. If no core category fits, determine whether a project-scoped extension is justified under Section 4.
7. Record applicability and coverage separately at the project/category level.

When a page contains multiple themes, split only if the themes have independent business questions, entities, lifecycles or materially different scopes. Otherwise retain one primary category and link related categories.

## 4. Project-scoped extensions

### 4.1 Permitted extensions

Distinguish navigation grouping from semantic extension. A directory that groups already-defined topics does not by itself require an extension record. A new business definition, inclusion/exclusion boundary, page type or field still requires the complete definition below, even if introduced through a directory name.

Within W01–W14, an authorized Wiki task may add business subtopics, page types, subdirectories, relationship types or additional fields. It may not replace or redefine a default top-level category.

Before proposing an extension, search existing pages, aliases, fields and extension definitions. A new source, a high page count, a reporting month or repeated documents alone is not sufficient reason.

An extension is justified only when it serves an independent business question, object, lifecycle or maintenance need and has a stable home under a core category.

### 4.2 Required extension definition

Record all of the following before activating an extension:

- Project-scoped `extension_id`.
- Name and aliases.
- Definition and `parent_core_category_id`.
- Applicability conditions and business question.
- Page granularity and split conditions.
- Required fields, units and calculation definitions.
- Inclusion/exclusion boundaries.
- Expected source types.
- Relationships to other pages/records.
- Version and creation rationale.
- Reuse check against existing definitions.

Common fields cannot be overwritten by extension fields. Custom metrics retain a namespace, formula and definition; do not reuse a shared metric name for a different definition. A relationship's existence does not prove verification, causation or entity identity.

### 4.3 Extension lifecycle

- A local extension may be registered and used within an authorized Wiki task.
- It does not expand source, model-destination, permission or budget authorization.
- Promoting a local extension into a cross-company default requires an explicit product change and versioning.
- Taxonomy version upgrades require a mapping and difference report. Never silently rewrite existing categories or review records.

## 5. Page split, merge and directory changes

### 5.1 Choose content placement before directory depth

Use the shallowest sufficient structure, not a fixed maximum depth. Inspect the authorized Wiki map and relevant pages first. If visibility is incomplete, report that limit rather than claiming a complete reuse check.

Consider these options in order, stopping when the business need is met:

1. Update an existing page for the same enduring question/object and period series.
2. Add a section when the new information still serves that page's question.
3. Create an independent page only for an independent question, object, lifecycle or materially different scope. Length alone is a signal to assess splitting, not a reason to fragment a coherent topic.
4. Place that page in an existing suitable directory, including directly under its core category.
5. Add a directory only when grouping actual existing or currently proposed pages improves navigation or maintenance. Do not pre-build speculative future trees.

### 5.2 Explain each new grouping

For a new directory or additional level, give a concise business explanation covering:

- **Grouping:** What stable business distinction does it express?
- **Members:** Which existing or currently proposed pages belong there?
- **Benefit:** Why are an existing directory, page section or cross-link insufficient?

These are auditable decision outcomes, not private reasoning. Use an available task/proposal explanation channel. Do not invent fields in a strict tool schema or insert operational rationale into company knowledge, citations or factual limitations. If the harness cannot convey or retain the explanation, disclose that limitation and do not claim that the parent reviewed or persisted it. Prefer a sufficient existing placement when a new grouping cannot be justified.

A navigation directory is not automatically a taxonomy extension; apply §4 when business semantics change. Neither directory depth nor a page-count threshold determines the decision.

### 5.3 Review signals, not automatic prohibitions

Reconsider consecutive single-child directories, labels repeating the parent category, trees based on source filenames/months/processing or review states, and history/archive directories used merely to store page revisions. Collapse unnecessary proposed levels where this preserves meaning. Do not mechanically flatten an existing tree or reject a justified deep structure.

Dates or historical events can distinguish genuine business scopes; a material transaction with an independent lifecycle may have its own page/group. That differs from automatically creating a folder for every month or superseded revision.

For a single continuing tax topic, `W12-税务与政府支持/tax-overview.md` or an existing `W12-税务与政府支持/tax/tax-overview.md` may suffice. A group with distinct taxpayers and multiple independently maintained topics per taxpayer may benefit from `W12-税务与政府支持/<taxpayer>/<topic>.md`. These illustrate decisions, not mandatory names or templates. The synthetic `W12-税务与政府支持/主体/税务/申报/历史/归档/` chain exercises technical depth and is not a business organization example to reproduce.

### 5.4 Preserve incremental stability

Preserve useful human organization. Propose moves only when relevant to the authorized task and their benefit outweighs navigation disruption; do not opportunistically reorganize the whole Wiki. Compare proposed sibling groupings across workers to avoid synonyms or duplicate homes. Cross-cutting discovery uses links/search rather than extra authoritative copies. Follow these identity and history constraints:

- Split an oversized page only when a sub-object has an independent lifecycle or materially different scope/definition. Preserve old navigation and historical references.
- Propose merging duplicate topics only after checking identity and scope. Never automatically merge same-name entities or erase conflicting evidence.
- A superseded page must retain a resolvable historical/redirect relationship.
- A page has one primary storage location. Cross-category discovery uses links/tags/search.
- Directory nesting may be as deep as business needs and platform limits permit. The path does not define page identity or category.

## 6. Applicability and coverage

Record for every W01–W14 category:

- `applicability`: `applicable` | `undetermined` | `not_applicable`.
- `coverage` when applicable: `not_started` | `insufficient` | `populated`.
- Rationale and evidence for `not_applicable`.

Do not infer `not_applicable` from absent documents, no mention, unreadable files or zero observations. `populated` does not mean complete, verified or approved.

A single source (business plan, customer reconciliation, awards page, etc.) may carry evidence for several categories; cite it in every category it genuinely supports and do not force a single-category tag. Before recording `insufficient`/`undetermined`, reverse-check the evidence types that category should contain against the parsed sources — distinguish a real source gap from a classification omission (evidence parked in another category). Each fact keeps one canonical home; secondary pages link rather than duplicate the canonical record.

Indirect evidence recorded via a pointer (see W07 §2) does not change the home category's `applicability`/`coverage` state; it is a discoverability aid, not a coverage promotion.

## 7. Shared page content requirements

A page should include, where relevant:

- Stable project/page identity and revision.
- Path, title and aliases.
- One primary category.
- Subject entity/entities and scope.
- Applicable period or as-of date.
- Source language and translation status.
- Synthesized body.
- Material structured observations/events.
- Related pages and semantic relationships.
- Service-generated evidence table with readable filenames, specific contribution briefs, precise locations and stable SourceVersion/Artifact identifiers; see reference 04.
- Specific support locations for important claims.
- Missing information, conflicts and limitations.
- Review scope/status and update time.

Omit unsupported optional sections rather than adding boilerplate. Cleaned full registers/statements may be linked; do not create a Markdown page for every row.

## 8. Comparability boundary

The fixed W01–W14 IDs and well-defined metric scopes support consistent knowledge organization and can support a separate cross-company analysis capability. This skill itself does **not** compare different companies. Within one company, it may compare entities, business units, periods, records or statements when the task is knowledge reconciliation and the scopes are made explicit.

If a future analyst skill compares companies, it should compare by stable core category, subject, period, currency/unit, scope and identical metric definition—not by directory name or extension display name. Project-specific custom metrics are not automatically comparable across projects.

## 9. Taxonomy acceptance checks

- T01: Different companies use the same 14 stable first-level IDs; industry extensions add subtopics only.
- T02: Each extension has complete definition, boundaries and version; repeated sources do not create duplicate topics.
- T03: Applicable-but-missing, not applicable and undetermined are distinguishable; no empty directory is not a missing category.
- T04: Same-name different entities are not merged; one entity with multiple roles does not get duplicate identities.
- T05: Move/rename/split preserves stable references/history; cross-category links do not create a second canonical ownership record.
- T06: Preserve stable categories and metric definitions to support future comparability; do not execute cross-company comparison in this skill.
- T07: All 14 categories have definitions, page-creation conditions, typical sources and presentation guidance; category coverage is not proof of production quality.


### Project vault contract

See `references/08_wiki_operations_and_storage.md` §Project vault contract for the Obsidian link / graph-edge / navigation contract.
