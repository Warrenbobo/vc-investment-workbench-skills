# Mode Routing and Entry Prompts

## 1. Purpose

This reference is the authoritative routing contract for `vc-investment-assessment`.

The skill has three modes with materially different entrance situations:

- Mode A — Public Information Screening
- Mode B — Initial Pitch Deck / BP Screening
- Mode C — Full Investment Underwriting

The agent must select the mode based primarily on **user intent + evidence depth**, not file count.

---

## 2. Routing precedence

Apply in order:

1. Explicit user request.
2. Evidence supplied.
3. Existing project state.
4. File names / metadata.

If explicit user intent conflicts with available evidence, honor the requested objective but enforce the evidence boundary.

Example:

> "Do a full underwriting of this 35-slide Pitch Deck."

The requested objective is Mode C, but the supplied evidence is insufficient. Do not fake a Mode C result. Ask whether to perform Mode B now or wait for additional materials.

---

## 3. Mode A — Public Information Screening

### Entrance situation

Typical inputs:

- Company name.
- Project name.
- Recognizable abbreviation.
- Public URL.
- Short verbal description without a substantive investment document.

### Trigger language

Examples:

- "Research Company X."
- "帮我研究一下 XX 公司。"
- "What do we know about this company?"
- "Do a quick public-information screen."
- "看看这个项目值不值得进一步了解。"

### Default behavior

- Resolve identity.
- Research public business information.
- Identify industry / subsector.
- Map major competitors.
- Review financing / ownership / public milestones.
- Identify obvious risks and missing information.
- Do not issue the formal Mode B verdict unless the user explicitly requests a screening recommendation and the evidence supports the requested scope.

### Explicit exclusion

Do not treat a name-only public search as equivalent to screening a supplied Pitch Deck.

---

## 4. Mode B — Initial Pitch Deck / BP Screening

### Entrance situation

A substantive investment-introduction document is supplied and the user wants an initial investment decision.

Accepted material types include:

- Pitch Deck.
- BP / Business Plan.
- Investment teaser.
- Company introduction.
- Introductory investment memo.
- Fund / broker project summary, if it contains enough project-specific information.

### Trigger language

Examples:

**English**

- "Screen this Pitch Deck."
- "Please conduct an initial investment screening."
- "Is this project worth following up?"
- "Tell me whether we should spend more time on this deal."
- "Do a first-pass investment assessment."
- "Evaluate this BP and tell me whether it is worth pursuing."

**Chinese**

- "帮我初筛一下这个项目。"
- "请对这个 BP 做初步投资判断。"
- "这个项目值不值得继续跟？"
- "帮我做一轮初筛，告诉我是否值得进入下一轮。"
- "从投资人的角度快速判断一下这个项目。"

### Required output semantics

Exactly one:

- Proceed
- Conditional Proceed
- Pass

Each must be supported by:

- Three independent pillar assessments.
- Evidence confidence.
- Major risks.
- Follow-up gates.

### Mode B must not

- Produce a fake aggregate score.
- Convert N/A valuation into 0.
- Treat management projections as verified facts.
- Automatically perform full underwriting.
- Automatically generate detailed MOIC/IRR scenarios.
- Assume lack of an IPO plan is itself a negative for an early-stage company.

---

## 5. Mode C — Full Investment Underwriting

### Entrance situation

Typical inputs:

- Full diligence report.
- Historical financials.
- Financial model.
- Cap table.
- Transaction documents.
- Detailed customer / commercial evidence.
- Detailed technology / IP evidence.
- Comprehensive project data room.

### Trigger language

- "Conduct full investment underwriting."
- "Prepare a complete investment evaluation."
- "Build the full investment memo."
- "基于完整尽调材料进行完整投资评估。"
- "请做完整的三支柱投资分析。"

### Output

Use the source skill's full-underwriting report system.

---

## 6. Ambiguous cases

### Case 1: Pitch Deck + user says "analyze"

If the user only says "analyze this deck" and does not specify whether they want summary, screening, or full underwriting:

- If the conversation is clearly investment-oriented, default to Mode B.
- If the request is purely document-oriented, summarize instead.
- If the intended outcome materially changes the work required, ask one targeted clarification.

### Case 2: Pitch Deck + complete financial model

Still Mode B if the user asks for initial screening.

Do not automatically become Mode C.

### Case 3: Full data room + "quick screen"

Mode B.

The user's requested depth is authoritative.

### Case 4: Full underwriting request + insufficient material

Ask whether to:

1. Run Mode B now, or
2. Wait for additional diligence materials.

### Case 5: New materials after a completed screen

If the user says:

> "Here is the customer contract. Update the screening."

Remain in Mode B unless the user requests full underwriting.

### Case 6: "Reassess the investment thesis"

This is a thesis-level revision.

Reassess all dependent conclusions rather than only editing the referenced paragraph.

---

## 7. Transition matrix

| Current | New user request / evidence | Action |
|---|---|---|
| A | BP / Pitch Deck + screening | A → B |
| A | Full diligence + full underwriting | A → C |
| B | More screening evidence | Remain B |
| B | Full diligence + explicit full underwriting | B → C |
| B | New evidence contradicts thesis | Reassess B |
| B | User asks "do the full analysis" | Upgrade to C if evidence sufficient |
| C | User asks for initial screen | Run B from the available project evidence |
| Any | Pure document summary | Do not trigger investment assessment automatically |

---

## 8. Minimal routing clarification template

Use only when necessary:

> I can assess this at two different depths: **initial screening** (whether the project is worth following up) or **full underwriting** (complete three-pillar investment evaluation). Given the current materials, which would you like?

Do not ask this question when the user's intent is already clear.
