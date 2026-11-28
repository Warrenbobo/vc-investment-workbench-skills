# Vision Analysis Protocol

## 1. Purpose and mandatory requirement

Every unique canonical image that is marked as successfully analyzed must have been visually inspected using an available vision-capable model or tool.

The skill must explicitly request visual analysis. It must not assume that the main agent model is multimodal.

The agent harness owns model selection, routing, tool configuration and any delegation to a separate vision model. This skill is vendor-neutral and must not prescribe a specific model, provider, endpoint or API.

## 2. Capability discovery and fallback

At runtime:

1. Determine whether the main model can actually inspect image inputs.
2. If not, identify an available harness-supported image-understanding capability.
3. Invoke that capability with the actual image reference/path and relevant context.
4. Confirm that the result corresponds to the correct `image_id`.
5. If no vision capability is available, preserve the inventory record and set `vision_analysis_status: vision_analysis_blocked`.

Do not use OCR, filenames, directory names, nearby prose or parser captions as substitutes for visual inspection.

OCR and source text may supplement interpretation after or alongside visual inspection.

## 3. Analysis input contract

Provide, where available:

- `image_id`
- Actual image file reference/path
- File metadata and image dimensions
- Source document name/path
- Source page or locator
- Nearby source context, clearly distinguished from content visible in the image
- OCR text, clearly labelled as extracted text rather than visual observation

Do not pass a fabricated path or source identity.

## 4. Structured analysis output

Return a structured record containing:

| Field | Requirement |
|---|---|
| `title` | Concise, descriptive title |
| `content_type` | Chart, diagram, photograph, screenshot, table, map, illustration, logo, document page, composite, other or unknown |
| `main_subject` | Main depicted subject |
| `content_description` | Neutral description of what is visible |
| `observed_content` | Important directly visible objects, labels, numbers or relationships |
| `interpretation` | Bounded explanation of what the visual appears to communicate |
| `key_information` | Important readable information that may aid downstream retrieval |
| `context_description` | Relevant context, distinguishing source context from visual content |
| `evidence_role` | Direct evidence, explanatory, illustrative, management claim, third-party claim, marketing material, decorative or unknown |
| `readability` | High, medium, low, unreadable or unknown |
| `visual_quality` | High, medium, low or unknown |
| `limitations` | Specific uncertainty, cropping, resolution, missing labels or other caveats |

## 5. Observed versus interpreted versus uncertain

Keep three concepts separate:

- **Observed:** directly visible content. Example: three bars are labelled 2023, 2024 and 2025.
- **Interpreted:** a reasonable reading of the visual. Example: the chart appears to show increasing annual revenue.
- **Uncertain:** information that cannot be established. Example: the 2025 bar may be a forecast, but the chart does not label its status clearly.

Do not turn a source's assertion into a verified fact. A chart in a management presentation remains a management-presented chart unless independently verified elsewhere.

Do not infer hidden data, illegible labels, missing denominators, chart units, dates or causal relationships.

## 6. OCR and visible text

OCR may help capture dense chart labels, table cells or screenshots. When OCR is used:

- Preserve uncertainty for low-confidence or clipped text.
- Do not silently repair ambiguous numbers or units.
- Do not infer a missing denominator or period.
- Do not treat OCR output as proof that the image was visually inspected.
- Prefer concise decision-relevant visible text over copying every word in a dense image.

## 7. Batch analysis

Batch processing is allowed when the harness supports it, provided:

- Every image has a stable identifier in the request.
- Each output is explicitly mapped to its image ID.
- No image is omitted from the batch result without an exception record.
- Source context for one image is not attributed to another.
- Each unique canonical image receives an individual structured result.

Batching is an execution optimization, not permission to skip image-level analysis.

## 8. Status values

Use:

- `completed` — actual visual inspection completed and structured results persisted.
- `vision_analysis_blocked` — no usable vision capability or invocation failed.
- `unreadable_after_review` — the image was opened/inspected but content could not be read adequately.
- `unsupported_format` — no available decoder/rendering capability supports the file.
- `corrupt_or_inaccessible` — the file cannot be opened or accessed.
- `pending` — analysis has not yet been attempted.

A blocked or pending record must not receive fabricated descriptions, classification or Memo/Deck scores. Existing metadata may be retained, but must be labelled as unverified metadata rather than visual findings.

## 9. Persistence and privacy

Persist structured results only. Do not store raw hidden chain-of-thought, internal model reasoning traces, private scratch work or verbose prompt/response logs.

Store concise observed content, bounded interpretation, key information, assessment results and limitations. Do not store unrelated personal data about people depicted in images.

## 10. Completion rule

An image may be marked `vision_analysis_status: completed` only when the actual image was visually inspected and the structured result was successfully associated with the correct asset. OCR-only or filename-only records do not satisfy this requirement.
