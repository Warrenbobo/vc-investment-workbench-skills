# Example 03 — Multi-Period Tax Knowledge Update

## Scenario

The user authorizes processing tax filings for the same legal entity for FY2023, FY2024 and FY2025. An existing W12 tax page already summarizes FY2023 and FY2024.

The files contain tax bases, tax payable, tax paid, outstanding amounts, tax incentives and filing dates. One FY2024 schedule is partially unreadable.

## Expected agent behavior

1. Confirm the taxpayer identity and jurisdiction; do not assume the parent company is the taxpayer.
2. Reuse P1 parsed artifacts and record which pages/tables were actually readable.
3. Inspect the existing W12 page and current revision.
4. Add FY2025 observations to the existing continuing tax page. Do not create one page per annual return.
5. Preserve FY2023 and FY2024 values and citations; do not overwrite historical periods with a current snapshot.
6. Record the FY2024 unreadable schedule as a coverage limitation. Do not fill missing cells with zero.
7. Preserve original units/currency, tax type, taxpayer, period and filing/payment dates.
8. If calculating an outstanding balance, retain the formula and inputs; do not assume the source's “paid” value covers all payable items unless supported.
9. Link tax penalties or enforcement matters to W13 where relevant; do not make a legal conclusion.

## Example structured observation (illustrative)

```yaml
subject: taxpayer-entity-01
metric: income_tax_paid
period: FY2025
value: 1200000
currency: CNY
provenance_type: source_disclosed
source_version_id: source-version-2025
source_location: page-7/table-2/row-4
limitations: []
review_status: review_required
```

The values above are synthetic examples only. Actual values must come from the authorized source.

## Expected Wiki result

- Existing W12 tax page updated with a new FY2025 period observation.
- FY2023/FY2024 historical data retained.
- FY2024 unreadable schedule limitation made visible.
- Any deterministic calculation separately documented with inputs and formula.
- Page remains `review_required` for new content.

## Checks

- [ ] Same taxpayer and jurisdiction confirmed.
- [ ] No mechanical annual page creation.
- [ ] Historical observations retained.
- [ ] Filing, payment and reporting dates distinguished.
- [ ] Unknown/unreadable values not filled with zero.
- [ ] Calculations reproducible.
- [ ] Exact source locations retained.
