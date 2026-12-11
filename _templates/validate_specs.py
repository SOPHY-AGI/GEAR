"""Validate the GEAR v0.1.0 model specifications (stdlib only)."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {"schema_version", "identity", "scope", "classification", "review",
            "sources", "claims", "interfaces", "constraints", "artifacts"}
EVIDENCE = {"VERIFIED", "OBSERVED", "INFERRED", "PENDING"}

def unique_pairs(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate key: {key}")
        result[key] = value
    return result

def bad_constant(value):
    raise ValueError(f"non-JSON constant: {value}")

def validate(path):
    data = json.loads(path.read_text(encoding="utf-8"),
                      object_pairs_hook=unique_pairs, parse_constant=bad_constant)
    assert REQUIRED <= data.keys(), "missing root fields"
    assert data["schema_version"] == "0.1.0", "unsupported contract version"
    assert data["identity"]["model_id"], "missing model ID"
    groups = {}
    for group in ("sources", "claims", "interfaces", "constraints", "artifacts"):
        records = data[group]
        assert isinstance(records, list), f"{group} must be an array"
        ids = [r["id"] for r in records]
        assert all(isinstance(i, str) and i for i in ids), f"invalid ID in {group}"
        assert len(ids) == len(set(ids)), f"duplicate {group} IDs"
        groups[group] = set(ids)
    for group in ("claims", "constraints"):
        for row in data[group]:
            assert row["evidence"] in EVIDENCE, "invalid evidence"
            refs = row["source_refs"]
            assert set(refs) <= groups["sources"], "unresolved source"
            assert refs or row["evidence"] == "PENDING", "missing source"
            if group == "claims":
                assert {"property", "value", "unit", "applicability"} <= row.keys(), "incomplete claim"
                value = row["value"]
                assert value is not None or row["evidence"] == "PENDING", "unknown non-pending value"
                if isinstance(value, dict) and {"min", "max"} <= value.keys():
                    assert value["min"] <= value["max"], "reversed range"
            else:
                assert set(row["scope_refs"]) <= groups["interfaces"] | groups["claims"], "unresolved constraint scope"
                assert {"when", "assertion", "kind"} <= row.keys(), "incomplete constraint"
    for row in data["interfaces"]:
        assert set(row["claim_refs"]) <= groups["claims"], "unresolved interface claim"
        assert set(row["protocol_refs"]) <= groups["artifacts"], "unresolved protocol artifact"
        if row.get("parent_id"):
            assert row["parent_id"] in groups["interfaces"], "unresolved parent interface"
    for row in data["artifacts"]:
        assert set(row.get("source_refs", [])) <= groups["sources"], "unresolved artifact source"
    return data["identity"]["model_id"]

def main():
    files = sorted(ROOT.glob("*/*/SPEC.json"))
    expected = {p.parent for p in ROOT.glob("*/*/README.md")}
    failures = [f"missing: {p.relative_to(ROOT)}/SPEC.json" for p in sorted(expected - {p.parent for p in files})]
    ids = set()
    for path in files:
        try:
            model = validate(path)
            assert model not in ids, "duplicate model ID"
            ids.add(model)
            print("OK", path.relative_to(ROOT))
        except (AssertionError, KeyError, TypeError, ValueError, OSError) as exc:
            failures.append(f"{path.relative_to(ROOT)}: {exc}")
    for failure in failures:
        print("FAIL", failure, file=sys.stderr)
    print(f"{len(ids)}/{len(expected)} model specifications validated")
    return int(bool(failures) or not files)

if __name__ == "__main__":
    sys.exit(main())
