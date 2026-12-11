# Start Here

## First setup
1. Fill in `PROFILE.md`.
2. Add durable personal facts to `CORE/PERSONAL_MEMORY.md`.
3. Add preferences to `CORE/PREFERENCES.md`.
4. Add active projects to `PROJECTS/PROJECT_INDEX.md`.
5. Add observed tool operations to `TOOLS/TOOL_INDEX.md`.

## Context pack for any AI
Start with `PROFILE.md`, `CORE/USER_CONTEXT.md`, `CORE/PERSONAL_MEMORY.md`, `CORE/PREFERENCES.md`, `PROJECTS/PROJECT_INDEX.md`, and `TOOLS/TOOL_INDEX.md`. For limited upload quotas, generate a compact bundle:

```bash
python scripts/build_context_pack.py --max-chars 18000
```

The default output is `EXPORTS/CONTEXT_PACK.md`. Adjust `--max-chars` to fit the target AI's context or upload limits. The generator uses a deterministic priority order and records source file paths.

## End-of-session update prompt
Use `PROMPTS/END_OF_SESSION.md`. Review the proposed update, append accepted events to `HISTORY/MEMORY_EVENTS.jsonl`, update `HISTORY/CHANGELOG.md`, inspect the diff, and commit through GitHub. Never claim a write or synchronization unless it was actually performed and verified.

## Migration
Download the repository ZIP or core files, give them to the destination AI, and tell it to preserve IDs, provenance, timestamps, and status. The destination AI must use the same update protocol.
