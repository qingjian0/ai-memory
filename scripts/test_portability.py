#!/usr/bin/env python3
"""Synthetic cross-provider round-trip checks; not a live provider integration test."""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "EXPORTS/EXAMPLE_BUNDLE.json"

def main():
    original = json.loads(BUNDLE.read_text(encoding="utf-8"))
    # Simulate provider A export -> neutral JSON -> provider B import.
    transferred = json.loads(json.dumps(original, ensure_ascii=False))
    assert transferred["format_version"] == original["format_version"]

    for domain in ("memory", "preferences", "tools"):
        before = {row["id"]: row for row in original["records"][domain]}
        after = {row["id"]: row for row in transferred["records"][domain]}
        assert before.keys() == after.keys(), f"IDs changed in {domain}"
        for record_id, old in before.items():
            new = after[record_id]
            assert new == old, f"record changed during transfer: {record_id}"
            assert new.get("source") == old.get("source"), f"provenance lost: {record_id}"

    preference = transferred["records"]["preferences"][0]
    assert preference["evidence_type"] == "explicit"
    tool = transferred["records"]["tools"][0]
    assert tool["result"] == "success"
    assert "Synthetic example only" in tool["result_summary"]

    # A migration must preserve stable IDs and must not convert inferences to explicit facts.
    inferred = copy.deepcopy(preference)
    inferred["id"] = "pref_example_inferred_001"
    inferred["evidence_type"] = "inferred"
    inferred["confidence"] = 0.6
    transferred["records"]["preferences"].append(inferred)
    round_trip = json.loads(json.dumps(transferred, ensure_ascii=False))
    inferred_after = next(x for x in round_trip["records"]["preferences"] if x["id"] == inferred["id"])
    assert inferred_after["evidence_type"] == "inferred"
    assert inferred_after["id"] == inferred["id"]

    print("PASS synthetic provider-to-provider round trip: IDs, provenance, and evidence types preserved")
    print("NOTE this is a local format test, not a live ChatGPT Free or Claude Free test")

if __name__ == "__main__":
    main()
