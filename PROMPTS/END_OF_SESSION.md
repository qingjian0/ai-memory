# End-of-session update prompt

Read `AI_INSTRUCTIONS.md`, `docs/UPDATE_PROTOCOL.md`, and the relevant memory files before proposing changes.

Review this conversation and identify only durable, future-useful information.

1. Separate explicit user statements from repeated behavior and model inference.
2. Check existing records for duplicates and conflicts.
3. Preserve existing IDs. Assign new IDs only to new records.
4. Keep provenance: source platform, conversation/reference if available, and timestamps. Do not fabricate missing values.
5. Record tool calls only if they actually ran; record outcomes only when observed.
6. Choose CREATE, UPDATE, SUPERSEDE, ARCHIVE, RETRACT, or MERGE according to the protocol.
7. Mark unresolved or contradictory information as pending; do not overwrite it.
8. Output a valid JSON update envelope matching `SCHEMAS/update.schema.json`.
9. For each operation, explain the evidence and the exact target file. Include complete proposed file content or a unified diff.
10. Summarize what changed, what remains uncertain, and what the user must review.

Do not claim that a GitHub commit, file upload, or synchronization happened unless the operation was actually performed and verified.
