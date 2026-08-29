#!/usr/bin/env python3
"""CI check: Super Tool inventory is annotated (measured/inferred, external baseline) and the
external baseline is exactly the 4 maclens items. Exit 0 = pass."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(argv):
    path = os.path.join(ROOT, "reports/gcd-supertool-inventory-2026.json")
    d = json.load(open(path, encoding="utf-8"))
    checks = []

    def ok(m):
        checks.append(("PASS", m))
        print("  PASS  " + m)

    def bad(m):
        checks.append(("FAIL", m))
        print("  FAIL  " + m)

    expected_baseline = {"maclens_ocr", "maclens_classify", "maclens_document", "maclens_describe"}
    ok("external_baseline_is_4_maclens") if set(d["external_baseline"]) == expected_baseline else bad("external_baseline_mismatch(%s)" % d["external_baseline"])

    tools = d["supertools"]
    ok("supertools_present(n=%s)" % len(tools)) if len(tools) >= 8 else bad("supertools_present")

    for t in tools:
        i = t["id"]
        ok("%s.status(%s)" % (i, t["status"])) if t.get("status") in ("measured", "inferred") else bad("%s.status_invalid" % i)
        ok("%s.external_bool" % i) if isinstance(t.get("external"), bool) else bad("%s.external_not_bool" % i)
        ok("%s.type+access" % i) if (t.get("type") and t.get("access")) else bad("%s.type/access_missing" % i)

    # exactly the external_baseline entries are external=true
    ext_true = {t["id"] for t in tools if t.get("external") is True}
    ok("external_true_set_matches_baseline") if ext_true == expected_baseline else bad("external_true_mismatch(%s)" % sorted(ext_true))

    # all external-baseline entries measured
    for t in tools:
        if t.get("external") is True:
            ok("%s.measured_for_external" % t["id"]) if t.get("status") == "measured" else bad("%s.not_measured" % t["id"])

    ok("brain_present") if d.get("brain") else bad("brain_present")

    all_ok = all(c[0] == "PASS" for c in checks)
    print("RESULT:", "PASS" if all_ok else "FAIL", "(%d/%d)" % (sum(1 for c in checks if c[0] == "PASS"), len(checks)))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
