#!/usr/bin/env python3
"""CI check: gcd-README.md Super Tool table is source-consistent with gcd-supertool-inventory-2026.json.
Asserts same tool set, and per-tool status(实测/推断) + external(✅/—) match. Exit 0 = pass."""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse_readme_table(path, start=None):
    rows = {}
    in_section = start is None
    for line in open(path, encoding="utf-8"):
        if start is not None:
            if start in line:
                in_section = True
                continue
            if not in_section:
                continue
        s = line.strip()
        if not (s.startswith("| **") or s.startswith("| ")) or "|" not in s:
            continue
        parts = [p.strip() for p in s.strip(" ").strip("|").split("|")]
        if len(parts) < 6:
            continue
        name = parts[0].replace("**", "").strip()
        if not re.fullmatch(r"[a-z_]+", name):
            continue
        status = parts[4].strip()
        external = parts[5].strip()
        rows[name] = {"status": status, "external": external}
    return rows


def main(argv):
    readme_paths = [os.path.join(ROOT, "reports/gcd-README.md"), os.path.join(ROOT, "README.md")]
    inv_path = os.path.join(ROOT, "reports/gcd-supertool-inventory-2026.json")
    inv = json.load(open(inv_path, encoding="utf-8"))
    tools = {t["id"]: t for t in inv["supertools"]}

    checks = []

    def ok(m):
        checks.append(("PASS", m))
        print("  PASS  " + m)

    def bad(m):
        checks.append(("FAIL", m))
        print("  FAIL  " + m)

    for rp in readme_paths:
        label = "reports/gcd-README" if "gcd-README" in rp else "README(main)"
        table = parse_readme_table(rp, start=None if "gcd-README" in rp else "## GCD（生成判别协同）")
        table_names = set(table)
        json_names = set(tools)
        ok("%s.same_tool_set" % label) if table_names == json_names else bad("%s.tool_set_mismatch" % label)
        for name, t in tools.items():
            row = table.get(name)
            if row is None:
                bad("%s.%s.missing_in_readme" % (label, name))
                continue
            exp = "实测" if t["status"] == "measured" else ("推断" if t["status"] == "inferred" else t["status"])
            ok("%s.%s.status(%s==%s)" % (label, name, row["status"], exp)) if row["status"] == exp else bad("%s.%s.status_mismatch" % (label, name))
            exp_ext = "✅" if t["external"] is True else "—"
            ok("%s.%s.external(%s==%s)" % (label, name, row["external"], exp_ext)) if row["external"] == exp_ext else bad("%s.%s.external_mismatch" % (label, name))

    all_ok = all(c[0] == "PASS" for c in checks)
    print("RESULT:", "PASS" if all_ok else "FAIL", "(%d/%d)" % (sum(1 for c in checks if c[0] == "PASS"), len(checks)))
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
