# Language, presentation and confidentiality constraints

## Precedence and defaults

**Language:** explicit user instruction > approved template's explicit language policy > memo's dominant written language. For genuinely balanced multilingual inputs where this remains ambiguous, ask one focused language question. Apply to all slide titles, content, captions, citations, labels and user-facing gap report, except established proper nouns/technical terms.

**Deck defaults:** IC audience; professional, analytical, conclusion-led where warranted; 16:9 fixed 1920×1080 authored stage with uniform scaling; reading-first/high density, never illegible. A user's explicit audience, density or slide-budget constraint takes priority over suggested lengths in the template, but does not authorize unsupported claims. More slides are preferable to overflowing text unless an exact hard limit is given; then identify tradeoffs at architecture approval.

**File plan:** final output is one `presentation.html` with all HTML/CSS/JavaScript inline. The only permitted sidecar directory is optional `assets/`, containing image files only. Never generate per-slide HTML, standalone CSS/JS or a build directory.

## Content-security boundary

- No web search, public databases, stock-asset retrieval, new industry statistics, hidden factual assumptions or model-filled gaps. The installed frontend renderer may not override this.
- Confidential files should remain local or inside user-authorized processing services. Do not deploy or publish the presentation unless the user expressly requests it separately.
- Default to no remote scripts, remote factual images, telemetry, external stylesheets, tracking pixels or online image loaders. The renderer's visual style must not cause memo content to be transmitted externally.
- When offline/confidential mode is required, embed a properly licensed font asset locally if available. If the upstream renderer's preferred remote font cannot be embedded or used locally, disclose the tradeoff rather than silently loading it from a remote host.
- Neutral CSS decoration, generic icons and chart constructions based on supplied numbers are permitted; they must not imply unsupported facts.

## Constraint record

Record `output_language`, `audience`, `slide_count_target` (`exact|range|flexible`), `density`, `mandatory_topics`, `excluded_topics`, `presentation_style`, `offline_required`, `confidentiality` and any contradictions. Propagate this record to the approval and renderer handoff. If rendering introduces a material conflict, return to planning/approval.
