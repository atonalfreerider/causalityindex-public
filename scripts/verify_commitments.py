#!/usr/bin/env python3
"""Zero-dependency cryptographic verifier for all public CausalityIndex SHA-256 commitments."""
from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path


def verify_all(repo_root: Path) -> dict:
    commit_dir = repo_root / "commitments"
    manifests = [
        commit_dir / "COMMITMENTS.sha256",
        commit_dir / "register" / "2026-12.sha256",
        commit_dir / "stops" / "PLAN.sha256",
    ]
    results = {}
    all_ok = True
    for mp in manifests:
        checked = 0
        mismatched = []
        missing = []
        for raw in mp.read_text(encoding="utf-8").splitlines():
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            expected = parts[0].lower()
            rel = line.split(None, 1)[1].strip().lstrip("*")
            target = mp.parent / rel
            checked += 1
            if not target.exists():
                missing.append(rel)
                continue
            actual = hashlib.sha256(target.read_bytes()).hexdigest().lower()
            if actual != expected:
                mismatched.append({"file": rel, "expected": expected, "actual": actual})
        ok = checked > 0 and not missing and not mismatched
        all_ok = all_ok and ok
        results[str(mp.relative_to(repo_root))] = {
            "verified": ok,
            "checked_files": checked,
            "missing": missing,
            "mismatched": mismatched,
        }
    return {"all_commitments_verified": all_ok, "manifests": results}


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    res = verify_all(root)
    print(json.dumps(res, indent=2))
    sys.exit(0 if res["all_commitments_verified"] else 1)
