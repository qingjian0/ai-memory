# Universal Memory Update Protocol v0.1

## Operations
- CREATE: add a record with a new stable ID.
- UPDATE: amend a record while preserving its ID and recording the source.
- SUPERSEDE: mark the old record superseded and link the replacement.
- ARCHIVE: retain a record but exclude it from active context exports.
- RETRACT: mark an erroneous or withdrawn record; retain the audit event.
- MERGE: consolidate duplicates while retaining an ID mapping.

## Precedence and conflict handling
1. A newer explicit user statement takes precedence over an older inference.
2. Repeated behavior may support a preference but must not be mislabeled as explicit.
3. If evidence does not resolve a conflict, mark pending and preserve both sources.
4. Never invent dates, sources, confidence, tool calls, or outcomes.
5. Tool success requires an observed successful result.
6. Preserve IDs during provider migration.

Each proposed operation must include operation, record_type, record_id, source_platform, source_reference, and record content when applicable. Include base_commit when known. Canonical JSON shape: `../SCHEMAS/update.schema.json`.

Append accepted changes to `HISTORY/MEMORY_EVENTS.jsonl`, summarize them in `HISTORY/CHANGELOG.md`, inspect the diff, and commit to Git.
