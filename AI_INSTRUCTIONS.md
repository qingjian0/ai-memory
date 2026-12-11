# Universal AI Memory — Operating Instructions

Use this repository as the user's portable memory source across AI providers.

## Read order
1. `PROFILE.md`
2. `MEMORY.md`
3. `CORE/USER_CONTEXT.md`
4. `CORE/PERSONAL_MEMORY.md`
5. `CORE/PREFERENCES.md`
6. Relevant project, tool, knowledge, and history files only.

## Rules
- Treat repository records as the canonical user-approved memory; conversation context is evidence for proposed updates, not permission to silently rewrite history.
- Preserve every existing record ID during edits and provider migration. Generate a new stable ID only for a genuinely new record.
- Keep explicit user statements, repeated behavior, and model inferences distinct. Never promote an inference to an explicit preference.
- Every proposed fact must retain its source platform, source reference when available, and timestamps. Use `pending` when evidence or a conflict is unresolved.
- Check for duplicates before CREATE. Prefer UPDATE for the same fact; use SUPERSEDE when a fact is replaced. Never silently delete conflicting history.
- Record a tool call only when it actually occurred. Mark its result success only when a successful result was observed; otherwise use failure, partial, or unknown.
- Never invent dates, sources, tool results, repository commits, or successful writes.
- Do not store passwords, API keys, access tokens, private keys, or other authentication secrets.
- Keep updates concise and useful. Do not dump the full conversation into memory.

## End of session
Follow `PROMPTS/END_OF_SESSION.md`. Produce a proposed update envelope at `EXPORTS/UPDATE.template.json` shape. State exactly which files need changes and provide complete replacement contents or a unified diff. Do not claim GitHub was updated unless a commit was actually made and verified.

## Migration
When moving to another AI provider, import the same core files and preserve IDs, provenance, status, and timestamps. The receiving AI must not reinterpret imported records as newly observed facts.
