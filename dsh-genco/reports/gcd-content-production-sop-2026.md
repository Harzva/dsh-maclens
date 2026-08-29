# 每月品牌内容生产 · 小模型质检 SOP（交付版 2026-08-28）

> 定位：把「生成判别协同」在小模型精修环节的**机制**固化为可交付的**运营 SOP**（策略学院主张），同时以**采样种子 + 模型版本**保障每次产出可复现（研究学院主张）。二者合并执行。

## 1. 适用与目标
- 适用：品牌/自媒体内容生产中的论文 → 图/表/公式/段落**精准裁剪**环节（`gcd_detect` 检测 → `gcd_refine` 校正）。
- 目标：让"低置信 crop 交给小模型精修"这条链路，**每次可质检、可复现、可交付**，且**推理消耗与文本产出分开记账**。

## 2. 生产流水线（每月轮跑）
```
[1] 取料   论文/页面  ->  gcd_detect(backend=doclayout|maclens_*) 检测候选 crop
[2] 判别   出干净事实(bbox+score) 入 gcd.evidence
[3] 精修   低置信 crop -> gcd_refine(reasoningEffort=off, maxTokens=900, 小模型)
          -> 分开归档 reasoning(推理消耗) 与 text(文本产出) + token/耗时
[4] 质检   坐标修正量 <= 14px 且 <=2.1%宽/4.2%高 -> PASS(自然波动)
          否则 FAIL -> 人工复核(疑似真实回归)
[5] 交付   通过质检的 crop 入库，供品牌内容生产使用；写入当月回归/质检记录
```

## 3. 自动质检断言（写进 JSON，可机检）
| 断言 | 规则 |
|---|---|
| refined_nonempty | 精修产出非空 |
| reasoning_off | `reasoningEffort=off` 生效（sawReasoning=false） |
| text_split_recorded | `text` 单独记账 chars/deltaCount/tokens |
| output_eq_text_tokens | output tokens == text tokens（reasoning=0） |
| output_lt_maxTokens | 未触顶 |
| params_paramsSource_consistent | provider/model/maxTokens/reasoningEffort 及来源(resolved/explicit/default-off)一致 |
| **variance_within_threshold** | **maxΔpx ≤ 14 且 pct_w ≤ 2.1% 且 pct_h ≤ 4.2%** → PASS |

## 4. 可复现性（研究学院）
- **modelVersion**：记录精确 model id（`deepseek-v4-flash`）。
- **seed**：provider 不暴露真采样种子 → 用**确定性 hash(prompt+params+runKey)** 作可复现键；同输入+同参数+同 seed → 输出同族（同阈值内）。
- **归档**：每次生产把 `seed` / `modelVersion` / `params` / `paramsSource` / `tokens` / `reasoning~text 拆分` / `maxΔpx` 写入当月 JSON。

## 5. 每月执行清单（Checklist）
- [ ] 当月样本跑 `gcd_detect` + `gcd_refine(off)`。
- [ ] 记录 `reasoning`(推理消耗) 与 `text`(文本产出) 分开归档 + token/耗时。
- [ ] 记录每个样本 `seed` 与 `modelVersion`。
- [ ] 跑 §3 断言（含 `variance_within_threshold`）。
- [ ] 阈值内 → 入库交付；阈值外 → 人工复核。
- [ ] 归档当月 `reports/gcd-*-<month>.json` + `.md`。

## 6. 参考基线
- 首条基线（2026-08-28）：4 样本全 PASS，maxΔ=14px=2.1%w/4.2%h，**自然波动**。
- 见 `reports/gcd-refine-regression-2026.md` + `gcd-refine-regression-2026.json`。

## 7. 分工（两校合并，不冲突）
| 学院 | 侧重 | 产出 |
|---|---|---|
| 策略学院 | 机制 → 运营 SOP | 本 SOP（每月清单、交付、质检） |
| 研究学院 | 种子/版本 → 可复现 | §4 seed/modelVersion 记录 + 回归档案 |
| 合并 | 同一机制两侧 | 既可交付，又可复现 |
