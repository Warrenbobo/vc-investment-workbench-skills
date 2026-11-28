# Media Discovery and Inventory

## 1. Purpose

Discover image files in authorized project source and parsed directories, build an auditable inventory and associate image files with their source documents where possible.

## 2. Supported formats

### 2.1 Core raster formats

Prioritize:

- PNG
- JPG/JPEG
- WEBP
- TIFF/TIF
- BMP

### 2.2 Conditional formats

- SVG: include only when the runtime can safely render it for visual inspection. Preserve the original vector file path.
- GIF: include only when the runtime can inspect the relevant frame(s); record that it is animated and do not silently treat a single frame as the complete animation.
- HEIC/HEIF and other formats: include only when the runtime can decode them reliably.
- Corrupt, encrypted or unsupported files: record as unsupported/inaccessible discovery items when they fall within the requested scope; do not invent image content.

PDF, DOCX, PPTX and Markdown are source containers or parsed documents, not themselves image assets. Their embedded or extracted image objects may become assets.

## 3. Discovery procedure

1. Enumerate files recursively within resolved, authorized roots.
2. Respect exclusions and access controls supplied by the workspace.
3. Identify likely image files using file content/MIME inspection where available, not filename extension alone.
4. Record the actual path returned by the filesystem.
5. Capture file name, format/MIME type, file size, width, height and other available metadata.
6. Compute SHA-256 content hashes when supported.
7. Associate each image with a parser output, source document and page/locator when evidence supports the relationship.
8. Record unresolved associations rather than guessing.

Avoid treating thumbnails, temporary previews, cache files or duplicate parser intermediates as independent assets unless they are genuinely part of the user's requested media scope. Report any exclusion policy that materially affects coverage.

## 4. Source association

A source occurrence should preserve, where available:

- Image file path.
- Source document path and readable filename.
- Source artifact ID and version/revision.
- Source page number or page label.
- Markdown image reference, anchor or nearby source locator.
- Extraction/parser method.
- First-seen and last-seen timestamps.

Prefer explicit parser metadata, embedded-object relationships and stable artifact identifiers. A matching filename or nearby text alone is not proof of source identity.

If provenance cannot be established, retain the asset and mark its source association as unresolved. Do not drop it merely because its origin is unknown.

## 5. Inventory completeness

Report separately:

- Files enumerated.
- Candidate image files.
- Supported and decodable images.
- Unsupported/corrupt/inaccessible files.
- Exact duplicate file occurrences.
- Unique canonical image candidates.
- Assets with source-document association.
- Assets with unresolved provenance.

Do not claim that every visual object in every original source document has been extracted merely because every image file in the parsed directory has been enumerated. Source coverage is assessed separately under `progressive_extraction_and_coverage.md`.

## 6. Safety and integrity

- Never move, rename, overwrite or delete original source files.
- Do not execute embedded scripts or active content from SVG or other files.
- Do not traverse outside authorized roots through symlinks or path tricks unless the workspace explicitly authorizes it.
- Preserve paths exactly as returned by the runtime.
- If the same file is found through multiple authorized roots, record its occurrences and deduplicate by exact content when possible.
