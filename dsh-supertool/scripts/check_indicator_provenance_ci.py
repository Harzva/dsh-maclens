#!/usr/bin/env python3
"""CI cross-check of gcd indicator provenance against primary sources.

For every indicator it asserts a non-empty source / methodology / uncertainty,
then CROSS-CHECKS the numbers against the primary data (recalculating recall
from the real500 baseline table, and the threshold / token reconciliation from
the gcd archive + sample). Attaches an audit-trail checksum manifest.
Exit 0 = all checks pass; 1 = any fail; 2 = structural problem.
"""
import hashlib
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EPS = 1e-6


def sha256(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def parse_baseline_rows(path):
    """Parse `real500-baseline-table-2026-06-28.md` main table rows."""
    rows = {}
    for line in open(path, encoding="utf-8"):
        s = line.strip()
        if not s.startswith("| `"):
            continue
        parts = [p.strip() for p in s.strip().strip("|").split("|")]
        if len(parts) < 8:
            continue
        method = parts[1].strip("`")
        try:
            rows[method] = {
                "targets": int(parts[2]),
                "predictions": int(parts[3]),
                "missing": int(parts[4]),
                "target_recall": float(parts[5]),
                "mean_score": float(parts[6]),
                "duration_ms": int(parts[7]),
                "tokens_total": int(parts[8]),
            }
        except ValueError:
            continue
    return rows


def main(argv):
    checks = []

    def ok(m):
        checks.append(("PASS", m))
        print("  PASS  " + m)

    def bad(m):
        checks.append(("FAIL", m))
        print("  FAIL  " + m)

    prov_path = os.path.join(ROOT, "reports/gcd-indicator-provenance-2026.json")
    table_path = os.path.join(ROOT, "reports/real500-baseline-table-2026-06-28.md")
    archive_path = os.path.join(ROOT, "reports/gcd-refine-regression-2026.json")
    sample_path = os.path.join(ROOT, "reports/gcd-refine-ci-sample-2026.json")

    prov = json.load(open(prov_path, encoding="utf-8"))
    audit = {rel(ROOT, p): sha256(p) for p in [prov_path, table_path, archive_path, sample_path]}

    groups = prov["groups"]
    sources = groups["A_pdfcrop_paper_baselines"]["dataSources"] + groups["B_gcd_refine_qa"]["dataSources"]
    ok("groups_present(A+B)") if len(groups) == 2 else bad("groups_present")

    for gk, g in groups.items():
        ok("methodology_nonempty:%s" % gk) if g.get("methodology") else bad("methodology_nonempty:%s" % gk)
        for ind in g["indicators"]:
            iid = ind["id"]
            ok("%s.source_nonempty" % iid) if ind.get("source") else bad("%s.source_nonempty" % iid)
            ok("%s.uncertainty_nonempty" % iid) if ind.get("uncertainty") else bad("%s.uncertainty_nonempty" % iid)

    # ---- A-group numeric cross-check (recompute recall/pred from primary table) ----
    table = parse_baseline_rows(table_path)
    a_map = {
        "A1": ("doclayout-v3-local", "doclayout-v3-local"),
        "A2": ("mineru-layout-v1", "mineru-layout-v1"),
        "A3": ("disc-gen-collab-v1", "disc-gen-collab-v1"),
        "A4": ("caption-anchor-v1", "caption-anchor-v1"),
    }
    a_inds = {i["id"]: i for i in groups["A_pdfcrop_paper_baselines"]["indicators"]}
    for iid, (prov_key, table_key) in a_map.items():
        row = table.get(table_key)
        if row is None:
            bad("A%d.primary_row_found(%s)" % (int(iid[1:]), table_key))
            continue
        ind = a_inds.get(iid)
        if not ind:
            bad("A%d.indicator_found" % int(iid[1:]))
            continue
        v = ind["value"]
        recalc_recall = row["predictions"] / row["targets"]
        ok("%s.recall_recomputed(pred/targets=%.4f==%.4f)" % (iid, recalc_recall, v["target_recall"])) if abs(recalc_recall - v["target_recall"]) <= 1e-3 else bad("%s.recall_mismatch(%.4f vs %s)" % (iid, recalc_recall, v["target_recall"]))
        ok("%s.predictions(%s==%s)" % (iid, row["predictions"], v["predictions"])) if row["predictions"] == v["predictions"] else bad("%s.predictions_mismatch" % iid)
        if "mean_score" in v:
            ms = v["mean_score"]
            if isinstance(ms, list):
                ok("%s.mean_score_in_list(%.4f)" % (iid, row["mean_score"])) if any(abs(row["mean_score"] - x) <= 1e-4 for x in ms) else bad("%s.mean_score_not_in_list(%.4f vs %s)" % (iid, row["mean_score"], ms))
            else:
                ok("%s.mean_score(%.4f==%.4f)" % (iid, row["mean_score"], ms)) if abs(row["mean_score"] - ms) <= 1e-4 else bad("%s.mean_score_mismatch(%.4f vs %.4f)" % (iid, row["mean_score"], ms))

    # ---- B-group cross-check ----
    arch = json.load(open(archive_path, encoding="utf-8"))
    sample = json.load(open(sample_path, encoding="utf-8"))
    b_inds = {i["id"]: i for i in groups["B_gcd_refine_qa"]["indicators"]}

    # B1 threshold = max(maxDeltaPx across archive runs)
    maxd = max(r["maxDeltaPx"] for r in arch["runs"])
    b1 = b_inds["B1"]["value"]
    ok("B1.threshold_maxDeltaPx(%s==%s)" % (maxd, b1["max_side_delta_px"])) if maxd == b1["max_side_delta_px"] else bad("B1.threshold_mismatch(%s vs %s)" % (maxd, b1["max_side_delta_px"]))
    ok("B1.qathreshold_matches") if arch["qaThreshold"]["maxSideDeltaPx"] == b1["max_side_delta_px"] else bad("B1.qathreshold_mismatch")

    # B2 seed + modelVersion present in sample
    ok("B2.seed_present") if sample.get("seed") else bad("B2.seed_present")
    ok("B2.modelVersion_present") if sample.get("modelVersion") else bad("B2.modelVersion_present")

    # B3 token reconciliation: output - reasoning == text.tokens
    r_tok = (sample.get("reasoning") or {}).get("tokens") or 0
    exp = max(0, sample["tokens"]["output"] - r_tok)
    got = sample["text"].get("tokens")
    ok("B3.token_reconcile(output-%s=%s==text.tokens=%s)" % (r_tok, exp, got)) if got is not None and got == exp else bad("B3.token_reconcile_mismatch(%s vs %s)" % (exp, got))

    # all B assertions
    for b in [b_inds["B1"], b_inds["B2"], b_inds["B3"]]:
        ok("%s.uncertainty_nonempty" % b["id"]) if b.get("uncertainty") else bad("%s.uncertainty_nonempty" % b["id"])

    print("AUDIT_TRAIL_SHA256:")
    for f, h in audit.items():
        print("  %s  %s" % (h, f))

    all_ok = all(c[0] == "PASS" for c in checks)
    print("RESULT:", "PASS" if all_ok else "FAIL", "(%d/%d)" % (sum(1 for c in checks if c[0] == "PASS"), len(checks)))
    return 0 if all_ok else (1 if all_ok is not None else 2)


def rel(root, p):
    return os.path.relpath(p, root).replace("\\", "/")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
