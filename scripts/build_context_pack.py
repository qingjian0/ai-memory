#!/usr/bin/env python3
"""Build a compact, portable Markdown context pack from canonical memory files."""
import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCES = [
    "PROFILE.md",
    "CORE/USER_CONTEXT.md",
    "CORE/PREFERENCES.md",
    "CORE/PERSONAL_MEMORY.md",
    "PROJECTS/PROJECT_INDEX.md",
    "TOOLS/TOOL_INDEX.md",
    "KNOWLEDGE/DECISIONS.md",
]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=str(ROOT / "EXPORTS/CONTEXT_PACK.md"))
    parser.add_argument("--max-chars", type=int, default=18000)
    args = parser.parse_args()
    if args.max_chars < 500:
        parser.error("--max-chars must be at least 500")

    sections = ["# Universal AI Memory — Context Pack",
                "\nGenerated from canonical repository files. Preserve record IDs and provenance.\n"]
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
            sections.append("\n[Additional files omitted due to context-pack size limit.]\n")
            break
        if len(section) > remaining:
            clipped = section[:max(0, remaining - 100)].rsplit("\n", 1)[0]
            sections.append(clipped + "\n\n[This and later content clipped by the context-pack size limit.]\n")
            break
        sections.append(section)
        used += len(section)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("".join(sections), encoding="utf-8")
    print(f"Wrote {output} ({output.stat().st_size} bytes; limit {args.max_chars} characters)")

if __name__ == "__main__":
    main()
