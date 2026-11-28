# Workflow Handoff：IC Content → Visual Design

## 1. Purpose

本文件只定义 `ic-deck-template-extraction` 与独立 `visual-design-template-extraction` 之间的工作流交接，不包含视觉设计提取方法、PPTX Master 解析、PDF 视觉解析、Logo 处理或 HTML 重建规则。

两个 Skill 必须能够独立运行。Handoff 是可选的工作流衔接，不构成运行时硬依赖，也不意味着本 Skill 可以执行 Visual Skill 的职责。

## 2. Handoff Trigger

| Trigger | 是否交接 | 授权状态 |
|---|---|---|
| 用户明确要求 content + visual | 是 | `authorized`；不再询问 |
| 用户笼统要求从 Slides 提取模板 | 内容模板通过 QA 后先询问；用户同意才交接 | `pending` → `authorized` / `declined` |
| 用户明确只要内容结构 | 否 | `not_requested` |
| 用户明确只要视觉设计 | 本 Skill 不执行；由路由器直接调用 Visual Skill | 依据用户原始明确请求 |
| 仅有 Doc Mode 输入，未明确要求视觉 | 否 | `not_applicable` |
| 用户明确要求从报告型文档提取视觉模板 | 不在本 Skill 内执行 | 提示需提供 PPTX 或幻灯片式 PDF |

不得将沉默、未回复或模糊表达解释为视觉提取授权。

## 3. Approval Prompt

仅当 `general_template` 请求的 Slides Mode 内容模板已完成并通过适用 QA 时，询问：

> 内容结构模板已完成。是否还需要额外提取原幻灯片的视觉设计，生成独立的 HTML 视觉模板及其图片资产？这将是另一项独立处理，不会改变刚完成的 Markdown 内容模板。

用户同意后设置 `visual_authorization: authorized`；拒绝后设置 `declined` 并结束交接。不要在本 Skill 中询问 Logo 处理方式；Logo 是 Visual Skill 的后续授权节点。

## 4. Handoff Contract

交接时传递以下内部结构。字段可按实际情况省略，不得编造文件引用或用户偏好。

```yaml
workflow_handoff:
  contract_version: "1.0"
  originating_skill: "ic-deck-template-extraction"
  target_skill: "visual-design-template-extraction"
  source_files:
    - file_ref: "<original source file reference>"
      source_format: "pptx | pdf_slides"
      scope: "all | user-defined scope"
  requested_outputs:
    - "visual_design_template"
  visual_authorization: "authorized | pending | declined | not_requested"
  output_language: "<language>"
  user_constraints: []
  source_slide_scope: "all"
  content_template_status: "passed | partial | not_run | not_applicable"
```

### Field rules

- `source_files` 必须引用原始 Slides 文件；不能只传 `ic_deck_template.md`。
- `source_format` 仅允许 `pptx` 或 `pdf_slides`。报告型 PDF 不可误标为 `pdf_slides`。
- `visual_authorization` 必须反映用户真实授权；`pending` / `declined` 不得启动 Visual Skill。
- `output_language` 与用户已确定的输出语言一致；若未确定，按原始语言规则处理，不重复询问。
- `user_constraints` 只传递与视觉模板有关的用户明确约束，不把内容提取推断伪装成用户要求。
- `content_template_status` 仅说明内容模板状态，不代表 Visual Skill 的 QA 状态。

## 5. Execution Independence

1. Combined 请求下，两个 Skill 可独立或并行执行；不要求 Visual Skill 等待内容模板完成。
2. General-template 路径下，必须先完成内容模板 QA，再询问用户；只有获批后才启动 Visual Skill。
3. Visual Skill 必须重新读取并检查原始源文件，独立建立其页面覆盖和视觉解析结果。
4. Visual Skill 不得把内容模板中的 `layout_guidance`、`information_hierarchy` 或 `format_reusability` 当作来源视觉设计证据。
5. 内容模板与视觉模板分别交付、分别 QA、分别版本化；任一方失败不应篡改另一方已通过的交付物。
6. 若目标 Skill 不可用，交付本 Skill 已完成的内容模板，并明确说明视觉部分未执行；不得在本 Skill 内模拟视觉提取。

## 6. Deliverable Boundary

- 本 Skill：`ic_deck_template.md`
- Visual Skill：`visual_design_template.html` + 相对路径 `assets/`
- 可选 Logo Variant：仅由 Visual Skill 在用户授权后生成。

Handoff 数据仅用于工作流协调，不进入用户可见的干净内容模板正文。
