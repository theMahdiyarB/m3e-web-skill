#!/usr/bin/env python3
"""Evidence-based M3E Web UI Audit Scorer.

Missing or empty evidence is NEVER treated as a pass.
Usage:
python scripts/score_design.py templates/review-evidence.json
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

WEIGHTS = {
"offline_integrity": {"weight": 15, "gate": True},
"hierarchy_and_restraint": {"weight": 15, "gate": False},
"m3e_tokens_and_components": {"weight": 20, "gate": False},
"motion_and_morphing": {"weight": 10, "gate": False},
"adaptive_and_rtl": {"weight": 15, "gate": False},
"states_and_recovery": {"weight": 10, "gate": False},
"accessibility_wcag_aa": {"weight": 15, "gate": True},
}

def score(evidence_doc: dict) -> dict:
categories = evidence_doc.get("categories", {})
total = 0.0
gate_failures = []
unverified = []
breakdown = {}

```
for key, meta in WEIGHTS.items():
    entry = categories.get(key, {})
    raw_status = str(entry.get("status", "unverified")).lower()
    evidence = str(entry.get("evidence", "")).strip()

    if raw_status in {"pass", "partial"} and not evidence:
        effective_status = "unverified_missing_evidence"
    else:
        effective_status = raw_status

    if effective_status == "pass":
        pts = meta["weight"]
    elif effective_status == "partial":
        pts = meta["weight"] * 0.5
    else:
        pts = 0.0
        if effective_status.startswith("unverified"):
            unverified.append(key)

    if meta["gate"] and effective_status != "pass":
        gate_failures.append(f"{key} ({effective_status})")

    total += pts
    breakdown[key] = {
        "status": effective_status,
        "points": pts,
        "max_points": meta["weight"],
        "release_gate": meta["gate"],
    }

verdict = "PASS" if (not gate_failures and total >= 85) else ("CONDITIONAL" if (not gate_failures and total >= 70) else "FAIL")
return {
    "score": round(total, 1),
    "max_score": 100,
    "verdict": verdict,
    "failed_release_gates": gate_failures,
    "unverified_categories": unverified,
    "breakdown": breakdown,
}

```

def main() -> int:
if len(sys.argv) < 2:
print("Usage: python scripts/score_design.py <evidence.json>", file=sys.stderr)
return 2
doc = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
result = score(doc)
print(json.dumps(result, indent=2))
return 0 if result["verdict"] == "PASS" else 1

if __name__ == "__main__":
raise SystemExit(main())
