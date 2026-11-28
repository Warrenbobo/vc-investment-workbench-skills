# 12 — Valuation and Exit Analysis

## Scope
Analyze valuation, transaction mechanics, exit feasibility and return calculations as independent analytical dimensions (primarily D14–D16). Do not score or recommend whether the investment should proceed. Adapt useful methods from `vc-investment-assessment` without inheriting its hard-tech service boundary, fixed scorecards, overall Risk–Reward synthesis or invest/pass recommendation.

## D14 Financing and transaction structure
Analyze financing history, instrument, round size, pre/post-money valuation, share classes, cap table, control, shareholder rights, liquidation preferences, anti-dilution, redemption/repurchase, governance rights, use of proceeds and dilution. Distinguish disclosed terms from assumed/market-standard terms. Never invent undisclosed protections or terms.

## D15 Valuation

### Applicability gates
1. Is the current transaction price known or derivable from disclosed financing amount and ownership sold?
2. Is there at least one defensible pricing basis: economically comparable listed companies with comparable operating metrics; sufficiently relevant private transactions; or a reproducible valuation model/third-party valuation with traceable assumptions?

If price or reliable basis is absent, state valuation analysis is N/A or limited and explain the exact reason. N/A is not zero and not a negative judgment. Continue other applicable transaction analysis.

### Method selection
Select multiples/metrics suited to business model, growth and profitability (e.g. P/S, EV/Revenue, P/E, EV/EBITDA, gross-profit multiple, ARR multiple, asset/NAV, DCF or sector-specific methods). Explain why chosen metric is suitable; avoid PE when earnings are negative, tiny or distorted. Do not compare inconsistent equity value vs enterprise value or TTM vs forward periods.

### Comparables
Prioritize economic comparability: product, customers, business model, geography, growth, margin, scale and stage. Explain inclusion/exclusion. Separate target's private transaction valuation, public-company current market capitalization and hypothetical future exit valuation. Never mix these fields.

#### Comparable selection rules

Two companies are economically comparable only when all four factors align:

1. **Target market** — same end-market and customer segment.
2. **Business model** — same value-delivery and monetization mechanism.
3. **Customer purchase motive** — customers buy for the same underlying need.
4. **Value-chain position** — same position in the industry chain (component vs. module vs. system vs. service).

Industry label is only an initial-screening filter, never the final basis. For a direct-competition claim, compare product line by product line rather than relying on a shared industry label; shared customers are hard evidence of direct competition; product-form distinctions matter (a light-source module is not an optical component; front-end metrology/inspection is not lithography). Watch for vertical-integration conversion — a customer that brings a capability in-house can turn from customer into competitor. When selecting a non-direct comparable, state its value-chain position and the selection rationale explicitly.

### Assumptions and sensitivity
Record input, source, period, unit, formula, assumptions and sensitivity. Separate disclosed transaction price from analyst-derived valuation. Avoid false precision. State data date and market date.

### Historical valuation percentiles
Only calculate when a sufficiently comparable historical series with consistent metric, period and equity/enterprise value basis exists. Explain sample window and limitations. Do not mechanically apply a universal percentile threshold or import the advisor's 90% risk rule as a recommendation trigger. A short or mismatched series may be descriptive only or N/A.

Sample-window qualification (descriptive, not a recommendation trigger):

| Comparable's usable history | Handling |
|---|---|
| ≥ 3 years | use the last 3 full years of trading data |
| ≥ 1 year but < 3 years | use all trading days since listing; label the actual observation window and lower evidence confidence one notch |
| < 1 year | use available days as a descriptive signal only; do not read a high percentile as a risk conclusion without cross-checking a second comparable, a second metric, or independent market evidence |
| < 90 trading days | output "historical percentile N/A — trading history too short"; continue the other valuation dimensions |

Metric consistency: target and comparable must share the same metric, the same financial-period definition, and the same equity-value vs enterprise-value basis. When the same basis cannot be constructed, output the percentile as N/A — do not fabricate a percentile.

Insights narrative: after computing the percentiles, add an "Insights" interpretive paragraph to the analysis Markdown that translates the number into its natural-language narrative and meaning. Use narrative bands (descriptive, not a recommendation):

- Low percentile (< 50th): the multiple sits in the middle-low range of the comparable's history — not reflecting optimistic public-market pricing, leaving room for valuation re-rating if sentiment improves.
- Mid percentile (50th–90th): a relatively normal valuation environment; if in the upper part of the band, future return relies more on performance growth than on multiple expansion.
- High percentile (> 90th): the multiple already embeds strong optimistic expectations; future return depends almost entirely on outperformance, not on further multiple expansion.

State which band applies, the percentile and observation window behind it, and what it implies for the return source (growth contribution vs multiple change). Keep the description a narrative, not a risk verdict.

### Valuation level dimensions

Where the transaction price is known, describe the valuation level with:

- **Round-to-round change** — this round vs the prior round valuation increase, checked against milestone completion; a jump without performance support indicates a stretched price.
- **Book-value support** — scale of hard assets (plant, equipment, IP) as a residual-value floor in the extreme downside.
- **Time-to-digest valuation** — how many years of growth are needed to bring the current multiple down to a reasonable level; informs holding period and IRR sensitivity.

These describe the valuation level; they do not by themselves score or recommend.

## D16 Exit feasibility
Analyze plausible exit channels: IPO (jurisdiction/board-specific), strategic M&A, financial sponsor/secondary, buyback/redemption only if contractually supported, or other sector-appropriate pathways. Assess candidate buyer universe, market access, regulatory/listing prerequisites, scale/profitability requirements, governance, timing, comparable transaction evidence, liquidity and dependencies. Verify current listing standards from official sources when relevant; do not rely on stale embedded thresholds.

No declared IPO plan does not prove no exit path. Do not assume IPO is the only route. Distinguish company-declared plan, analyst scenario and public-market precedent.

### Sector granularity
Do not analyze exit at a coarse one/two-level industry granularity (e.g. "semiconductor equipment"). Drill to the third-level track: product form × application market × key customers.

### Track capacity
Assess how many listed peers the track can sustain, driven by downstream customer dispersion and switching cost: high-dispersion tracks (industrial software, SaaS, inspection equipment) can hold 5–8 sizable listed peers; low-dispersion tracks (battery materials, PV wafers) support at most ~3. A later entrant in a low-dispersion track needs an incremental profit pool, not merely a better price/service/localization label.

### Differentiator type
When the track already has 2–3 listed peers, a new entrant needs a dimension-level difference, not a ~10% performance improvement: Type 1 (price/service/localization) is an invalid differentiator; Type 2 (segment difference — customer-group mismatch, e.g. consumer-electronics incumbents vs automotive/aerospace entrants with the corresponding qualification) is valid; Type 3 (technology-product difference — a next-generation product on self-developed technology, not an incremental optimization) is valid. Signals: "we do the existing product better" → weak exit case; "new-species / import-substitution product + head-customer trial and import evidence" → credible.

### Listing-standard verification
When an IPO exit is assessed, verify current listing standards from official sources and cover: the target board (STAR / ChiNext / BSE / main boards), enterprise type (domestic ordinary vs red-chip vs weighted-voting-rights), any board-specific extra threshold (e.g. STAR Sci-Tech attributes), and the net-profit rule (lower of before/after non-recurring deductions). Do not rely on stale embedded thresholds; missing-source figures are marked "to verify".

### Tutoring-filing check (A-share)
For an A-share IPO thesis, check the pre-listing tutoring filing status (filing date, tutoring agency, tutoring progress, acceptance reports) for the target and its listed comparables via the tutoring-filing data capability. Tutoring filing ≠ exchange acceptance; tutoring completion/acceptance ≠ meeting listing conditions. Cite only "entered IPO tutoring (filing/acceptance)", never "entered IPO review" or "meets listing conditions".

### Exit-timeline benchmark
Anchor the target's declared timeline against observed A-share IPO cycle durations and same-track comparables' actual cycles, to classify the plan as aggressive / reasonable / conservative. Break the cycle into stages: tutoring filing → tutoring acceptance; filing (submission) → exchange acceptance; acceptance → inquiry/replies → listing-committee review; registration effectiveness → issuance and listing. Where a stage duration is unobservable, record it as to-verify rather than assuming a figure.

## Return mechanics
Where inputs permit, model investor-level proceeds, not merely company valuation growth. Show:
- entry investment and ownership basis;
- post-money ownership calculation;
- future financing/dilution assumptions and timing;
- option pool/convertibles/preferences/waterfall where known;
- exit equity value and debt/cash adjustments;
- investor proceeds;
- MOIC and IRR formula and holding period.

Distinguish company value growth multiple from investor MOIC. Use scenarios only where assumptions are defensible. Label illustrative assumptions; do not apply default dilution assumptions from the prior advisor unless the user explicitly requests them or evidence supports them. Do not fabricate an extreme-downside multiple where not quantifiable; explain loss mechanisms.

### Exit-multiple anchoring

For base / upside / moderate-downside scenarios, anchor the exit multiple to the primary comparable's historical valuation distribution rather than applying arbitrary manual discounts: moderate-downside ~10–15th percentile; base ~45–55th; upside ~70–85th. An extreme-downside scenario is outside this framework — the core logic has failed and an exit multiple is not meaningful. Select PE and PS percentile anchors independently; a PE-driven table uses net profit as the driver, a PS-driven table uses revenue.

## Output boundary
The dimension conclusion may state valuation basis is weak, entry multiple is above/below comparables, exit path assumptions are uncertain, or modeled returns are sensitive to dilution. It must not say the investment is attractive/unattractive, recommend invest/pass, aggregate Risk–Reward, or make an overall decision.
