# 卖点 · 一周试用清单 · 证据可追溯性核验（2026-08-29）

> 方法：每条对外卖点 / 试用项 → 一张**已过门禁核验**的证据文件 + 关键值；由 `scripts/check_claim_traceability_ci.py` 在门禁内自动复检（本轮 **11/11 PASS**，`GATE_RESULT: PASS`）。

## 主张 → 证据 → 核验状态

| # | 卖点 / 试用项 | 证据文件 | 关键值 | 门禁 |
|---|---|---|---|---|
| 1 | disc-gen 召回提升 | `gcd-indicator-provenance-2026.json` | `0.724` | ✅ PASS |
| 2 | 独立解析召回 | `gcd-indicator-provenance-2026.json` | `0.714` | ✅ |
| 3 | 轻量基线召回 | `gcd-indicator-provenance-2026.json` | `0.38` | ✅ |
| 4 | 波动阈值 | `gcd-refine-regression-2026.json` | `maxSideDeltaPx`(14) | ✅ |
| 5 | seed 可复现 | `gcd-refine-ci-sample-2026.json` | `30398a14` | ✅ |
| 6 | modelVersion | `gcd-refine-ci-sample-2026.json` | `deepseek-v4-flash` | ✅ |
| 7 | token 分开记账 | `gcd-refine-ci-sample-2026.json` | `44`(=output−reasoning) | ✅ |
| 8 | 对外基线（4 项 maclens） | `gcd-supertool-inventory-2026.json` | `maclens_describe`(第4项) | ✅ |
| 9 | 一周试用：detect→refine→record→archive | `gcd-content-production-sop-2026.md` | `gcd_refine` | ✅ |
| 10 | 一周试用：当月 json/md 归档 | `gcd-content-production-sop-2026.md` | `归档` | ✅ |
| 11 | 合并门禁 `gcd_ci_gate` | `scripts/gcd_ci_gate.sh` | `GATE_RESULT` | ✅ |

## 可追溯性结论
- 每一条**对外卖点**与**一周试用清单项**都回链到**已通过门禁核验**的证据文件，且关键值/字段在文件内**实际存在**（非仅提及）。
- 这些主张的全部数值，**其出处/口径/不确定性**已在 `gcd-indicator-provenance-2026.md` 标注并经交叉核验（`gcd-indicator-crosscheck-2026.*`）留痕。
- **一致**：卖点可追溯 → 可对外基于证据补充；超出上述证据的表述不得对外使用。

## 边界
- 主张仅限"召回提升"；**不作 mean_score 领先**；发布附 §4 边界声明（`gcd-industry-case-pr-2026.md`）。
