# Example 07 — Taxonomy Extension

## Scenario

A semiconductor company has a growing set of materials about wafer fabrication process nodes, yield, process qualification and foundry dependencies. Existing W06 and W09 pages do not yet provide a stable topic structure for the process-platform lifecycle.

The user authorizes the agent to organize the new materials and permits local Wiki extensions under the taxonomy rules.

## Expected agent behavior

1. Inspect current W06/W09 pages, aliases, fields and project extension definitions.
2. Determine whether the information is about technical process capability/R&D (W06), manufacturing operations/yield/supply dependencies (W09), or both.
3. Avoid creating a new top-level category. W01–W14 remain fixed.
4. If a separate maintained topic is justified, propose a project-scoped extension under the correct parent category (or two linked extensions only if there are genuinely independent business questions).
5. Include the complete extension definition before activating it.

## Example extension definition (illustrative)

```yaml
extension_id: project-local-w06-process-platform
name: Process platform and qualification
parent_core_category_id: W06
aliases: [process node, process platform]
definition: "A continuing technical topic for the company's disclosed process platform, qualification milestones and related technical capability."
applicability_conditions: "Company has a material semiconductor process platform or process-development program."
business_question: "What process capability has been developed, qualified or licensed, and what evidence supports the stated status?"
page_granularity: "One page per materially distinct platform or independently maintained process family."
required_fields:
  - platform_name
  - process_scope
  - milestone_date
  - qualification_status_as_disclosed
  - supporting_source
units_and_calculations: "Yield and performance metrics must preserve source definition, test population and denominator."
inclusions: [technical architecture, process development, qualification test]
exclusions: [factory throughput and supplier delivery operations, which belong to W09]
expected_sources: [technical specifications, qualification reports, R&D records]
relationships: [related product in W05, manufacturing operation in W09]
version: 1
creation_rationale: "Independent technical lifecycle and recurring qualification updates."
```

## Expected result

- W06/W09 remain unchanged in meaning.
- The extension is project-scoped and versioned.
- The extension does not expand source access or permissions.
- Yield data is not mixed with technical qualification without preserving definitions.
- The extension is not presented as a cross-company default.

## Checks

- [ ] Existing pages/aliases/extensions searched.
- [ ] Independent business question/lifecycle justified.
- [ ] Parent core category is stable.
- [ ] All required extension fields are present.
- [ ] Inclusion/exclusion boundaries are clear.
- [ ] Units and metric definitions are explicit.
- [ ] No W15 or other custom top-level category created.
