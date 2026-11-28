# Synthetic example — numerical derivation

Inputs from `examples/evidence_ledger.example.md` (fictional): FY2023 revenue 100 synthetic units; FY2024 120 synthetic units.

```yaml
derivation_id: CALC-001
metric: FY2024 revenue growth
formula: (revenue_2024 / revenue_2023 - 1) * 100
inputs:
  - evidence_id: EV-001
    value: 100
  - evidence_id: EV-002
    value: 120
result: 20.0
units: percent
period: FY2023 to FY2024
rounding: one decimal place
assumptions: []
status: verified
```

Cite as: `Source: EXAMPLE-memo, PDF p. 9; calculated from reported data.` Growth over one year is **not** a three-year CAGR. Do not apply unsupported projections or fill unspecified periods.
