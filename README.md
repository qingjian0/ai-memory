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

1. Read [START_HERE.md](START_HERE.md).
2. Fill in [PROFILE.md](PROFILE.md) and files under [CORE](CORE/).
3. Give the same core files to ChatGPT, Claude, or another assistant.
4. Ask the assistant for a proposed update using [the update protocol](docs/UPDATE_PROTOCOL.md).
5. Review the diff and commit accepted changes to GitHub.
6. Export the same records when migrating to another AI.

## Principles

- Stable record IDs across AI platforms.
- Every durable memory keeps provenance and timestamps.
- Explicit user statements are distinct from model inferences.
- Conflicts are preserved for review; no silent overwrites.
- Tool success is recorded only when an observed result exists.
- Git history is the change and rollback record.
- Never store passwords, API keys, access tokens, or private keys.

## Status

Repository foundation in progress. See [ROADMAP.md](ROADMAP.md) and [ACCEPTANCE.md](ACCEPTANCE.md).
