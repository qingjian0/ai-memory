# Start Here

## First setup
1. Fill in `PROFILE.md`.
2. Add durable personal facts to `CORE/PERSONAL_MEMORY.md`.
3. Add preferences to `CORE/PREFERENCES.md`.
4. Add active projects to `PROJECTS/PROJECT_INDEX.md`.
5. Add observed tool operations to `TOOLS/TOOL_INDEX.md`.

## Context pack for any AI
Start with `PROFILE.md`, `CORE/USER_CONTEXT.md`, `CORE/PERSONAL_MEMORY.md`, `CORE/PREFERENCES.md`, `PROJECTS/PROJECT_INDEX.md`, and `TOOLS/TOOL_INDEX.md`. If a free account has limited context or upload quota, send compact Markdown files in parts.

## End-of-session update prompt
> Compare this conversation with the supplied Universal AI Memory files. Extract only durable and useful information. Separate explicit user statements from repeated behavior and model inference. Do not invent facts, tool calls, or outcomes. Detect duplicates and conflicts. Preserve existing IDs; assign IDs only to new records. Include source platform, source reference, timestamps, confidence, and proposed operation. Do not silently overwrite conflicting records. Return an update proposal following docs/UPDATE_PROTOCOL.md and exact file changes. Do not claim GitHub has been updated; only a committed change counts.

Review proposed changes, append accepted events to `HISTORY/MEMORY_EVENTS.jsonl`, update `HISTORY/CHANGELOG.md`, inspect the diff, and commit through GitHub.

## Migration
Download the repository ZIP or core files, give them to the destination AI, and tell it to preserve IDs and use the same update protocol.
