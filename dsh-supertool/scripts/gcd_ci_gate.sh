#!/usr/bin/env bash
# gcd CI gate: run ALL QA checks in one pipeline; exit 0 only if all pass.
set -u
B="$(cd "$(dirname "$0")/.." && pwd)"
fail=0

echo "===== [1/3] gcd-refine QA contract (14px/2.1% threshold, seed, modelVersion) ====="
python3 "$B/scripts/check_gcdrefine_ci.py" "$B/reports/gcd-refine-regression-2026.json" || fail=1

echo ""
echo "===== [2/3] indicator provenance cross-check (source/methodology/uncertainty + recompute + audit trail) ====="
python3 "$B/scripts/check_indicator_provenance_ci.py" "$B/reports/gcd-indicator-provenance-2026.json" || fail=1

echo ""
echo "===== [3/4] Super Tool inventory (measured/inferred + 4-item maclens external baseline) ====="
python3 "$B/scripts/check_supertool_inventory_ci.py" "$B/reports/gcd-supertool-inventory-2026.json" || fail=1

echo ""
echo "===== [4/5] README table <-> inventory source-consistency ====="
python3 "$B/scripts/check_readme_inventory_consistency_ci.py" || fail=1

echo ""
echo "===== [5/5] external selling-point / trial-item evidence traceability ====="
python3 "$B/scripts/check_claim_traceability_ci.py" || fail=1

echo ""
echo "GATE_RESULT: $([ "$fail" -eq 0 ] && echo PASS || echo FAIL)"
echo "EXIT: $fail"
exit "$fail"
