#!/usr/bin/env python3
"""Validate repository JSON examples and JSONL records against local schemas."""
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "SCHEMAS"

def load_json(path: Path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)

def validate(instance, schema_path: Path, label: str):
    schema = load_json(schema_path)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(validator.iter_errors(instance), key=lambda e: list(map(str, e.path)))
    if errors:
        for error in errors:
            location = ".".join(map(str, error.absolute_path)) or "<root>"
            print(f"FAIL {label} [{location}]: {error.message}")
        return False
    print(f"PASS {label}")
    return True

def validate_jsonl(path: Path, schema_path: Path):
    if not path.exists():
        return True
    ok = True
    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not raw.strip():
            continue
        try:
            record = json.loads(raw)
        except json.JSONDecodeError as exc:
            print(f"FAIL {path.relative_to(ROOT)}:{line_no}: invalid JSON: {exc}")
            ok = False
            continue
        ok = validate(record, schema_path, f"{path.relative_to(ROOT)}:{line_no}") and ok
    return ok

def main():
    ok = True
    bundle = load_json(ROOT / "EXPORTS/EXAMPLE_BUNDLE.json")
    for record in bundle["records"]["memory"]:
        ok = validate(record, SCHEMAS / "memory.schema.json", f"example memory {record['id']}") and ok
    for record in bundle["records"]["preferences"]:
        ok = validate(record, SCHEMAS / "preference.schema.json", f"example preference {record['id']}") and ok
    for record in bundle["records"]["tools"]:
        ok = validate(record, SCHEMAS / "tool.schema.json", f"example tool {record['id']}") and ok

    envelope = load_json(ROOT / "EXPORTS/UPDATE.template.json")
    # Replace placeholders only in fields required to be date-time/string values for validation.
    envelope["exported_by"] = "validator-example"
    envelope["exported_at"] = "2026-12-11T00:00:00Z"
    envelope["base_commit"] = "example-base-commit"
    envelope["operations"] = []
    ok = validate(envelope, SCHEMAS / "update.schema.json", "update envelope template") and ok

    ok = validate_jsonl(ROOT / "HISTORY/MEMORY_EVENTS.jsonl", SCHEMAS / "update.schema.json") and ok
    ok = validate_jsonl(ROOT / "TOOLS/TOOL_CALL_HISTORY.jsonl", SCHEMAS / "tool.schema.json") and ok
    if not ok:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
