# Source-grounded calculations, units and conflicts

## Permitted derivations

Arithmetic, financial ratios, growth rates, CAGR, aggregation, percentage changes, chart rebuilding and bounded interpretations based only on reported or user-supplied source values. Never assume missing years, market benchmarks, discount rates, valuation multiples, forecast drivers or industry estimates.

For every `CALC-NNN`, record: metric, symbolic formula, input evidence IDs and values, periods, currencies/units, sign rules, transformation of units, output, rounding and calculation status (`verified|conflict|incomplete`). Recompute rather than copy model-generated arithmetic. Reconcile percent vs ratio, millions vs ten-thousands, fiscal vs calendar years, and gross vs net measures.

```yaml
derivation_id: CALC-003
metric: Three-year revenue CAGR
formula: (end_value / start_value) ** (1 / periods) - 1
inputs: [EV-011, EV-012]
periods: 3
units: percent
rounding: one decimal place
result: "[calculated only when source values are available]"
assumptions: []
status: verified
```

## Conflict triage

1. Identify discrepancy precisely: value, period, definition, unit, memo version or caption.
2. Review relevant source passages and confirm transcription before deciding it's substantive.
3. Reconcile only with explicit supporting evidence from supplied documents, such as an updated financial table clearly superseding a draft.
4. Otherwise mark `conflict`, avoid categorical numerical slide claims, and surface to the user if investment-material. Place a precise recommendation in the final information-gap report: request reconciled financial schedule, clarified accounting basis, or replacement source.
5. A calculation with conflicted or missing inputs is `incomplete`; it must not appear as verified.

## QA

All derived figures must be reproducible, cite memo pages and explain units/periods. Do not invent precision or silently replace missing assumptions. Sensitivities/forecasts require memo-provided assumptions or a user-provided financial model; template suggestions alone do not constitute data.
