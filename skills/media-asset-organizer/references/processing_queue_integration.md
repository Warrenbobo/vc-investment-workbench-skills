# Optional Processing Queue Integration

## 1. Purpose

Some project workspaces maintain a `queue.json` or equivalent file to track processing priority, waves, pending jobs, retry state or Tier A/B/C assignments. Such a queue is workflow state, not the canonical visual description of an image.

## 2. Authority boundary

- `media_asset_catalog.json` remains the canonical source for stable Image IDs, visual descriptions, classifications, entity links, intrinsic qualification and source occurrences.
- An existing project queue remains authoritative for its own processing-job fields only when its schema and authority are known.
- `media_library_manifest.json` remains authoritative for library-level run state and catalog/index synchronization.
- Do not create a second competing queue or copy queue status into canonical asset fields without an approved data contract.

## 3. v1.1 adapter rule

The v1.0 skill package did not define a `queue.json` schema. Therefore, the v1.1 base package does not guess or parse an arbitrary queue format.

At runtime:
1. If an established queue file exists, inspect its actual schema or load its documented contract.
2. Confirm that queue entries map to canonical `image_id` values or another stable key that can be resolved without filename guessing.
3. If the mapping is explicit and the queue contract is available, a harness/project-specific adapter may expose Tier, wave and queue status to retrieval.
4. If the schema or identity mapping is unavailable, report queue-derived filters as unavailable; do not invent a parser or infer Tier from folders/filenames.
5. Never overwrite or normalize the existing queue as a side effect of catalog indexing.

## 4. Retrieval behavior without an adapter

The base v1.1 SQLite index supports catalog-backed fields: asset/vision status, D01–D17, content type, intrinsic status, Memo/Deck value, entity relationships, source document type/year and source occurrences.

Tier/wave/queue-state filters are not promised by the base index unless an explicit queue adapter is configured. The Agent may still retrieve pending/unanalysed assets using catalog-backed processing statuses.

## 5. Future extension contract

A future adapter should:
- declare the queue schema/version;
- define a deterministic mapping from queue entry to `image_id`;
- expose only allowlisted fields such as processing tier, wave, queue status and retry count;
- report unmapped and duplicate queue entries;
- remain read-only by default;
- regenerate its JSON export when the canonical SQLite changes.

Do not add the adapter until the real queue schema is available for review.
