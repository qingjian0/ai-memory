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
