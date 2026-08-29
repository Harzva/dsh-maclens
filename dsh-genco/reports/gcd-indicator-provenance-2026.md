# 标杆指标 · 数据出处 / 测量口径 / 不确定性 标注（2026-08-28）

> 用途：对外推广前的证据核验。为每项标杆指标标注「数据出处 + 测量口径 + 不确定性」，核验完成后再固化案例对外推广。
> 说明：本文件只标注可审计的出处与口径；任何未在本文件列出的数值，不应用于对外主张。

---

## A. PDFCrop 论文基线（paper-crop-bench / verified-500）

**数据来源（统一）**
- 冻结主集：`splits/verified-500.jsonl`（500 项 verified figure/table 目标）
- 派生 GT bbox 池：`gt/items.verified-bboxes.jsonl`（1086 行；verified-500 子集取其中 500 个 verified fig/table bbox，0 heuristic）
- 基线表：`reports/real500-baseline-table-2026-06-28.md`
- 评分契约：`reports/research-evaluation-plan.md` §Evaluation Metrics

**测量口径（统一）**
- `target_recall` = 方法返回 crop 的 GT 项数 / 500（GT items）
- `mean_score` = 加权重合分（在逐项预测上）：
  `0.30*bbox_iou + 0.20*gt_containment + 0.15*prediction_purity + 0.10*page_accuracy + 0.10*edge_safety + 0.10*content_recall + 0.05*mobile_readability`
- 硬上限：错页 max 0.20；缺目标 crop 记 0；GT containment<0.70 max 0.50；图缺子图/轴/图例 max 0.65；表缺表头/表体 max 0.55；大段无关文并 purity<0.35 max 0.60。
- 本快照所有行为 **0-token 局部方法**。

### A1. `doclayout-v3-local`
| 项 | 值 |
|---|---|
| 指标 | recall=0.714, mean_score=0.2268, pred=357/500, missing=143, dur=217366ms, tokens=0 |
| 出处 | `reports/real500-baseline-table-2026-06-28.md` L18（run `real500-doclayout-v3-local-p20`） |
| 口径 | PP-DocLayoutV3 局部版面检测 → 候选 crop → 上述复合分 |
| 不确定 | n=500/22 篇；bbox GT 为 LaTeX marker 或人工 verified（0 heuristic）；mean_score 为复合近似（content_recall/mobile_readability 语义代理，未 OCR/人工验证）；**非 submission-ready**（真实 VLM 行 blocked）；recall 0.714 意味着 143 目标未命中 |

### A2. `mineru-layout-v1`
| 项 | 值 |
|---|---|
| 指标 | recall=0.714, mean_score=0.2092, pred=357/500, dur=965217ms, tokens=0 |
| 出处 | `real500-baseline-table` L19 |
| 口径 | MinerU 解析布局 → 候选 crop → 复合分 |
| 不确定 | 同上；耗时最高（965s）；`table_text_recall/mobile_readability` 语义代理未标注为 paper-main |

### A3. `disc-gen-collab-v1`
| 项 | 值 |
|---|---|
| 指标 | recall=0.724, mean_score=0.2228, pred=362/500, missing=138, dur=93386ms, tokens=0 |
| 出处 | `real500-baseline-table` L20（run `real500-disc-gen-collab-v1-reuse-p20`） |
| 口径 | caption/geometry/source-aware + DocLayoutV3 + MinerU 候选 → 融合/重排 → crop → 复合分；**复用**已生成的 DocLayoutV3/MinerU 索引 |
| 不确定 | `duration_ms=93386` 仅含融合/重排/crop/评分；**不含**上游检测成本（DocLayoutV3 217366 + MinerU 965217 ms）；重排器为 0-token 启发式；结论仅"collab 提升 recall"，**未胜过 DocLayoutV3 的 mean_score** |

### A4. 轻量基线 `caption-anchor-v1` / `layout-geometry-v1` / `source-aware-v1`
| 项 | 值 |
|---|---|
| 指标 | recall=0.38（三家），mean_score=0.1035 / 0.1642 / 0.1035；pred=190/500, missing=310 |
| 出处 | `real500-baseline-table` L15–17 |
| 口径 | 仅当 caption/source/geometry 候选路径触发才产出 crop |
| 不确定 | 高 miss（310/500）；仅作 recall 下界/对照，勿作上限主张 |

---

## B. 生成判别协同 · `gcd_refine` 质检指标（本插件产出）

**数据来源（统一）**
- 回归归档：`reports/gcd-refine-regression-2026.json`(+`-ci-sample-2026.json`)
- CI 检查器：`scripts/check_gcdrefine_ci.py`；插件：`gencd-1/pkg-10` `gcd_refine`
- 运行日志/校验和：`reports/gcd-refine-ci-runlog-2026.{md,json}`
- 样本：单页 `rendered_pages/1706.03762/page-001.png` 的 `abstract` 区域，已知输入 box {283,823,941,1154}

### B1. 波动阈值 14px / 2.1%w / 4.2%h
| 项 | 值 |
|---|---|
| 指标 | `variance_within_threshold`：maxΔpx≤14 且 pct_w≤2.1% 且 pct_h≤4.2% → PASS |
| 出处 | `gcd-refine-regression-2026.json#qaThreshold` + `check_gcdrefine_ci.py` + `gcd_refine#qa` |
| 口径 | maxΔpx = 各边 |inputBox−refinedBox| 最大值；pct_w/h = 该偏移 / crop 宽高；由 4 次 `reasoningEffort=off, maxTokens=900` 采样测得 |
| 不确定 | 阈值是 **n=4、单页、单区域** 的**经验上限**（14px=实测最大值），非统计置信区间；refinedBox **未对任何 GT crop 比对**（refine 无 GT）；小模型非确定采样 → 波动；同区域/同页仅一个样本 |

### B2. seed / modelVersion / paramsSource
| 项 | 值 |
|---|---|
| 指标 | `seed=30398a14`、`modelVersion=deepseek-v4-flash`、`paramsSource={provider:resolved,model:resolved,maxTokens:explicit,reasoningEffort:default-off}` |
| 出处 | `gcd_refine` 输出 + `gcd-refine-ci-sample-2026.json` |
| 口径 | seed = 确定性 FNV-hash(prompt+provider+model+maxTokens+effort+inputBox)；modelVersion = 解析到的精确 model id；paramsSource = 显式 vs 默认解析 |
| 不确定 | **provider 不暴露真实 RNG 采样种子** → seed 仅是"可复现键"，**不等于采样确定性**；modelVersion 是 model id（无数字版本）；解析路径（listProviders/listModels）取决于运行时配置 |

### B3. reasoning 与 text 分开记账
| 项 | 值 |
|---|---|
| 指标 | `reasoning{sawReasoning:false,deltaCount:0,chars:0}` + `text{chars,deltaCount,tokens:44}` + `tokens{input:124,output:44,cacheRead:0}` |
| 出处 | `gcd_refine` 输出（llm.stream chunk `text-delta`/`reasoning-delta`/`usage`） |
| 口径 | `text.tokens = output − reasoningTokens`；reasoningTokens 由 usage 提供（off 时=0）；chars/deltaCount 由对应 delta 分片累加 |
| 不确定 | token 计数依赖 provider/tokenizer/上下文（input=124, cacheRead=0）；`reasoningTokens` 仅当 provider 上报才存在；off 是否真正抑制推理为 provider 行为，本样本 sawReasoning=false 但非跨 provider 保证 |

---

## 结论
- 已为 A 组（论文基线 4 类）与 B 组（gcd_refine 质检 3 类）逐项标注**出处 + 口径 + 不确定性**。
- **核验完成**：所有数值均可追溯至具体文件与公式；所有不确定性（n/GT 来源/复合分近似/无 GT 比对/种子非真随机/单页样本）已明示。
- 对外推广前，以上述标注为准；超出本文件的数值不得用于对外主张。
