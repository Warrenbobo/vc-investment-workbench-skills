# Example 04 — Knowledge Conflict Reconciliation

## Scenario

The user asks the agent to reconcile the company's ownership history from these synthetic records:

- A signed equity transfer agreement dated 10 March.
- A payment receipt dated 28 March.
- A company registry extract dated 15 April showing a shareholder change.
- A cap table dated 31 March that still shows the previous shareholder.

The existing Wiki has a W02 ownership history page and a canonical current cap-table record.

## Expected agent behavior

1. Confirm the legal entity and inspect the current W02 page, canonical record and prior revisions.
2. Extract each event milestone separately: signing, payment, effectiveness if disclosed, and registration.
3. Do not assume the cap table date is the effective ownership date.
4. Compare the cap table's “as-of” date and preparation basis with the registry extract's record date and legal scope.
5. Determine whether the apparent discrepancy is a timing difference, reporting lag or unresolved conflict. If evidence does not resolve it, preserve both records.
6. Do not infer a missing transaction or change the ownership denominator to force reconciliation.
7. Propose an updated W02 event history and canonical current record only to the extent supported.
8. If the W01 entity profile displays shareholders, update it by reference to the canonical W02 record, not by maintaining a second shareholder table.

## Example reconciliation table (illustrative)

| Evidence | Date | What it supports | Limitation |
|---|---|---|---|
| Transfer agreement | 10 March | Contract signing and stated terms | Does not alone prove payment or registration |
| Payment receipt | 28 March | Payment event | Does not alone establish legal effectiveness |
| Cap table | 31 March | Prepared ownership view as of stated date | May not reflect later registration or may use a different basis |
| Registry extract | 15 April | Registry shows updated registered information | Exact effective date may require additional underlying record |

## Expected outcome

- Historical milestones remain separate.
- The last supported current record is identified with its as-of basis.
- Any unresolved discrepancy remains visible.
- Affected W02/W01 changes are coordinated in one change set if submitted together.
- No unsupported “fully reconciled” statement is made.

## Checks

- [ ] Signing/payment/effectiveness/registration distinguished.
- [ ] Upload order not used as chronology.
- [ ] Source scope and as-of dates compared.
- [ ] Conflicts retained if unresolved.
- [ ] No invented transaction.
- [ ] One canonical ownership record.
- [ ] Dependent pages reference the canonical record.
