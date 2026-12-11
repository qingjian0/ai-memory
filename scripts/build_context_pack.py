#!/usr/bin/env python3
"""Build a compact, portable Markdown context pack from canonical memory files."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    "PROFILE.md",
    "AI_INSTRUCTIONS.md",
    "CORE/USER_CONTEXT.md",
    "CORE/PREFERENCES.md",
    "CORE/PERSONAL_MEMORY.md",
    "PROJECTS/PROJECT_INDEX.md",
    "TOOLS/TOOL_INDEX.md",
    "docs/UPDATE_PROTOCOL.md",
    "KNOWLEDGE/DECISIONS.md",
]
TRUNCATION = "\n\n[Context pack truncated at configured character limit.]\n"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=str(ROOT / "EXPORTS/CONTEXT_PACK.md"))
    parser.add_argument("--max-chars", type=int, default=18000)
    args = parser.parse_args()
    if args.max_chars < 500:
        parser.error("--max-chars must be at least 500")

    sections = [
        "# Universal AI Memory — Context Pack",
        "\nGenerated from canonical repository files. Preserve record IDs and provenance.\n",
    ]
    used = sum(len(part) for part in sections)
    for relative in SOURCES:
        path = ROOT / relative
        if not path.exists():
            continue
        body = path.read_text(encoding="utf-8").strip()
        if not body:
            continue
        section = f"\n---\n\n<!-- source: {relative} -->\n\n{body}\n"
        remaining = args.max_chars - used
        if remaining <= 0:
            break
        if len(section) > remaining:
            if remaining > len(TRUNCATION):
                sections.append(section[:remaining - len(TRUNCATION)] + TRUNCATION)
            else:
                sections.append(section[:remaining])
            break
        sections.append(section)
        used += len(section)

    result = "".join(sections)[:args.max_chars]
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(result, encoding="utf-8")
    print(f"Wrote {output} ({len(result)} characters; limit {args.max_chars})")

if __name__ == "__main__":
    main()
