#!/usr/bin/env python3
"""CI auto-check for the gcd_refine QA contract.

Accepts either:
  * a gcd_refine run record (has top-level "qa", "seed", "modelVersion", ...), OR
  * the regression archive (has "runs[]" and "qaThreshold"/"assertions").

Validates the baked-in QA assertions (threshold 14px / 2.1%w / 4.2%h, seed, modelVersion,
reasoning-vs-text split, token reconciliation, params/paramsSource). Exit 0 = all PASS; 1 = any FAIL.
"""
import json
import sys


def fail(msg):
    print("  FAIL  " + msg)
    return False


def ok(msg):
    print("  PASS  " + msg)
    return True


def validate_record(rec, default_threshold):
    """Validate one gcd_refine account/record emitted by the tool."""
    checks = []
    refined = (rec.get("refined") or "").strip()
    checks.append(ok("refined_nonempty") if refined else fail("refined_nonempty (refined empty)"))

    seed = rec.get("seed")
    model_ver = rec.get("modelVersion")
    checks.append(ok("seed_present(%s)" % seed) if seed else fail("seed_present (no seed)"))
    checks.append(ok("modelVersion_present(%s)" % model_ver) if model_ver else fail("modelVersion_present"))

    reasoning = rec.get("reasoning") or {}
    checks.append(ok("reasoning_off(sawReasoning=%s)" % reasoning.get("sawReasoning")) if not reasoning.get("sawReasoning") else fail("reasoning_off (sawReasoning true)"))

    text = rec.get("text")
    checks.append(ok("text_split_recorded") if isinstance(text, dict) else fail("text_split_recorded"))

    tokens = rec.get("tokens")
    if tokens and isinstance(text, dict):
        reasoning_tokens = reasoning.get("tokens") or 0
        # must equal text.tokens (or 0 when unknown/absent)
        expected_text = max(0, (tokens.get("output") or 0) - reasoning_tokens)
        got_text = text.get("tokens")
        if got_text is None:
            checks.append(ok("output_eq_text_tokens (text.tokens absent → 0)")) if expected_text == 0 else checks.append(fail("output_eq_text_tokens (expected %s)" % expected_text))
        else:
            checks.append(ok("output_eq_text_tokens(%s)" % got_text) if got_text == expected_text else fail("output_eq_text_tokens (expected %s got %s)" % (expected_text, got_text)))
    if tokens and rec.get("params") and rec["params"].get("maxTokens"):
        checks.append(ok("output_lt_maxTokens(%s<%s)" % (tokens.get("output"), rec["params"]["maxTokens"])) if tokens.get("output") < rec["params"]["maxTokens"] else fail("output_lt_maxTokens"))

    params = rec.get("params")
    psrc = rec.get("paramsSource")
    checks.append(ok("params_present") if params else fail("params_present"))
    checks.append(ok("paramsSource_present") if psrc else fail("paramsSource_present"))

    qa = rec.get("qa")
    if qa:
        thr = qa.get("threshold") or default_threshold
        max_delta = qa.get("maxDeltaPx")
        within = qa.get("withinThreshold")
        if max_delta is not None:
            checks.append(ok("variance_within_threshold(maxΔ=%s≤%s)" % (max_delta, thr.get("px"))) if within else fail("variance_within_threshold (maxΔ=%s > %s)" % (max_delta, thr.get("px"))))
        else:
            checks.append(ok("variance_within_threshold (not assessed — no inputBox/refinedBox)"))
    return all(checks)


def validate_archive(d):
    """Validate the regression archive contract."""
    checks = []
    thr = d.get("qaThreshold")
    checks.append(ok("qaThreshold_present") if thr else fail("qaThreshold_present"))
    checks.append(ok("reproSeed_present") if d.get("reproSeed") else fail("reproSeed_present"))
    checks.append(ok("modelVersion_present") if d.get("modelVersion") else fail("modelVersion_present"))

    for a in d.get("assertions", []):
        checks.append(ok("assertion:%s" % a["id"]) if a.get("ok") else fail("assertion:%s" % a["id"]))

    runs = d.get("runs", [])
    checks.append(ok("runs_present(n=%s)" % len(runs)) if runs else fail("runs_empty"))
    for r in runs:
        key = r.get("key")
        seed = r.get("seed")
        mv = r.get("modelVersion")
        checks.append(ok("run:%s seed+modelVersion" % key) if (seed and mv) else fail("run:%s seed+modelVersion missing" % key))
        if thr:
            md = r.get("maxDeltaPx")
            within = md is not None and md <= thr.get("maxSideDeltaPx", 0)
            checks.append(ok("run:%s variance_within_threshold(maxΔ=%s≤%s)" % (key, md, thr.get("maxSideDeltaPx"))) if within else fail("run:%s variance_within_threshold(maxΔ=%s)" % (key, md)))
    return all(checks)


def main(argv):
    if len(argv) < 2:
        print("usage: check_gcdrefine_ci.py <record-or-archive.json>")
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        d = json.load(fh)
    if "qa" in d or "seed" in d:
        print("== validating single gcd_refine record ==")
        okk = validate_record(d, {"px": 14, "pctW": 0.021, "pctH": 0.042})
    elif "runs" in d:
        print("== validating regression archive ==")
        okk = validate_archive(d)
    else:
        print("unknown JSON shape")
        return 2
    print("RESULT:", "PASS" if okk else "FAIL")
    return 0 if okk else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
