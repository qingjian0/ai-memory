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
- [ ] Publish and test a compact context pack for limited upload quotas.

## Phase 3 — Reliable continuous updates
- [ ] Add duplicate detection and conflict test cases.
- [x] Add event history and reproducible export structure.
- [x] Add automated schema validation in GitHub Actions.
- [ ] Test non-empty event-history JSONL records and full update operations.

## Phase 4 — Optional automation
- [ ] Evaluate local scripts and supported connectors.
- [ ] Keep the manual GitHub workflow usable without paid APIs.

## Verified status (2026-12-11)
- GitHub Actions workflow Validate memory repository completed successfully on the initial validation commit.
- The CI job installed jsonschema and completed scripts/validate_memory.py successfully.
- This validates the committed sample records and update envelope template; it does not establish real ChatGPT Free or Claude Free interoperability.
