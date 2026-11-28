# Example 09 — Multi-Page Revision and Review

## Scenario

A new financing agreement and updated registry extract affect:

- W02 ownership history and current cap table.
- W01 company profile's registered capital/shareholder display.
- W04 founder profile's equity incentive context.

While the worker is preparing proposals, a user manually edits the W02 page.

## Expected agent behavior

1. Identify the three affected pages and the canonical W02 ownership record.
2. Prepare proposals against the revisions read at task start.
3. Before submission, check every expected revision.
4. Detect that W02 has changed due to the human edit.
5. Stop the stale submission; retrieve the latest W02 revision.
6. Reconcile the new source-derived information with the user's edit. Preserve the human-authored change unless the user explicitly authorizes a change to it.
7. Rebuild the coordinated change set against current revisions.
8. Ensure W01/W04 display or reference the canonical W02 record rather than storing a second independent ownership value.
9. Submit all related updates through one authoritative change boundary where supported.
10. Confirm persistence receipt and file projection status separately.
11. New or materially changed content remains `review_required`.

## Review-scope illustration

Suppose a human previously validated the W02 history through 30 June. A new financing event is added for 15 September. The prior validation may remain attached to the old content scope, but the new event and dependent changes must be `review_required`. Do not display the entire page as validated.

## Expected report

- W02, W01 and W04 affected by one coordinated proposal.
- A concurrent human edit was detected and preserved.
- Authoritative save confirmed only if the service returned a receipt.
- Projection state reported separately.
- New content awaiting human review.

## Checks

- [ ] Expected revision checked on every affected page.
- [ ] Human edit not silently overwritten.
- [ ] Canonical ownership value stored once.
- [ ] Multi-page state submitted consistently.
- [ ] Existing review scope preserved; new content not inherited as validated.
- [ ] Save and projection status reported separately.
