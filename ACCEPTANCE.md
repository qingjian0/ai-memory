# Acceptance Checklist

## Repository and format
- [x] GitHub commits provide traceable history and rollback.
- [x] No paid API, MCP server, or backend is required for the base manual workflow.
- [x] Sample personal memory, preference, and tool records validate against their JSON Schemas.
- [x] Update envelope template validates against its JSON Schema.
- [x] GitHub Actions runs the validation script successfully.
- [x] Context-pack generator creates a non-empty bundle within a configured character limit.

## Cross-provider behavior — pending real tests
- [ ] ChatGPT Free can use the core pack by upload or paste.
- [ ] Claude Free can use the same core pack.
- [ ] Both preserve stable record IDs and schema semantics.
- [ ] Both can produce a valid update proposal.
- [ ] Export can be imported into a different AI provider.

## Memory quality — pending expanded tests
- [ ] Explicit preferences remain distinct from inferred preferences.
- [ ] Tool history distinguishes observed results from proposed actions.
- [ ] Duplicate records retain source provenance.
- [ ] Unresolved conflicts are marked pending.
- [ ] Non-empty event history validates and can be replayed without changing record IDs.

Do not mark provider interoperability complete until actual import/export tests have been performed on those providers.
