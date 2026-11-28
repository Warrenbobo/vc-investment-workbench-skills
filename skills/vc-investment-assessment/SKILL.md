---
name: vc-investment-assessment
description: Use when 评估某项目是否值得投资——公开信息初筛、BP/商业计划书/Pitch Deck 初筛，或完整尽调承销；按项目质量/交易估值/退出路径三支柱独立评分，输出 Proceed/Conditional Proceed/Pass 或投资倾向结论。本 skill 出结论；维度级分析不出结论时走 vc-investment-workbench。
---

# VC Investment Assessment

## 1. Purpose

This skill evaluates whether a venture-capital investment opportunity merits further investment-manager attention and, when sufficient evidence is available, performs full investment underwriting.

The skill has three distinct modes:

- **Mode A — Public Information Screening**
- **Mode B — Initial Pitch Deck / BP Screening**
- **Mode C — Full Investment Underwriting**

The three modes share evidence acquisition and analytical infrastructure, but they have different entrance conditions, depth, output contracts, and decision semantics.

### Core investment question

For screening:

> **Given the information currently available, is this project sufficiently attractive and credible to justify further investment-manager resources?**

For full underwriting:

> **Given the available diligence evidence, does the complete investment case justify an investment recommendation?**

The skill supports investment decisions; it does not automatically authorize capital deployment.

---

## 2. Scope

### 2.1 Industry scope

This is a **general-purpose VC skill**. It is not restricted to the original five hard-tech industries.

The agent must:

1. Identify the primary industry and relevant subsector.
2. Define the product / service, application market, customer segment, and value-chain position.
3. Apply common VC assessment dimensions.
4. Load sector-specific assessment lenses when relevant.
5. Research Chinese and relevant overseas competitors.
6. Use overseas companies as comparables only when economic comparability is established.

The full classification framework is in `references/industry-taxonomy.md`.

### 2.2 Geographic scope

The default investment context is **China-focused**.

This means:

- China is the primary market, regulatory, competitive, and transaction context unless the evidence indicates otherwise.
- Chinese competitors should normally be investigated first.
- Relevant overseas competitors should be included when they materially affect competitive positioning.
- Overseas public companies and transactions may be used as comparables when business economics, operating metrics, accounting period, and valuation basis are sufficiently comparable.
- Currency, market structure, liquidity, geography, and regulatory differences must be disclosed when they affect comparability.

### 2.3 Analytical pillars

All formal investment assessments use three independent pillars:

| Pillar | Core question |
|---|---|
| **Project Quality** | Is the company itself worth investing in? |
| **Transaction Valuation** | Is the current transaction price worth paying? |
| **Exit Path** | Is there a credible and economically reasonable path to exit? |

The pillars are **independent**. Do not create a weighted aggregate score.

---

## 3. Evidence principles

### 3.1 Source roles

| Source | Role |
|---|---|
| Company / management materials | Claim |
| Public information | Verification |
| Third-party research / media / institutional material | Context or corroboration |
| Agent analysis | Investment judgment |

The company material is the starting point, not the truth source.

### 3.2 Four evidence categories

All material conclusions must distinguish:

1. **Verified Fact** — independently verified objective fact.
2. **Management Claim** — statement made by the target company or management.
3. **Third-party Claim** — statement from GP, broker, media, partner, or another third party.
4. **Assessment Judgment** — independent investment interpretation by the agent.

Do not upgrade an unverified claim into a fact.

### 3.3 Public verification rule

Material publicly verifiable claims should normally be independently checked.

Examples:

- Market statistics
- Listed-company financials and valuation
- Regulatory status
- Government lists
- Certifications
- Patents / trademarks
- Customer announcements
- Financing announcements
- Public procurement records
- Publicly disclosed partnerships

Record source, date, claim supported, and confidence.

Information that cannot reasonably be verified publicly must be marked as unverified and converted into a follow-up information requirement.

### 3.4 Evidence confidence

Assess evidence confidence separately from investment attractiveness:

- **High** — decision-critical claims are supported by reliable primary sources or multiple independent sources.
- **Medium** — important claims are partially verified but material private information remains unavailable.
- **Low** — the conclusion depends substantially on management claims, limited public evidence, or unresolved contradictions.

A high-potential project may still have low evidence confidence.

---

## 4. Mode routing

### 4.1 Routing precedence

Apply routing in this order:

1. Explicit user request for a mode or analytical objective.
2. Evidence and material completeness.
3. Existing project state and previous analysis.
4. File names and metadata as supplementary signals.

Do not infer the mode from file count alone.

### 4.2 Mode A — Public Information Screening

**Entrance condition**

- Company/project identity is provided.
- No substantive introductory investment document is provided.
- User asks for public research, company screening, background research, or equivalent.

**Main question**

> Is this company worth learning more about?

**Required work**

- Identity resolution.
- Public business and industry research.
- Competitive positioning.
- Financing / ownership where publicly available.
- Publicly observable commercial progress.
- Main information gaps.

**Output**

A concise public-information screening note.

**Recommendation restriction**

Mode A does **not** issue the formal Proceed / Conditional Proceed / Pass investment-follow-up recommendation.

If the user later supplies a Pitch Deck/BP, route to Mode B.

### 4.3 Mode B — Initial Pitch Deck / BP Screening

**Entrance condition**

A substantive introductory investment document is supplied, such as:

- Pitch Deck
- Business Plan
- Investment teaser
- Company introduction
- Investment summary
- Introductory investment memo

and the user asks whether the project is worth following up, screening, evaluating, or equivalent.

**Main question**

> Is this project sufficiently attractive and credible to justify further investment-manager resources?

**Required work**

1. Parse the supplied material.
2. Extract material company claims.
3. Identify the project and investment stage.
4. Independently research relevant public information.
5. Reconcile company claims with external evidence.
6. Check major red flags.
7. Assess the three pillars independently.
8. Score each applicable pillar 0–10.
9. Identify critical unknowns and follow-up gates.
10. Recommend **Proceed / Conditional Proceed / Pass**.

**Scope boundary**

Mode B is not a compressed Mode C. Do not automatically perform:

- Full financial modelling.
- Exhaustive cap-table reconstruction.
- Detailed dilution modelling.
- Mandatory MOIC/IRR scenario modelling.
- Exhaustive listing eligibility review.
- Full investment thesis underwriting.
- IC-ready full underwriting memorandum.

Perform deeper analysis only when a specific issue is necessary to support the screening conclusion.

### 4.4 Mode C — Full Investment Underwriting

**Entrance condition**

Either:

- The user explicitly requests full underwriting and provides sufficiently comprehensive evidence; or
- Existing project context contains a sufficiently comprehensive diligence package and the user requests a full investment assessment.

**Main question**

> Does the complete evidence support an investment recommendation?

**Required work**

Use the preserved detailed methodology in:

`references/full-underwriting-framework.md`

Mode C retains the existing valuation, dilution, exit, Risk–Reward, Scorecard, and investment-gate capabilities from the source skill.

### 4.5 Ambiguous routing

If the user explicitly requests Mode C but only provides a Pitch Deck/BP:

- Do not pretend that full underwriting has been completed.
- Explain that the evidence is insufficient for the requested depth.
- Ask whether to conduct Mode B now or receive additional materials.

If the user provides a comprehensive diligence package but explicitly asks for an initial screen:

- Execute Mode B.
- Do not silently expand to Mode C.

If the user asks only for a document summary:

- Summarize the document.
- Do not silently trigger investment screening.

### 4.6 Mode transitions

| Transition | Rule |
|---|---|
| A → B | Introductory investment material is supplied and screening is requested |
| B → C | User requests full underwriting and evidence is sufficient |
| B → B | New evidence arrives but user retains screening objective |
| C → B | User explicitly asks for a screening-level reassessment |
| Any mode → revision | Reuse prior project context and revise only affected analysis unless thesis-level revision is requested |

Distinguish:

- **Content revision** — a fact, evidence item, score rationale, or section changes.
- **Investment-thesis revision** — new information changes the underlying investment logic or recommendation.

A thesis-level revision must reassess all dependent conclusions.

Detailed routing and entrance prompts are in `references/mode-routing-and-entry-prompts.md`.

---

## 5. Standard execution workflow

### Mode A

```text
Input identity
→ identity resolution
→ public research
→ industry / competition positioning
→ evidence gaps
→ public-information screening note
```

### Mode B

```text
Input intake
→ document parsing
→ single / multiple project identification
→ identity confirmation
→ investment-stage identification
→ industry / subsector classification
→ screening triage
→ claim register
→ public research
→ evidence reconciliation
→ major risk check
→ three-pillar screening
→ Proceed / Conditional Proceed / Pass
→ follow-up gates
→ Initial Screening Report
→ optional Workbench handoff
```

### Mode C

```text
Input intake
→ document parsing
→ project identification
→ evidence acquisition
→ major risk check
→ three-pillar full underwriting
→ Risk–Reward
→ Scorecard
→ investment decision gates
→ selected full report
→ optional knowledge-base archiving
```

---

## 6. Document and project intake

### 6.1 Document parsing

For PDF / Word / PowerPoint / Excel / image-based project materials:

- Obtain reliable structured content before substantive analysis.
- Preserve page / slide locations where possible.
- Preserve tables, charts, and image references.
- If extraction is incomplete, use the configured visual fallback.
- Do not infer undisclosed information.

See `adapters/document-ingestion-adapter.md`.

### 6.2 Single / multiple project identification

Before identity confirmation, determine whether the materials describe:

- One project.
- Multiple independent projects.
- A project plus background industry material.

Each independent project must be assessed separately. Do not combine evidence across companies.

### 6.3 Identity confirmation

If the formal company identity is ambiguous:

1. Ask for the formal name.
2. If unavailable, extract identifying clues and conduct public identity resolution.
3. Present candidate identities and confidence.
4. Ask for confirmation before relying on a low-confidence identity.

Do not silently choose among plausible legal entities.

### 6.4 Investment-stage identification

Use the following broad stages:

| Stage | Typical characteristics |
|---|---|
| Seed | Prototype / PoC, little or no revenue |
| Series A | Early commercialization and initial revenue |
| Series B-C | Scaling, multiple customers / products |
| Growth | Material revenue, near profitability or profitable |
| Pre-IPO | Mature company with a meaningful IPO / exit thesis |

Stage affects evidence thresholds and Project Quality sub-dimension emphasis. It does not change the three-pillar architecture.

---

## 7. Mode B screening methodology

The detailed Mode B methodology is in `references/initial-screening-framework.md`.

The required phases are:

1. Input intake and parsing.
2. Project identification and classification.
3. BP claim extraction.
4. Research-plan construction.
5. Independent public research.
6. Evidence reconciliation.
7. Major-risk and red-flag assessment.
8. Three-pillar scoring.
9. Screening synthesis.
10. Report and handoff generation.

### 7.1 Claim Register

For material claims, maintain:

| Field | Requirement |
|---|---|
| Claim ID | Unique identifier |
| Original claim | Exact substantive claim in the material |
| Category | Market / Product / Technology / Customer / Financial / Team / Transaction |
| Source location | Document + page / slide |
| Materiality | Critical / High / Normal |
| Public verifiability | Public / Partial / Non-public |
| Verification status | Verified / Partial / Unverified / Contradicted |
| Investment implication | Affected pillar / dimension |

Research effort should be concentrated on claims capable of changing the investment conclusion.

---

## 8. Mode B three-pillar scoring

### 8.1 Scoring

Each applicable pillar receives an independent **0–10 score**.

- Use 0.5-point increments.
- Do not calculate a total or weighted aggregate across pillars.
- `N/A` is not zero.
- A score is not a substitute for evidence.
- Evidence confidence is reported separately.

### 8.2 Scoring anchors

| Score | Meaning |
|---|---|
| 0–2 | Core assumption fails / fundamentally uninvestable on this dimension |
| 3–4 | Materially below the current-stage threshold |
| 5–6 | Significant gaps remain |
| 7 | Meets the reasonable threshold for the current stage |
| 8 | Clearly above ordinary opportunities |
| 9 | Exceptional / scarce advantage |
| 10 | Rare, outstanding opportunity |

### 8.3 Pillar 1 — Project Quality

Evaluate, as applicable:

- Industry and market.
- Product / technology / service.
- Competitive advantage.
- Business model and GTM.
- Team and execution.
- Traction and financial quality.

Use stage- and sector-appropriate lenses.

### 8.4 Pillar 2 — Transaction Valuation

First test applicability:

- Is the current transaction price known or derivable?
- Is there a reliable valuation reference?

If either is not satisfied, return `N/A` with a concrete explanation.

When applicable, use high-level:

- Comparable company multiples.
- Comparable private transactions.
- Current vs previous round pricing.
- Transaction terms.
- Valuation logic.
- Downside protection.

Do not manufacture a valuation score where the evidence cannot support one.

### 8.5 Pillar 3 — Exit Path

Assess:

- Potential IPO path.
- Strategic M&A path.
- Secondary / old-share transfer path.
- Industry exit environment.
- Structural barriers.

Early-stage companies do not need an explicit near-term IPO plan to receive a reasonable exit assessment.

For an A-share IPO exit, determine 辅导备案 (pre-IPO counseling-filing) status by querying the CSRC 「资本市场电子化信息披露平台 — 公开发行辅导公示」 system (eid.csrc.gov.cn) for the IPO 辅导监管 progress and related 公示报告. Do not conclude based on media material or web-search second-hand reports — retrieve the first-hand disclosure. Cite 辅导备案 precisely as "已进入辅导（备案）阶段"; it does not mean IPO application accepted or listing eligibility satisfied.

---

## 9. Mode B recommendation

The final screening recommendation has exactly three outcomes:

### Proceed

The project is sufficiently attractive and credible to justify further investment-manager attention, and no identified issue currently warrants stopping.

### Conditional Proceed

The project may be attractive, but one or more material assumptions must be verified before substantial diligence resources are committed.

Conditions must be specific and testable.

### Pass

The current evidence indicates that further investment-manager resources are not justified because of weak investment quality, unattractive transaction economics, material thesis-breaking risks, mandate mismatch, or another sufficiently strong reason.

### Recommendation rule

The recommendation is **not mechanically derived from the three scores**.

The agent must explain:

1. What creates potential value.
2. What could destroy value.
3. What remains unknown.
4. What evidence would change the recommendation.
5. Why the recommended level of follow-up is proportionate to the current evidence.

---

## 10. China-focused competitive research

Detailed comparable and competitor selection rules (four-factor eligibility test, product-line comparison, shared-customer evidence, supplier-to-competitor risk) are in `references/comparable-selection.md`.

For China-focused projects:

1. Establish the Chinese competitive set.
2. Add relevant overseas competitors.
3. Distinguish direct competitors from substitutes.
4. Explain why each major comparable is economically relevant.
5. Do not treat an overseas company as a valuation comparable solely because it operates in the same broad industry.

For competitive positioning, the default research target is at least:

- Two meaningful Chinese competitors.
- Two meaningful overseas competitors.

If fewer are identifiable, disclose the limitation rather than fabricate a comparison set.

---

## 11. Major-risk principles

The source skill's major-risk framework is preserved and generalized.

Major risk checks should cover, as applicable:

- Exit-path feasibility.
- Structural competitive disadvantage.
- Critical supplier dependency.
- Critical technology-control risk.
- Customer concentration / dependency.
- Export-control or supply restrictions.
- Technology obsolescence.
- IP / FTO risk.
- Market demand failure.
- Timing / "era mismatch".
- Regulatory / compliance barriers.
- Financial misstatement or fraud.
- Material transaction / valuation concerns.

Mode B should surface only decision-relevant risks in the main report, while maintaining the complete internal checklist.

See `references/pitch-red-flags.md` and `references/initial-screening-framework.md`.

---

## 12. Mode C preservation

Mode C must retain the source skill's detailed methodology, including where applicable:

- Detailed Project Quality assessment.
- Valuation applicability Gates.
- Historical valuation percentile analysis.
- Comparable-company role classification.
- Cap Table and dilution modelling.
- Four-scenario exit analysis.
- Three Non-consensus / Non-continuous / Non-linear / Visible Lens.
- Risk–Reward Balance.
- Full Scorecard.
- Investment decision gates.
- Full report formats.
- Knowledge-base lifecycle.

The authoritative detailed rules are in:

`references/full-underwriting-framework.md`

Do not use Mode B stopping rules to weaken Mode C.

---

## 13. Reporting

### Mode A

Default: conversational public-information screening note. No formal investment verdict.

### Mode B

Default: `report-formats/初步项目筛选报告.md`

Output must include:

1. Screening conclusion.
2. Company and transaction overview.
3. Business and market assessment.
4. Three-pillar assessment and independent scores.
5. Key investment highlights.
6. Key risks / red flags.
7. Follow-up priorities.
8. Sources and evidence limitations.

The formal recommendation must be one of:

**Proceed / Conditional Proceed / Pass**

### Mode C

Use the existing full-underwriting report formats:

- `项目投资分析简报.md`
- `标准投资评估备忘录.md`
- `完整项目分析报告.md`

For Mode C, the existing investment tendency semantics remain unchanged.

### Report loading

Load:

- `report-formats/共同报告规则.md`
- exactly one target report format

Do not load all report formats simultaneously during normal execution.

Examples are for regression and template maintenance unless explicitly requested.

---

## 14. Workbench handoff

When Mode B concludes **Proceed** or **Conditional Proceed**, the agent may produce a structured handoff package for `vc-investment-workbench`.

The handoff should preserve:

- Company identity.
- Business model and industry classification.
- Extracted BP claims.
- Verified facts.
- Management claims.
- Third-party claims.
- Three pillar scores and rationale.
- Key investment hypotheses.
- Key risks.
- Contradictions.
- Unresolved questions.
- Follow-up gates.
- Public sources.
- Evidence confidence.

The handoff does not automatically invoke `vc-investment-workbench`.

The Workbench must independently develop and validate the investment thesis rather than treating the screening verdict as established investment truth.

---

## 15. Knowledge-base lifecycle

After analysis, prepare proposed archive content.

Do not archive automatically unless the user's environment explicitly authorizes automatic archiving or the user confirms the archive action.

Preserve the source skill's project isolation:

- Do not load other projects by default.
- Cross-project comparison requires explicit user instruction.
- Industry knowledge may be shared across projects.
- Same-project prior analysis may be reused.

For retrospective analysis of the same company, compare prior assessment against subsequent actual outcomes.

---

## 16. Runtime adapters

Runtime-specific implementation must remain outside the analytical core.

- Document parsing: `adapters/document-ingestion-adapter.md`
- IM attachment collection: `adapters/im-channel-adapter.md`
- Valuation data: `adapters/valuation-data-adapter.md`

The main skill must not hard-code vendor-specific tool names or function signatures unless they are part of the installed runtime contract.

---

## 17. Quality assurance

Before delivering a Mode B screening, verify:

### Routing
- [ ] Correct mode selected.
- [ ] User intent and evidence depth are consistent.
- [ ] Mode B was not silently expanded into Mode C.

### Evidence
- [ ] Material BP claims were identified.
- [ ] Material publicly verifiable claims were independently researched.
- [ ] Management claims are not presented as facts.
- [ ] Contradictions are explicit.
- [ ] Sources are traceable.

### Investment assessment
- [ ] Project Quality scored independently.
- [ ] Transaction Valuation scored or marked N/A with reason.
- [ ] Exit Path scored independently.
- [ ] No aggregate score was calculated.
- [ ] Major risks were considered.
- [ ] China and relevant overseas competitive evidence were considered.

### Recommendation
- [ ] Verdict is exactly Proceed / Conditional Proceed / Pass.
- [ ] Verdict is reasoned, not mechanically score-derived.
- [ ] Conditions are specific and testable.
- [ ] Next-step gates can change the investment decision.

### Report
- [ ] Key evidence is traceable.
- [ ] No internal execution traces appear in investor-facing output.
- [ ] No unsupported precision was introduced.
- [ ] Report length is proportionate to screening purpose.

---

## 18. Reference loading map

| Situation | Load |
|---|---|
| Every engagement | `mode-routing-and-entry-prompts.md` |
| Mode A | `public-research-and-evidence.md`, `industry-taxonomy.md` |
| Mode B | `initial-screening-framework.md`, `public-research-and-evidence.md`, `industry-taxonomy.md`, `sector-assessment-lenses.md`, `pitch-red-flags.md`, `comparable-selection.md` |
| Mode C | `full-underwriting-framework.md`, `public-research-and-evidence.md`, `industry-taxonomy.md`, `sector-assessment-lenses.md`, `pitch-red-flags.md`, `comparable-selection.md` |
| A-share exit analysis | `a-share-exit-analysis.md`, `a-share-listing-standards.md` |
| HKEX exit analysis | `hkex-listing-standards.md` |
| Document intake | `adapters/document-ingestion-adapter.md` |
| IM source | `adapters/im-channel-adapter.md` |
| Valuation data | `adapters/valuation-data-adapter.md` |

---

## 19. Markdown rendering constraint

When expressing a mathematical comparison such as `<3 years` or `<3 companies`, wrap `<3` in backticks to avoid rendering ambiguity.
