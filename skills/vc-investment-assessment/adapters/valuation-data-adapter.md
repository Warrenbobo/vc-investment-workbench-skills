# Valuation Data Adapter

> Runtime-facing data requirements for `vc-investment-assessment`.

## Required capabilities

| Capability | Typical use |
|---|---|
| China listed-company financial / valuation data | Chinese comparables |
| US listed-company financial / valuation data | Overseas comparables |
| HK listed-company financial / valuation data | Hong Kong comparables |
| Private financing transaction data | Private comparable transactions |
| IPO / regulatory status | Exit-path assessment |
| Historical valuation series | Mode C historical percentile analysis |

The actual data provider and function signatures belong to the runtime.

## Usage constraints

- Record source and retrieval date.
- Normalize financial period.
- Normalize equity-value vs enterprise-value basis.
- Normalize currency where relevant.
- Do not compare forward and trailing multiples as if they were identical.
- Do not calculate a historical percentile unless the underlying series is sufficiently comparable.
- Disclose data gaps.

## Mode B

High-level comparable valuation is sufficient unless a deeper analysis is explicitly required.

## Mode C

Use the full historical percentile and comparable-company methodology specified in `references/full-underwriting-framework.md`.
