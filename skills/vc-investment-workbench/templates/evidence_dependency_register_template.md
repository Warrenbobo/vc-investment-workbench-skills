# Evidence Dependency Register

| Dependency ID | Analysis artifact | Dimension | Proposition/Hypothesis | Wiki page ID | Wiki revision ID | Citation key | Citation brief | Source ID | Source version ID | Role | External research ID |
|---|---|---|---|---|---|---|---|---|---|---|---|

## Rules
- Preserve exact IDs, revision values, citation keys and briefs exposed by the Wiki service.
- Do not invent unavailable fields. Use `not_exposed` only when the interface confirms the field is unavailable; otherwise `unknown`.
- Role: supports / contradicts / contextualizes.
- One physical source identity may be referenced by multiple Wiki pages; do not duplicate source identity.
- A dependency edge is not proof that evidence validates a proposition.
- Keep old revision dependencies when analysis is revised; add new dependencies for the new analytical revision rather than replacing history.
- This register indexes dependencies; it does not duplicate the Wiki's managed evidence table.
