# 对外卖点一句话 + 一周试用清单（理据已锁定，2026-08-29）

> 依据：全部理据均可回链到**已过门禁核验**的证据（`reports/gcd-traceability-2026.md`，11/11 PASS）。只主张证据支持的内容；超出者不对外。

## 一、对外卖点（一句话）

> **生成是大脑，Super Tool 是万物。** 端侧论文版面裁剪 SuperTool：离线 OCR/分类/版面检测（maclens，零 token）+ 小模型精修（关思考 ≈8× 提速、单样本 44 token）+ **14px/2.1% 自动质检 + CI 复检 + 种子可复现**；判别协同把目标召回从 38% 提升到 **72%+**（仅主张召回提升，不作 mean_score 领先）。

**理据锁定**（每条 → 证据）：
| 卖点片段 | 锁定理据 → 证据文件 |
|---|---|
| 离线 OCR/分类/版面（零 token） | `maclens_*` 实测 + `inventory`；0-token 局部方法 → `indicator-provenance` |
| 小模型关思考 ≈8× 提速、44 token | `gcd_refine` off 1.2s vs 9.6s → `regression`/`ci-sample`(44) |
| 14px/2.1% 自动质检 | `qaThreshold` → `regression` |
| CI 复检 + 种子可复现 | `gcd_ci_gate` + `seed`/`modelVersion` → `ci-sample` |
| 召回 38%→72%+（仅召回） | `disc-gen 0.724` / `轻量 0.38` → `indicator-provenance`，**不作 mean_score 领先** |

## 二、一周试用清单

| 天 | 任务 | 可追溯到 |
|---|---|---|
| D1 | 装环境 + `gcd_detect backend=list` 盘点 SuperTool | `inventory` + `gcd-README` |
| D2 | 取一页 → `gcd_detect doclayout` 版面 bbox | `gcd_detect` + 版面用例 |
| D3 | `maclens_ocr/classify/document` 判别 | `maclens_*` 实测 |
| D4 | `gcd_refine(inputBox)` 精修 → 看 `qa.withinThreshold` + `seed`/`modelVersion` | `ci-sample`/`regression` |
| D5 | `gcd_evidence` 看证据累积；记 `reasoning`/`text` 分开记账 + token | `SOP`（分开记账） |
| D6 | 跑 `scripts/gcd_ci_gate.sh` 过 5 项门禁 | `gcd_ci_gate` + 5 检查器 |
| D7 | 归档当月 `json/md` + 对照 SOP §5 清单 | `SOP`（归档） |

**理据锁定**：7 项试用均可回链到 `SOP`/`CI 脚本`/`inventory`，且每步产出（seed/modelVersion/qa阈值/分开记账/归档）都在门禁内被验证。

## 三、发布门槛（先锁理据，再打标签）
- 理据已锁定且可追溯（11/11 PASS）。
- 仅主张召回提升；发布附 §4 边界声明（`gcd-industry-case-pr-2026.md`）。
- 门禁 5 项全过（`GATE_RESULT: PASS`）。
