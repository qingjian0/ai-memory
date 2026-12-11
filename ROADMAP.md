# Roadmap

## Phase 1 — Portable foundation
- [x] Establish repository and two-layer architecture.
- [x] Define personal memory, preferences, tools, projects, and decisions.
- [x] Define cross-AI update protocol.
- [x] Add JSON Schemas and validate representative records.
- [x] Add sample import/export bundle and update envelope template.
- [x] Add cross-AI operating instructions and end-of-session prompt.

## Phase 2 — Free-account portability
- [ ] Test ChatGPT Free manual import/export.
- [ ] Test Claude Free manual import/export.
- [ ] Verify IDs and record semantics survive a real provider migration.
- [x] Add a configurable compact context-pack generator.
- [x] Add synthetic round-trip checks for IDs, provenance, and evidence types.
- [ ] Test generated packs with real free-account upload and paste limits.

## Phase 3 — Reliable continuous updates
- [ ] Add duplicate detection and conflict test cases.
- [x] Add event history and reproducible export structure.
- [x] Add automated schema validation in GitHub Actions.
- [x] Smoke-test compact context-pack generation in GitHub Actions.
- [ ] Test non-empty event-history JSONL records and full update operations.

## Phase 4 — Optional automation
- [ ] Evaluate local scripts and supported connectors.
- [ ] Keep the manual GitHub workflow usable without paid APIs.

## Verified status (2026-12-11)
- GitHub Actions completed successfully: JSON Schema validation, context-pack generation, non-empty output check, and synthetic provider-to-provider round trip.
- The synthetic test preserves record IDs, provenance, and explicit/inferred evidence types through JSON export/import.
- This is a format-level simulation, not a live ChatGPT Free or Claude Free integration test.
