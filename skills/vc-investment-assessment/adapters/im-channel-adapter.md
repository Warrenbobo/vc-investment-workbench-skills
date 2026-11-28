# IM Channel Adapter

> Runtime-specific attachment collection logic for `vc-investment-assessment`.

## Trigger

Use when the message source is an IM platform that delivers project files asynchronously.

## Collection window

When an attachment arrives:

1. Identify the likely project using the document header and conversation state.
2. Send a confirmation message.
3. Start the runtime's configured collection window if supported.
4. Reset the window when a new project-related attachment or instruction arrives.
5. Begin analysis after the window closes or the user explicitly says to start.

## Project association

Do not hard-code a five-industry gate.

Use:

- Company identity.
- Product / business.
- Industry / subsector.
- Customer.
- Existing project state.
- File content.

If the new file clearly belongs to a different company, create a separate project context.

If association is ambiguous, ask the user.

## Suggested confirmation states

### S1 — Existing project

> 已收到 [文件名]（[一句话摘要]）。已并入【项目 A】的材料集，当前共 N 份。60 秒后将基于当前材料集开始分析；如需继续补充或调整任务，请直接发送。

### S2 — Potential new project

> 已收到 [文件名]（[一句话摘要]）。该材料与前序项目关联性不明确，可能属于新项目。请确认是前序项目补充材料还是新项目。

### S3 — Background material

> 已收到 [文件名]（[一句话摘要]）。当前看更像背景研究材料。请确认是否进入项目分析。

### S4 — First project batch

> 已收到 [文件名]（[一句话摘要]）。将作为新的分析任务开始收集材料。60 秒后将基于当前材料集开始分析。

### S5 — Multiple active projects

> 已收到 [文件名]（[一句话摘要]）。当前对话涉及多个项目，请确认该文件归属哪个项目。

## Runtime requirement

The exact timer / cron mechanism is runtime-specific and must not be hard-coded into the analytical skill.

If the runtime supports scheduled collection windows, record and clear the prior window before starting a new one.
