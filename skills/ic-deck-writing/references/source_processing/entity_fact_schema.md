# Entity fact schema: natural persons and corporate entities

## Purpose

Extract natural-person attributes and company attributes into separate records from the first source-processing pass. This prevents a person's nationality/residency from being misfiled as a company's enterprise nature and prevents facts from disappearing during later correction. This schema is for evidence organization, not a legal opinion.

## A. Natural-person record

Required structure:

```yaml
natural_person_id: PERSON-001
name: "[source name]"
role_or_identity: [founder, actual_controller, director, executive, individual_shareholder]
nationality:
  value: "[nationality as stated]"
  status: disclosed | not_disclosed | to_verify
  source_evidence_ids: [EV-001]
foreign_residency_right:
  status: yes | no | not_disclosed | to_verify
  country_or_region: null
  right_type: null
  source_evidence_ids: []
ownership:
  direct_shareholding: null
  indirect_shareholding: null
  aggregate_voting_or_control_rights: null
  source_evidence_ids: []
verification_status: verified | source_reported | user_reports_completed | to_verify | conflicting
notes: []
```

Rules:

- `nationality` and `foreign_residency_right` are independent fields. Do not infer one from the other.
- `foreign_residency_right.status` must use `yes`, `no`, `not_disclosed` or `to_verify`. If `yes`, record the country/region and the disclosed right type only when supported by source material.
- Do not infer permanent residency, a residence permit, citizenship, tax residency or immigration status from vague statements such as “has overseas background”. Preserve the source's exact level of specificity.
- A natural person's nationality or foreign-residency-right status must never populate or determine the company's enterprise-nature field.
- If a fact is not in reviewed materials, distinguish `not_disclosed` from `to_verify`; do not invent a value.

## B. Corporate-entity record

Required structure:

```yaml
corporate_entity_id: ENTITY-001
registered_name: "[legal entity name]"
registration_jurisdiction: null
legal_form: null
enterprise_nature:
  value: domestic | foreign_invested | mixed | to_verify
  status: verified | source_reported | to_verify | conflicting
  source_evidence_ids: []
shareholder_composition:
  - shareholder_name: "[name]"
    shareholder_type: natural_person | domestic_legal_entity | foreign_legal_entity | other | unknown
    ownership_percentage: null
    source_evidence_ids: []
control_structure:
  actual_controller: null
  control_chain: []
  concert_party_or_agreement_arrangements: []
  voting_rights: null
  source_evidence_ids: []
verification_status: verified | source_reported | to_verify | conflicting
notes: []
```

Rules:

- There is intentionally **no standalone `capital_source` field** in the corporate-entity schema.
- Determine whether enterprise nature can be classified from company-level legal/registration evidence and shareholder composition available in the supplied materials. If the evidence is insufficient or conflicting, use `to_verify`; do not infer from a founder/controller's nationality.
- Preserve management's characterization as an attributed claim (for example, “管理层主张公司为 100% 纯中国内资”), separate from the agent's verification status.
- Do not turn this schema into a legal determination. Where formal legal classification matters and supplied documents do not settle it, mark for user/legal confirmation.

## C. First-pass extraction gate

Before drafting the IC Deck, confirm that:

1. Each relevant natural person has a separate person record, including nationality and foreign-residency-right status (`not_disclosed` is a valid explicit value).
2. The company has a separate corporate-entity record, including enterprise nature, shareholder composition and control structure.
3. No natural-person attribute is stored in a company field.
4. No standalone capital-source field has been added.
5. Each value is linked to source evidence and a verification status.
6. Corrections preserve the original fact in its correct subject record; removing an invalid inference must not delete a valid personal fact.

Failure of items 1–4 is a content-governance blocker.
