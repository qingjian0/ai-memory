# Universal AI Memory — Context Pack

Generated from canonical repository files. Preserve record IDs and provenance.

---

<!-- source: PROFILE.md -->

# Profile
- Preferred language: Simplified Chinese
- Time zone: {{not confirmed}}
- Long-term goals: {{not yet confirmed}}
- Current focus: Universal AI Memory — a GitHub-native, cross-provider memory repository
- Last reviewed: 2026-12-11

## Approved context
Wants one portable memory store that can be used by ChatGPT, Claude, and other AI assistants, including free accounts. The design is limited to a universal memory format and GitHub versioned storage. Memory categories include personal context, preferences, project information, and tool-call summaries.

---

<!-- source: CORE/USER_CONTEXT.md -->

# User Context
## Stable context
- Building a portable AI memory repository for use across ChatGPT, Claude, and other AI assistants.
- The base workflow should remain usable with free AI accounts and GitHub's normal repository interface.
- The memory system should cover personal memory, preference summaries, project context, and tool-call summaries.

## Working style
- Default response language: Simplified Chinese.
- For GitHub development, favor high-throughput batch operations and parallel independent work; preserve sequential dependencies for writes to the same branch.
- Report actual commits, test outcomes, and verified state rather than planned work as completed.

## Current priorities
- Universal AI Memory repository: portable formats, cross-provider update instructions, context-pack generation, and reliable GitHub version history. Reviewed 2026-12-11.

## Constraints
- Base workflow should not require paid APIs, a mandatory MCP server, or a separate backend.
- Do not claim automatic real-time synchronization; updates are proposed, reviewed, and committed.

## Unknown or unconfirmed
- Time zone preference and long-term personal goals have not been confirmed.

---

<!-- source: CORE/PREFERENCES.md -->

# Preference Summary

## pref_language_zh_001 — communication
- Preference: Use Simplified Chinese as the default language for conversations and project updates.
- Category: communication
- Evidence type: explicit
- Source: ChatGPT user response-language instructions, 2026-12-11
- Confidence: 1.0
- Created: 2026-12-11T08:44:45.667Z
- Updated: 2026-12-11T08:44:45.667Z
- Status: active

## pref_github_fast_batch_001 — workflow
- Preference: For GitHub development, prefer high-throughput batch operations and parallelize independent reads and writes where supported, while keeping dependent writes on the same branch sequential and verifying actual commit and test results.
- Category: workflow
- Evidence type: explicit
- Source: ChatGPT prior GitHub workflow preference, 2026-12-11
- Confidence: 1.0
- Created: 2026-12-11T08:44:45.667Z
- Updated: 2026-12-11T08:44:45.667Z
- Status: active

## pref_free_ai_github_native_001 — technical
- Preference: Prefer GitHub-native workflows that work with free AI accounts and do not require paid APIs, a mandatory MCP server, or a separate backend for the base workflow.
- Category: technical
- Evidence type: explicit
- Source: ChatGPT conversation: Universal AI Memory project setup, 2026-12-11
- Confidence: 1.0
- Created: 2026-12-11T08:44:45.667Z
- Updated: 2026-12-11T08:44:45.667Z
- Status: active

---

<!-- source: CORE/PERSONAL_MEMORY.md -->

# Personal Memory

## mem_universal_ai_memory_001 — Cross-provider AI memory repository
- Content: The user wants a portable personal AI memory repository that can be used across ChatGPT, Claude, and other AI assistants, including free-account workflows.
- Evidence: explicit
- Source platform: ChatGPT
- Source reference: ChatGPT conversation: Universal AI Memory project setup, 2026-12-11
- Created: 2026-12-11T08:44:45.667Z
- Updated: 2026-12-11T08:44:45.667Z
- Confidence: 1.0
- Status: active
- Tags: ai-memory, cross-provider, free-tier

## mem_universal_ai_memory_arch_001 — Two-layer architecture
- Content: The project uses two layers: a provider-neutral memory format using Markdown, JSON, and JSONL, plus GitHub as the canonical versioned storage layer.
- Evidence: explicit
- Source platform: ChatGPT
- Source reference: ChatGPT conversation: Universal AI Memory project setup, 2026-12-11
- Created: 2026-12-11T08:44:45.667Z
- Updated: 2026-12-11T08:44:45.667Z
- Confidence: 1.0
- Status: active
- Tags: architecture, github, portable-format

## mem_universal_ai_memory_updates_001 — Reviewed continuous updates
- Content: Memory updates should be portable and continuous through proposed changes reviewed and committed to GitHub; the base design is not background real-time synchronization.
- Evidence: explicit
- Source platform: ChatGPT
- Source reference: ChatGPT conversation: Universal AI Memory project setup, 2026-12-11
- Created: 2026-12-11T08:44:45.667Z
- Updated: 2026-12-11T08:44:45.667Z
- Confidence: 1.0
- Status: active
- Tags: update-protocol, version-control

---

<!-- source: PROJECTS/PROJECT_INDEX.md -->

# Project Index

## proj_universal_ai_memory_001 — Universal AI Memory
- Goal: Create a portable AI memory store that works across ChatGPT, Claude, and other AI assistants, including free-account workflows.
- Status: active
- Repository: https://github.com/qingjian0/ai-memory
- Current verified state: Two-layer architecture, Markdown/JSON/JSONL memory formats, update protocol, cross-AI instructions, sample bundle, JSON Schemas, GitHub Actions validation, compact context-pack generator, and synthetic migration test are committed. Latest verified CI run: 48747089083 (success).
- Key decisions: GitHub is the canonical versioned store; updates are reviewed and committed; no background real-time sync is claimed.
- Next actions:
  1. Test manual import/export with ChatGPT Free.
  2. Test manual import/export with Claude Free.
  3. Add duplicate and conflict test cases plus non-empty event replay.
  4. Refine the memory structure using actual cross-provider sessions.
- Last updated: 2026-12-11

---

<!-- source: TOOLS/TOOL_INDEX.md -->

# Tool Memory Index

## tool_github_repo_ops_001 — GitHub repository API
- Purpose: Create and update the Universal AI Memory repository files, then verify commit and CI results.
- Operation: create_file and update_file
- Input summary: Added cross-provider instructions, update templates, sample records, project/knowledge templates, validation scripts, context-pack generation, and GitHub Actions workflow.
- Result: success
- Observed result: GitHub returned commit SHAs for file writes; GitHub Actions run 48747089083 completed successfully with schema validation, context-pack generation, and synthetic portability tests.
- Reusable procedure:
  1. Read the current file and blob SHA before updating it.
  2. Create new files on the intended branch.
  3. Sequence dependent writes on the same branch.
  4. Verify returned commit SHAs and inspect the latest commit.
  5. Check the associated GitHub Actions run and job steps.
- Errors and fixes: No unresolved errors in this verified operation.
- Source platform/reference: ChatGPT / https://github.com/qingjian0/ai-memory/commit/43aad4823020c93272d532dcfc04b8f70dc62dfe
- Date: 2026-12-11

Never store credentials or secrets. A proposed action is not a successful tool call.
