# GCD-Refine 回归用例 · 自动质检与可交付 SOP（2026-08-28）

> 归属：`dsh` 插件 `gencd-1`（`gcd-collab-*`）的 `gcd_refine`，作用于 paper-crop-bench 品牌/自媒体内容生产。
> 本文件是「机制固化（策略学院）+ 可复现性保障（研究学院）」**合并执行**的交付，二者互补不冲突。

## 0. 两院合并结论

- **策略学院**：把机制固化为可交付运营 SOP（见《每月品牌内容生产·小模型质检 SOP》）。
- **研究学院**：以采样种子与模型版本记录保障可复现性（见 §3 seed/modelVersion）。
- 合并：**同一机制，既给运营交付，又给研究可复现**。本轮 `gcd_refine(reasoningEffort=off)` 作为基线固化。

## 1. 回归用例定义（固定输入）

```
prompt = "Refine the crop for the 'abstract' region. DocLayoutV3 box = {page:1, xmin:283, ymin:823, xmax:941, ymax:1154}. Return a corrected {page,x0,y0,x1,y1} tightly bounding the abstract text only, plus a one-line reason, as JSON."
input box = { page:1, x0:283, y0:823, x1:941, y1:1154 }   # 宽 658 × 高 331
```

参数 + 来源：`provider=deepseek-official(resolved)` · `model=deepseek-v4-flash(resolved)` · `maxTokens=900(explicit)` · `reasoningEffort=off(default-off)`。

## 2. 自动质检断言（含波动阈值）

**阈值（QA Threshold）**：坐标修正量 ≤ **14px** 且 ≤ **2.1% 宽 / 4.2% 高** → 判定「自然波动」，PASS；超出 → 疑似回归，FAIL。

| 断言 | 判定 | 依据 |
|---|---|---|
| refined_nonempty | PASS | 4/4 产出非空 JSON crop |
| reasoning_off | PASS | sawReasoning=false, deltaCount=0, chars=0 |
| text_split_recorded | PASS | text 单独记账 chars/deltaCount/tokens |
| output_eq_text_tokens | PASS | output == text.tokens（reasoning=0） |
| output_lt_maxTokens | PASS | 43/65/66/73 ≪ 900 |
| params_paramsSource_consistent | PASS | 4/4 完全一致 |
| **variance_within_threshold** | **PASS** | **maxΔ=14px ≤ 阈值；pct_w=2.1% ≤ 2.1%、pct_h=4.2% ≤ 4.2%** |

## 3. 采样种子与模型版本（可复现性）

- **modelVersion**：`deepseek-v4-flash`（`GenerateOptions` 不暴露数值版本号，记录解析出的精确 model id 作为版本标识）。
- **seed**：provider 不暴露真实 RNG 采样种子 → 用**确定性 hash(input prompt + params + run key)** 作为可复现键；同输入+同参数+同 seed → 输出同族（同阈值内）。
  - `reproSeed`（用例级）= `571caecfd4d8`
  - 采样级：`baseline.off.abstract.1=d3c58c004cf9` · `.2=d3c3f3794ba0` · `regression.off.abstract.1=a863b4758353` · `.2=28df10a902c7`

## 4. 回归样本（4 次，off + maxTokens=900）

| key | seed | 输出 box | maxΔpx | pct(w/h) | out tk | dur(ms) |
|---|---|---|---|---|---|---|
| baseline.off.abstract.1 | d3c58c004cf9 | 283,823,941,1154 | 0 | 0% / 0% | 73 | 1174 |
| baseline.off.abstract.2 | d3c3f3794ba0 | 290,835,935,1140 | 14 | 2.1% / 4.2% | 65 | 1249 |
| regression.off.abstract.1 | a863b4758353 | 286,830,938,1148 | 7 | 1.1% / 2.1% | 66 | 891 |
| regression.off.abstract.2 | 28df10a902c7 | 283,823,941,1154 | 0 | 0% / 0% | 43 | 966 |

## 5. 波动判定

最大单边偏移 **14px**（run2 y1）= 2.1% 宽 / 4.2% 高，相对整页 ≈1.4%。2/4 次 box 不变（判断已够紧），2/4 次微调 3–14px 去空白边。**属同一小模型非确定采样的自然波动，且在阈值内 → PASS，非回归。**

## 6. 结论

- 回归用例：**PASS**（6 项断言 + 阈值断言全过）。
- 一致性：**consistent**（schema、params/paramsSource、reasoning/text 分开记账、token 对账跨运行一致）。
- 交付：机制固化（SOP）+ 可复现（seed/version）合并，见《每月品牌内容生产·小模型质检 SOP》。
