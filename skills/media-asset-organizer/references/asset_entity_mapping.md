# Asset–Entity Mapping

## 1. Purpose

Record which project entities an image depicts, mentions, evidences, compares or belongs to. The mapping supports entity-centric retrieval and prevents a keyword match from being mistaken for a confirmed depiction.

## 2. Allowed relationships

| Relationship | Meaning | Example |
|---|---|---|
| `depicts` | The entity is visibly represented as the subject | A standalone photograph of Product A |
| `mentions` | Text/label refers to the entity, but the entity may not be depicted | Product A named in a brochure panel |
| `evidences` | The image provides a source claim or visual record relevant to the entity | A chart titled with a market segment |
| `compares` | The image compares two or more entities | Competitor positioning matrix |
| `belongs_to` | The asset is part of or branded by the entity | Company logo or product-family visual |

Do not treat `mentions` as `depicts`. Do not treat `evidences` as proof that the claim is true.

## 3. Required link fields

Each link records:
- `entity_id`
- `relationship`
- `confidence` from 0 to 1
- `link_status`: `confirmed`, `inferred` or `needs_review`
- `evidence_basis`: concise description of what supports the link
- `source_occurrence_id`: exact occurrence when a particular source location supports the link, otherwise null

## 4. Confidence and link status

- `confirmed`: direct visible label, explicit figure title/caption, source metadata or unambiguous visual identity supports the link.
- `inferred`: contextual evidence supports the link but direct identification is incomplete.
- `needs_review`: multiple entities or interpretations remain plausible.

Confidence is an assessment of the entity association, not a factual truth score. Do not use 1.0 merely because a name appears in a filename.

## 5. Evidence hierarchy

Prefer:
1. Direct visible product/model label or source caption tied to the image.
2. Explicit parser object-to-source-document/page relationship.
3. Clear, distinctive visual identity corroborated by source context.
4. Nearby source text, only when the relation is explicit and the association is not ambiguous.

A filename, folder name or proximity alone is insufficient to create a `depicts` link.

## 6. Multiple entities and relationships

One asset may have multiple links. For a matrix comparing three competitors, create `compares` links to each competitor. For a product architecture diagram, the asset may `depicts` Product A and `evidences` Technology X.

Do not duplicate the canonical asset record for each entity. Keep one `image_id` and multiple links.

## 7. Review and correction

If new evidence changes a link:
- Update the canonical link and preserve an audit/run-report note.
- Do not silently relabel a `mentions` link as `depicts`.
- Keep unresolved links as `needs_review`.
- Do not create an entity from an image when identity cannot be established.
