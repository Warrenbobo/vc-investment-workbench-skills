# Controlled Entity Taxonomy

## 1. Purpose

Entity records let an Agent find images by business object or concept rather than relying only on D01–D17 topics and free-text keywords.

Q1=B is locked: use the extended entity set below. Entity types are controlled; entity instances, canonical names and aliases are project-specific.

## 2. Allowed entity types

| Entity type | Examples | Retrieval purpose |
|---|---|---|
| `company` | Target company, subsidiary | Project/company identity |
| `product` | Product A, model X100 | Product showcase |
| `product_series` | A-Series | Product-family coverage |
| `brand` | Brand names | Brand visuals |
| `customer` | Named customer | Customer case / traction |
| `award` | Named industry award | Award evidence |
| `qualification_or_certification` | ISO certificate, operating permit | Qualification and credential visuals |
| `factory_or_site` | Plant, R&D center, office | Site and capacity visuals |
| `equipment` | Production/test equipment | Operations and capability |
| `technology` | Core technology, process | Technical diagrams |
| `application_scenario` | End-use scenario | Application visuals |
| `market_segment` | Defined market niche | Market charts and segment diagrams |
| `industry` | Semiconductor, robotics | Industry-level visuals |
| `competitor` | Named competitor | Competitive comparison |
| `business_model` | Direct sales, subscription | Business-model diagrams |

Do not create an unlisted type ad hoc. If a genuinely necessary type is missing, record a taxonomy-extension proposal for explicit approval.

## 3. Entity identity

Each entity has:
- Stable project-scoped `entity_id` such as `ENT-PRODUCT-A`.
- One `entity_type`.
- One canonical name.
- Zero or more aliases, model numbers, former names or language variants.
- Optional description.
- Lifecycle status: `active`, `archived` or `needs_review`.

Aliases improve lookup; they do not prove that an image depicts the entity.

Do not merge two entities solely because their names are similar. Distinguish product models, product series, brands, legal entities, subsidiaries, competitors and market segments when evidence requires it.

## 4. Entity creation

Create or reuse an entity only when its identity is supported by project source material or explicit user-provided context. Before creating a new entity:
1. Search canonical names and aliases case-insensitively.
2. Check entity type and project scope.
3. Reuse an existing ID if it is the same real-world entity.
4. Create a new ID only if the entity is distinct.
5. Mark ambiguous matches `needs_review` rather than merging.

## 5. Entity and analytical taxonomy are independent

D01–D17 describe analytical topics. Entity types describe business objects/concepts. An asset can be D04 and depict Product A; another can be D06 and evidence a Market Segment. Neither taxonomy replaces the other.
