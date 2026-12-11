# Roadmap

## Phase 1 — Portable foundation
- [x] Establish repository and two-layer architecture.
- [x] Define personal memory, preferences, tools, projects, and decisions.
- [x] Define cross-AI update protocol.
- [x] Add JSON Schemas and validate representative records.
- [x] Add sample import/export bundle and update envelope template.
- [x] Add cross-AI operating instructions and end-of-session prompt.
- [x] Seed initial user-approved project memories, explicit preferences, and a verified tool procedure.

## Phase 2 — Free-account portability
- [ ] Test ChatGPT Free manual import/export.
- [ ] Test Claude Free manual import/export.
- [ ] Verify IDs and record semantics survive a real provider migration.
- [x] Add a configurable compact context-pack generator and publish the first generated pack.
- [x] Add synthetic round-trip checks for IDs, provenance, and evidence types.
- [ ] Test generated packs with real free-account upload and paste limits.

## Phase 3 — Reliable continuous updates
- [ ] Add duplicate detection and conflict test cases.
- [x] Add event history and reproducible export structure.
- [x] Add automated schema validation in GitHub Actions.
- [x] Validate non-empty memory-event and tool-call JSONL records.
- [x] Smoke-test compact context-pack generation in GitHub Actions.
- [ ] Test event replay, duplicate handling, conflict resolution, and full update lifecycle.

## Phase 4 — Optional automation
- [ ] Evaluate local scripts and supported connectors.
- [ ] Keep the manual GitHub workflow usable without paid APIs.

## Verified status (2026-12-11)
- GitHub Actions run 48747719744 completed successfully: JSON Schema validation, non-empty memory-event and tool-call logs, context-pack generation, and synthetic provider-to-provider round trip.
- The initial repository memory now contains three personal/project memory records, three explicit preferences, and one verified GitHub tool procedure.
- A current 11,009-character context pack, including cross-AI instructions and update protocol, is published at EXPORTS/CONTEXT_PACK.md.
- This remains a format-level simulation, not a live ChatGPT Free or Claude Free integration test.
