# 06 — Evidence and Confidence Framework

## 1. Provenance categories

Preserve the Wiki's distinctions:
- `source_disclosed`: explicitly disclosed by a source;
- `deterministic_calculation`: reproducible calculation from identified inputs;
- `model_classification/synthesis`: model-generated classification or synthesis;
- `attributed_opinion`: opinion, belief, forecast or interpretation attributed to a person/organization.

Also identify external public evidence and analyst inference in the analysis layer. Never relabel attributed opinion as fact.

## 2. Proposition-specific evidence

Confidence attaches to a precise proposition, not an entire paragraph/file. Separate:
- evidence that a person holds a belief;
- evidence supporting the belief's reasoning;
- evidence of the underlying external reality.

Example: an authenticated CEO interview may strongly establish “the CEO believes adoption will accelerate within three years” (C1 for the belief). It does not establish “adoption will accelerate within three years” (possibly C5 if no independent evidence exists).

## 3. Independence dimensions

Assess independence on five dimensions; do not reduce it to a binary or numerical count:

1. **Origin independence**: distinct underlying information providers versus reports reproducing one source.
2. **Access independence**: different first-hand access to the underlying facts versus recipients of one common briefing.
3. **Method independence**: distinct collection/measurement methods versus analyses reusing one dataset.
4. **Incentive independence**: materially different incentives versus parties sharing promotional/transaction incentives.
5. **Organizational independence**: genuinely separate actors/organizations versus departments or affiliates repeating one corporate position.

Organizational independence does not guarantee informational independence. Record dependencies and shared origins.

## 4. Independent Evidence Clusters

The unit of corroboration is an evidence cluster representing an underlying origin/access/method environment. Do not count documents, interviewees, citations or people as independent by default.

Examples:
- Three customer procurement records from separate customers can be distinct customer-side clusters if independently obtained and not derived from one common vendor claim.
- CEO, sales VP and product VP repeating the same internal forecast are usually one company-side cluster.
- Five research reports citing one original market study are one underlying research cluster.
- Independent expert interviews may establish expert consensus, but not automatically forecast truth.
- A customer interview, independently observed purchasing record and third-party shipment data may triangulate demand through different methods.

For each cluster record: cluster ID; source/organization; access route; underlying dataset/origin; method; incentives; time/scope; directness; reliability; claims supported; dependency/limitations.

## 5. Opinions and consensus

A single executive opinion is valid evidence of that executive's belief, strategic assumptions or stated intent. It can support analysis of management perspective, but cannot independently prove market reality, technical superiority, customer willingness to pay or forecast accuracy.

Multiple management opinions from one organization usually remain one company-side cluster. Multiple independent experts expressing similar views strengthen evidence of consensus, not necessarily objective truth. Multiple customers expressing need corroborate perceived need; they do not prove purchase, conversion or willingness to pay.

Decompose near-consensus into exact propositions. If experts agree technology adoption is possible but disagree on timing, application breadth or economics, report agreement only on the common proposition and preserve differences. Do not summarize subtle differences as unanimous agreement.

## 6. Confidence scale

### C1 — Strongly confident
Direct, highly reliable and sufficiently complete evidence. For material complex claims, multiple genuinely independent clusters provide consistent corroboration and no material unresolved contradiction. Exception: one authoritative primary source can establish a narrowly defined fact (e.g. an official registration entry or audited figure within its audit scope). It cannot automatically establish broad causal/forward-looking propositions.

### C2 — Confident
Strong relevant evidence from credible sources, with meaningful corroboration or one authoritative and sufficiently complete source basis. Remaining limitations are unlikely to materially alter the proposition.

### C3 — Moderately confident
Credible supporting evidence exists, but it is incomplete, indirect in part, limited in representativeness, or dependent on material assumptions. Alternative explanations remain plausible.

### C4 — Tentative
Evidence is limited, indirect, concentrated in one cluster or insufficiently verified. Significant assumptions remain and plausible alternatives have not been ruled out.

### C5 — Hypothetical guess
A reasoned, specific, testable hypothesis can be constructed, but direct evidence is insufficient to substantiate it. It may rely on analogy, attributed opinions, preliminary signals or explicit assumptions. Must include reasoning basis, assumptions, alternatives, confirm/falsify evidence, due diligence and next action.

### NE — Not assessable
There is insufficient basis to formulate even a meaningful testable hypothesis. State why and the minimum information needed. Do not manufacture a C5 proposition where no analytical basis exists.

## 7. Calibration factors

Assess source authority/reliability; directness; independence and common-source dependencies; method quality; temporal/scope relevance; consistency; incentive/bias; representativeness; completeness; and alternative explanations. Do not assign levels by counting citations or applying a mechanical source-count formula.

## 8. Confidence examples

| Pattern | Correct treatment |
|---|---|
| One executive predicts market transition | C1 may apply to “executive holds this belief”; market transition itself may be C5 |
| Three executives repeat one internal view | Usually one company-side cluster, not three independent confirmations |
| Five independent experts predict adoption | Stronger evidence of expert consensus; objective forecast remains subject to evidence and may be C2–C4 or lower depending on basis |
| Customer expresses interest | Evidence of stated interest; not proof of purchase |
| Signed purchase order | Direct evidence of an order; not necessarily delivery, acceptance, revenue or collection |
| Multiple reports reuse one dataset | One underlying evidence origin |
| High-quality source contradicts management | Preserve conflict; assess scope, date and directness; do not automatically choose newest statement |
| Strong evidence demonstrates a claim is false | “Contradicted” with C1/C2 can be appropriate |

## 9. Required proposition record

For each material proposition include:
- Proposition ID and precise statement;
- proposition type and scope;
- status;
- confidence and rationale;
- evidence cluster IDs and exact source/Wiki references;
- evidence independence and shared dependencies;
- reasoning summary;
- contrary evidence/alternative explanations;
- assumptions and limitations;
- confirmation/falsification needs;
- due diligence and next action.

## 10. Prohibited shortcuts

Do not equate number of sources with independence; consensus with truth; patent count with moat; LOI with revenue; pipeline with orders; management confidence with proof; model agreement with independent verification; absence of evidence with evidence of absence; or a high confidence rating with positive business quality.
