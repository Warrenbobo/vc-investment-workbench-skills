# Asset Validation

## 1. Required checks

- Every local `src`, CSS `url(...)`, and SVG external reference resolves from the HTML directory.
- No absolute machine-specific paths are present.
- No remote HTTP(S) asset, CDN, remote font, external stylesheet, or external script is referenced.
- All required files exist and are readable.
- Asset file names are neutral and do not disclose source company or project identity.
- Images preserve aspect ratio and required transparency.
- Large images are stored as local assets rather than unnecessarily Base64-embedded.
- Duplicate assets are deduplicated when safe.
- Orphan media and unapproved logo candidates are not included in the neutral base.

## 2. Asset path policy

Paths must be relative to the HTML file. Resolve paths after normalizing `.` and `..`; reject paths that escape the deliverable root. Symlink targets must also remain within the deliverable root.

## 3. Logo checks

- Neutral base contains `[LOGO]` and does not embed a source logo.
- PPTX candidates remain in staging until explicit user approval.
- PDF mode does not produce a logo candidate.
- A user-approved logo variant records its source and approval and does not overwrite the neutral base.

## 4. Result

Report `ASSET_PASS` only when all required local paths resolve and no prohibited external/absolute references remain. If a path is intentionally unresolved because the user must supply an image, use a neutral placeholder instead of leaving a broken link.
