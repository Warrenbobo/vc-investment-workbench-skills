# vc-investment-workbench

Portable AI-agent skill for creating and maintaining general-purpose VC investment-analysis workspaces.

## Install
Copy the `vc-investment-workbench/` directory into the agent runtime's supported skills directory. The runtime must be able to read Markdown references and, for full execution, provide authorized project/Wiki retrieval, source inspection, public research and storage capabilities. Obsidian operations are delegated to the separately installed `obsidian-markdown` skill.

## Start
Invoke the skill with a target company/project and request. It routes to Create or Revise. For Create, expect alternative thesis proposals and an approval gate. For Revise, expect case inspection and classification. Significant thesis changes require two separate confirmations.

## Scope
The skill produces objective dimension-level analysis. It does not produce an overall investment recommendation or investment decision. The default D01–D17 architecture is extensible. Wiki revision reassessment is manual-triggered only.

## References
See `SKILL.md` for routing and the `references/` directory for detailed methods. `templates/` contains output structures; `examples/` contains synthetic behavioral tests.

## Runtime caveat
This package does not bundle a Wiki adapter, document parser, web-search client, filesystem API or Obsidian manager. Discover and use the host runtime's actual authorized capabilities. Do not assume APIs.
