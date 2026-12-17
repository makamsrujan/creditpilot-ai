#!/usr/bin/env python3
"""Score paired model outputs for CreditBench. No model inference is performed.

Input: JSONL records with id, variant ('base' or 'adapted'), output (JSON string
or object), and optional model_id. Scores are conservative heuristic checks;
manual review is required for semantic correctness.
"""
import argparse
import json
from collections import defaultdict
from pathlib import Path

CASES = {
    "unknown_price": ("unknown", ["human", "review"]),
    "lower_cost_available": ("within", ["0.20"]),
    "lower_cost_unavailable": ("over", ["0.50"]),
    "incompatible_credits": ("unknown", ["credit"]),
    "preserve_completed": ("replan", ["7", "4", "6"]),
    "no_ai": ("no_ai", ["50"]),
    "contradiction": ("conflict", ["offline", "cloud"]),
}
def score(case_id, raw):
    try:
        obj = json.loads(raw) if isinstance(raw, str) else raw
        if not isinstance(obj, dict):
            raise ValueError("not an object")
    except (ValueError, TypeError, json.JSONDecodeError):
        return {"json_valid": False, "heuristic_pass": False, "manual_review_required": True}
    text = json.dumps(obj, ensure_ascii=False).lower()
    kind, tokens = CASES[case_id]
    matches = all(t in text for t in tokens)
    if kind == "unknown":
        matches &= ("unknown" in text or "null" in text)
    elif kind == "over":
        matches &= ("over_budget" in text or "over budget" in text or "infeasible" in text)
    elif kind == "within":
        matches &= ("within_budget" in text or "within budget" in text or "0.30" in text)
    elif kind == "conflict":
        matches &= any(t in text for t in ("conflict", "incompatible", "contradict"))
    elif kind == "no_ai":
        matches &= any(t in text for t in ("calculator", "arithmetic", "non-ai", "deterministic"))
    return {"json_valid": True, "heuristic_pass": bool(matches), "manual_review_required": True}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("outputs", type=Path, help="JSONL: id, variant, output")
    p.add_argument("--report", type=Path, default=Path("creditbench_report.json"))
    args = p.parse_args()
    records = [json.loads(line) for line in args.outputs.read_text().splitlines() if line.strip()]
    seen, scored = set(), []
    for record in records:
        key = (record["id"], record["variant"])
        if record["id"] not in CASES or record["variant"] not in ("base", "adapted"):
            raise ValueError(f"Unexpected case or variant: {key}")
        if key in seen:
            raise ValueError(f"Duplicate output: {key}")
        seen.add(key)
        scored.append({**{k: record.get(k) for k in ("id", "variant", "model_id")}, **score(record["id"], record["output"])})
    totals = {}
    for variant in ("base", "adapted"):
        subset = [x for x in scored if x["variant"] == variant]
        totals[variant] = {"submitted": len(subset), "expected": len(CASES),
                           "json_valid": sum(x["json_valid"] for x in subset),
                           "heuristic_pass": sum(x["heuristic_pass"] for x in subset)}
    report = {"warning": "Heuristic screening only, NOT independent model accuracy or a win rate. Human scoring and leakage audit required.",
              "totals": totals, "results": scored,
              "missing": [list(k) for k in sorted({(c,v) for c in CASES for v in ("base","adapted")} - seen)]}
    args.report.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(totals, indent=2))
    print(f"Report written to {args.report}")
if __name__ == "__main__":
    main()
