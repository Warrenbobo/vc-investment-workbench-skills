# Example 06 — Entity and Page Deduplication

## Scenario

A company source pack mentions “Shanghai Bright Technology Co., Ltd.” as a customer and “Bright Technology” as a supplier. The Wiki already has a W01 entity profile for a company with a similar name in a different city. No shared registration number is visible in the new materials.

A new document also repeats a product description already recorded in W05 but adds a newly disclosed product certification.

## Expected agent behavior

### Entity identity

1. Retrieve the existing W01 entity profile and identifiers.
2. Compare registration number, jurisdiction, legal name, address and source context where available.
3. Do not merge based on a similar name, abbreviation or brand.
4. If identity remains uncertain, keep the entities separate and record a possible match for human review.
5. If later evidence confirms they are the same legal entity, update one canonical identity and preserve aliases/history.
6. Represent customer and supplier roles as relationships if the entity is confirmed; do not create separate identity profiles for each role.

### Page reuse

1. Search W05 pages and aliases.
2. Treat repeated product description as low incremental value.
3. Add the new certification to the existing product page if it concerns the same product family and lifecycle.
4. Cite the certification evidence and record its scope/expiry if disclosed.
5. Do not create a new page solely because a new document arrived.

## Expected result

- No automatic entity merge.
- One unresolved identity-match note if needed.
- Existing W05 page updated with new certification evidence.
- No duplicate product narrative.
- All material changes default to `review_required`.

## Checks

- [ ] Same-name entity is not treated as same identity without evidence.
- [ ] Multiple roles do not create duplicate identity profiles.
- [ ] Existing page and aliases searched.
- [ ] New information integrated without duplicating old content.
- [ ] Certification scope and date are preserved.
