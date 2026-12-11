# Universal AI Memory

A GitHub-native, portable memory repository for ChatGPT, Claude, and other AI assistants, including free-account workflows.

## Two-layer design

1. **Layer 1 — Universal Memory Format:** portable Markdown, JSON, and JSONL records. Any assistant can read, summarize, update, and export the same records without a paid API.
2. **Layer 2 — GitHub Memory Vault:** GitHub stores the canonical files, commit history, diffs, and rollback points. Updates are reviewed and committed by the user.

Designed for cross-AI migration and continuous, versioned updates. The base workflow does not assume background synchronization or unrestricted file uploads in free accounts.

## Memory domains

- Personal memory and durable context
- Preference summaries, separating explicit statements from inferences
- Tool-call summaries and reusable procedures
- Project context, milestones, and decisions
- Knowledge, research, and selected conversation history

## Quick start

1. Read [START_HERE.md](START_HERE.md) and [AI_INSTRUCTIONS.md](AI_INSTRUCTIONS.md).
2. Review the current [compact context pack](EXPORTS/CONTEXT_PACK.md), then update [PROFILE.md](PROFILE.md) and files under [CORE](CORE/).
3. Regenerate the pack with `python scripts/build_context_pack.py --max-chars 18000` after changing canonical memory files.
4. Give the core files or context pack to ChatGPT, Claude, or another assistant.
5. At the end of a session, use [the end-of-session prompt](PROMPTS/END_OF_SESSION.md) to generate an update proposal.
6. Review the proposal and diff; commit accepted changes to GitHub.

## Validation

- Sample memory, preference, and tool records are checked against JSON Schema.
- The update envelope template, non-empty memory event log, and tool-call log are schema-validated.
- GitHub Actions validates records, smoke-tests context-pack generation, and runs a synthetic provider-to-provider round-trip test.
- See [the example bundle](EXPORTS/EXAMPLE_BUNDLE.json) and [the update template](EXPORTS/UPDATE.template.json).

## Principles

- Stable record IDs across AI platforms.
- Every durable memory keeps provenance and timestamps.
- Explicit user statements are distinct from model inferences.
- Conflicts are preserved for review; no silent overwrites.
- Tool success is recorded only when an observed result exists.
- Git history is the change and rollback record.
- Never store passwords, API keys, access tokens, or private keys.

## Status

The portable format, initial user-approved memories and preferences, prompts, examples, published context pack, generator, and automated checks are in place. Synthetic migration tests pass. Real end-to-end import/export tests with ChatGPT Free and Claude Free remain pending. No background real-time synchronization is claimed.

See [ROADMAP.md](ROADMAP.md) and [ACCEPTANCE.md](ACCEPTANCE.md).
