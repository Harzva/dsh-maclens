# dsh-supertool · 生成协同万物 (Generative-Collaborates-Everything)

> **生成是大脑，Super Tool 是万物。** 大模型只做规划，判别/小模型产出**可验证证据**，记忆累积状态，再让大脑继续规划。
> 本目录是 **dsh-maclens 仓库**内的生成判别协同（GCD）模块：Super Tool 盘点 / 判别超工具 / 小模型精修 / 自动质检与 CI 门禁 / 行业案例。

## 一句话卖点
端侧论文版面裁剪 SuperTool：离线 OCR/分类/版面检测（maclens，零 token）+ 小模型精修（关思考 ≈8× 提速、单样本 44 token）+ **14px/2.1% 自动质检 + CI 复检 + 种子可复现**；判别协同把目标召回从 38% 提升到 **72%+**（仅主张召回提升）。

## Super Tool 盘点
`实测`=已运行取得真实输出；`推断`=注册/未接入；`✅`=对外基线（仅 4 项）。同源：`reports/gcd-supertool-inventory-2026.json`。

| Super Tool | 类型 | 做什么 | 接入 | 实测/推断 | 对外 |
|---|---|---|---|---|---|
| **maclens_ocr** | 判别(本地 Vision) | OCR 文字+置信度+bbox｜离线/无key | `gcd_detect maclens_ocr` | 实测 | ✅ |
| **maclens_classify** | 判别(本地 Vision) | 图片类型 document/printed_page/screenshot/chart/diagram | `gcd_detect maclens_classify` | 实测 | ✅ |
| **maclens_document** | 判别(本地 Vision) | 页面 OCR + 左右栏版面 | `gcd_detect maclens_document` | 实测 | ✅ |
| **maclens_describe** | 判别(本地 Vision) | 一次全给 OCR+classify+faces+layout | `gcd_detect maclens_describe` | 实测 | ✅ |
| maclens_faces | 判别(本地 Vision) | 人脸检测(框+计数) | `gcd_detect maclens_faces` | 实测 | — |
| doclayout | 判别(DocLayout-YOLO) | 版面 bbox：图/表/公式/标题/摘要/脚注+score | `gcd_detect doclayout` | 实测 | — |
| gcd_discern | 判别(文本) | 分类/抽取/度量；可 `registerBackend` 接真模型 | `gcd_discern kind=…` | 实测 | — |
| gcd_refine | 小模型(off) | 低置信 crop 精修；记 seed/modelVersion/qa 阈值 | `gcd_refine` | 实测 | — |

## 质检与 CI
- 波动阈值 `maxΔpx≤14 && pct_w≤2.1% && pct_h≤4.2%` → PASS。
- 每样本记 `seed`/`modelVersion`/`paramsSource`；`reasoning` 与 `text` **分开记账** + token/耗时。
- 门禁 `scripts/gcd_ci_gate.sh`（5 项：gcd 契约 / 指标出处交叉核验 / SuperTool 盘点 / README↔inventory 同源 / 卖点可追溯），全部 PASS。

## 文件
| 路径 | 内容 |
|---|---|
| `reports/gcd-README.md` | 展示版 README（完整） |
| `reports/gcd-supertool-inventory-2026.json` | Super Tool 盘点（实测/推断 + 对外基线） |
| `reports/gcd-indicator-provenance-2026.{md,json}` | 指标出处/口径/不确定性 |
| `reports/gcd-indicator-crosscheck-2026.{md,json}` | 口径交叉核验 + 校验和留痕 |
| `reports/gcd-refine-regression-2026.{md,json}` | gcd_refine 回归基线 |
| `reports/gcd-traceability-2026.md` | 卖点/一周试用证据可追溯 |
| `reports/gcd-selling-point-trial-2026.md` | 对外卖点一句话 + 一周试用清单 |
| `reports/gcd-industry-case-pr-2026.md` | 行业量化案例 + PR 素材（含 §4 边界） |
| `reports/gcd-content-production-sop-2026.md` | 每月品牌内容生产 SOP |
| `reports/gcd-release-notes-2026.md` | Release notes v0.1.0 |
| `scripts/check_*.py` · `scripts/gcd_ci_gate.sh` · `.github/workflows/gcd-refine-ci.yml` | CI 检查器 + 自动复检 |

## 边界声明（对外须附带）
指标 n=500/22 篇、GT=LaTeX marker/人工 verified；`mean_score` 为加权重合分（含未 OCR 验证语义代理）；`disc-gen` 耗时不含上游；精修阈值为 n=4/单页经验上限、refinedBox 未与 GT crop 比对、种子为可复现键；**仅主张召回提升，不作 mean_score 领先**。详见 `reports/gcd-indicator-provenance-2026.md`。
