# 06 — Leadership Perspectives

## 1. Purpose and rationale

Preserve material subjective perspectives of a company's founders, co-founders and chief executives as a distinct, first-class knowledge type. Their opinions, predictions, beliefs, understanding of technology and market evolution, and blueprint for the company's future may not be direct facts about current company operations. They can nevertheless be important evidence for future assessment of the leaders' perspectives and how those perspectives evolve.

This module is a knowledge-preservation responsibility, not a leadership-assessment framework. The Wiki curator records and organizes the evidence; a separate analyst skill may later assess it.

## 2. Target speakers

Preserve perspectives attributed to:

- Founder.
- Co-founder.
- Chief executive / CEO.

Record the speaker's role at the time of the statement. If a speaker held multiple roles or the role is uncertain, preserve the disclosed role and mark uncertainty. Do not infer founder status, executive status or identity from a name alone.

Other executives or experts may be recorded under ordinary attributed-opinion rules when relevant, but this dedicated requirement prioritizes founders, co-founders and CEOs.

## 3. Target perspective domains

### 3.1 Technology evolution

Examples include beliefs about technology trajectories, technical bottlenecks, architectural transitions, performance/cost curves, commercialization timing, enabling technologies, adoption constraints and expected breakthroughs.

### 3.2 Market evolution

Examples include beliefs about market size/direction, customer adoption, demand shifts, value-chain changes, industry structure, regulation-driven changes, competitive dynamics and timing of market inflection.

### 3.3 Company future blueprint

Examples include long-term vision, product/technology roadmap, target customer or market, business-model evolution, geographic expansion, organizational development, strategic milestones, capital needs and intended positioning.

### 3.4 Other relevant worldview

Preserve a perspective outside the three domains if it materially reveals the speaker's understanding of the company's future or the environment in which it operates. Explain why it is relevant; do not expand the module into a general biography or personal archive.

## 4. What to preserve

For each material perspective, preserve:

- The original statement or a faithful, clearly labelled paraphrase.
- The specific proposition, belief, prediction or aspiration.
- Speaker identity and role at the time.
- Statement date or best-supported date range.
- Source and exact supporting location.
- Subject domain and relevant technology/market/company topic.
- Reasoning, evidence or assumptions explicitly stated by the speaker.
- Forecast horizon, conditions and milestones, if disclosed.
- Whether the statement is a prediction, belief, interpretation, target, aspiration, plan or approved commitment.
- Later revisions, contradictions, refinements or reaffirmations.
- Related actual developments, but only as separately sourced observations/events.

Do not invent unstated assumptions, confidence, probability, forecast horizon or intended meaning. A slide heading or slogan may be recorded as a claim only if its meaning is sufficiently clear; preserve ambiguity rather than over-interpret.

## 5. Distinguish statement types

| Statement type | Meaning | Wiki treatment |
|---|---|---|
| Opinion/belief | Speaker's current view or interpretation | `attributed_opinion`; date and speaker required |
| Prediction/forecast | Speaker's expectation about a future state or event | `attributed_opinion`; preserve horizon, conditions and later outcome separately |
| Understanding/explanation | Speaker's account of why technology/market works or changes | Attribute; preserve stated reasoning; do not treat as independently proven |
| Vision/aspiration | Desired future state | Attribute; do not present as approved operating plan |
| Proposed strategy/plan | A contemplated course of action | Attribute status and version; distinguish proposal from approved commitment |
| Approved company plan | A plan supported by an identifiable company approval/source | Record the approval evidence and effective version separately from the speaker's personal view |
| Actual outcome | An event or measured result | Record as source-disclosed fact/observation with its own evidence; link to the prior perspective |

A management forecast remains a forecast even if later realized. The later result does not retroactively turn the original forecast into a fact.

## 6. Storage and taxonomy placement

Do not introduce a default W15 category. Keep W01–W14 stable.

- Person identity, role and professional profile: W04.
- Technology evolution perspectives: link to relevant W06 topic and the speaker's W04 profile.
- Market evolution perspectives: link to relevant W07 topic and the speaker's W04 profile.
- Company blueprint and strategic perspectives: link to W14 and the speaker's W04 profile.
- A perspective touching multiple domains has one primary page/category based on its main subject and cross-links to other relevant pages.

If the perspective corpus develops an independent business question or maintenance lifecycle, the agent may propose a project-scoped extension under the relevant W category, following the complete extension-definition rules. Do not create one page for every quote or presentation.

## 7. Longitudinal perspective tracking

Maintain a timeline or structured sequence when multiple material statements exist. For each later statement, compare it with earlier statements only within the same company context and topic.

Classify the relationship as:

- Reaffirmation.
- Elaboration or added conditions.
- Refinement or narrowing.
- Revised forecast/timing.
- Changed belief or strategic direction.
- Apparent contradiction.
- Superseded plan.
- Unclear relationship.

Do not assume a changed forecast is inconsistency or poor judgment; there may be new evidence, changed conditions or a different scope. Preserve the speaker's stated explanation if available. If no explanation is available, mark the cause unknown.

When relating a prediction to a later development:

1. Keep the original prediction unchanged and attributable.
2. Record the later development as a separate event/observation with its own source.
3. Compare the predicted outcome, time horizon and conditions with the observed outcome.
4. State whether the comparison is aligned, partially aligned, not aligned or not yet assessable only when the evidence and time horizon support it.
5. Do not infer the speaker's competence, foresight or intent.

## 8. Priority and materiality

Use the general seven-dimensional knowledge-value framework. Leadership perspectives are not automatically Critical or High. A perspective is more likely to be High/Critical when it is material to the company's technology thesis, target market, business-model transition, strategic commitments or a major change in direction.

A statement may be important to preserve even if it is speculative or unverified. Priority is not confidence.

## 9. Page and record structure

Use the Wiki service's supported page/record model. A perspective record should, where available, include:

```yaml
perspective_id: stable-record-id
speaker_entity_id: canonical-person-id
speaker_name_as_disclosed: "..."
role_at_statement_date: "Founder / Co-founder / CEO"
statement_date: YYYY-MM-DD | date-range | unknown
primary_topic: "..."
perspective_domain: technology_evolution | market_evolution | company_blueprint | other
statement_type: opinion | belief | prediction | understanding | vision | proposed_plan | approved_plan
original_language: "..."
original_statement_or_excerpt: "..."
faithful_synthesis: "..."
explicit_reasoning_or_assumptions: "..." | unknown
forecast_horizon: "..." | unknown
conditions_or_milestones: "..." | unknown
provenance_type: attributed_opinion
source_version_id: "..."
source_location: "..."
related_perspective_ids: []
related_actual_events: []
limitations: []
review_status: review_required
```

This is an illustrative record shape, not a required database schema. Use actual Wiki-service fields and preserve required metadata.

## 10. Quality checks

Before submitting leadership-perspective knowledge, verify:

1. The speaker is correctly identified or identity uncertainty is explicit.
2. The speaker's role at the time is preserved where known.
3. The statement date is not confused with upload/publication date.
4. The original statement or faithful paraphrase is supported by an exact source location.
5. Opinion, prediction, understanding, aspiration, approved plan and actual outcome are distinguished.
6. Explicit reasoning, conditions and forecast horizon are retained; unstated elements are not invented.
7. Later changes do not erase historical views.
8. Links to W04 and relevant W06/W07/W14 topics are correct.
9. The agent does not score or judge the speaker.
10. The content defaults to `review_required` unless an authorized review process says otherwise.

## 11. Example

A founder states in 2023 that a technology will reach commercial maturity in approximately three years. In 2024, the founder revises the view due to a disclosed technical bottleneck. In 2026, the founder presents a changed commercialization roadmap.

Preserve all three statements, their dates, source locations, role attribution and stated reasoning. Link the technology perspective to W06 and the roadmap to W14; link both to the founder's W04 profile. Record later technical milestones separately. Do not rewrite the 2023 statement, assume the 2024 change was a failure, or declare the 2023 forecast correct/incorrect without adequate evidence.
