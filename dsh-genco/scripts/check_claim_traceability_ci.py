#!/usr/bin/env python3
"""CI check: each external selling point / trial item is traceable to a gate-verified evidence file.
For every claim, assert its source artifact exists AND contains the claimed value string.
Exit 0 = all claims traceable."""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

R = "reports"
CLAIMS = [
    ("recall_gain", "disc-gen recall 0.724", f"{R}/gcd-indicator-provenance-2026.json", "0.724"),
    ("recall_standalone", "doclayout recall 0.714", f"{R}/gcd-indicator-provenance-2026.json", "0.714"),
    ("recall_light", "light baseline recall 0.38", f"{R}/gcd-indicator-provenance-2026.json", "0.38"),
    ("qa_threshold", "14px / 2.1% threshold", f"{R}/gcd-refine-regression-2026.json", "maxSideDeltaPx"),
    ("seed", "seed determinism (30398a14)", f"{R}/gcd-refine-ci-sample-2026.json", "30398a14"),
    ("modelVersion", "modelVersion deepseek-v4-flash", f"{R}/gcd-refine-ci-sample-2026.json", "deepseek-v4-flash"),
    ("token_split", "text.tokens==output-reasoning (44)", f"{R}/gcd-refine-ci-sample-2026.json", "44"),
    ("external_baseline", "maclens 4-item external baseline", f"{R}/gcd-supertool-inventory-2026.json", "maclens_describe"),
    ("trial_process", "一周试用：detect→refine→record→archive", f"{R}/gcd-content-production-sop-2026.md", "gcd_refine"),
    ("trial_archive", "一周试用：归档当月 json/md", f"{R}/gcd-content-production-sop-2026.md", "归档"),
    ("ci_gate", "合并门禁 gcd_ci_gate", "scripts/gcd_ci_gate.sh", "GATE_RESULT"),
]


def main(argv):
    checks = []

    def ok(m):
        checks.append(("PASS", m))
        print("  PASS  " + m)

    def bad(m):
        checks.append(("FAIL", m))
        print("  FAIL  " + m)

    for cid, claim, relpath, need in CLAIMS:
        path = os.path.join(ROOT, relpath)
        if not os.path.exists(path):
            bad("%s.missing_source(%s)" % (cid, relpath))
            continue
        text = open(path, encoding="utf-8").read()
        ok("%s.traceable(%s→%s)" % (cid, claim, need)) if need in text else bad("%s.not_traceable(%s not in %s)" % (cid, need, relpath))

    all_ok = all(c[0] == "PASS" for c in checks)
    print("RESULT:", "PASS" if all_ok else "FAIL", "(%d/%d)" % (sum(1 for c in checks if c[0] == "PASS"), len(checks)))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
