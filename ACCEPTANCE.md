# Acceptance Checklist

## Repository and format
- [x] GitHub commits provide traceable history and rollback.
- [x] No paid API, MCP server, or backend is required for the base manual workflow.
- [x] Sample personal memory, preference, and tool records validate against their JSON Schemas.
- [x] Update envelope template validates against its JSON Schema.
- [x] Non-empty memory-event and tool-call JSONL files validate in GitHub Actions.
- [x] Context-pack generator creates a non-empty bundle within a configured character limit.
- [x] A compact context pack is published for immediate import into another AI.
- [x] Synthetic export/import test preserves stable IDs, provenance, and evidence types.

## Cross-provider behavior — pending real tests
- [ ] ChatGPT Free can use the core pack by upload or paste.
- [ ] Claude Free can use the same core pack.
- [ ] Both preserve stable record IDs and schema semantics in actual sessions.
- [ ] Both can produce a valid update proposal.
- [ ] Export can be imported into a different AI provider in a real session.

## Memory quality — pending expanded tests
- [ ] Explicit preferences remain distinct from inferred preferences in live updates.
- [ ] Tool history distinguishes observed results from proposed actions in live use.
- [ ] Duplicate records retain source provenance.
- [ ] Unresolved conflicts are marked pending.
- [ ] Event replay, duplicate handling, conflict resolution, and the full update lifecycle pass tests.

Do not mark provider interoperability complete until actual import/export tests have been performed on those providers.
