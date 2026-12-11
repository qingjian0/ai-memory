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
