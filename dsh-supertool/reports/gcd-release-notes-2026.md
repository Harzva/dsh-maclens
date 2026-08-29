# GCD Release Notes v0.1（已过门禁交付）

> 生成判别协同（Generative-Collaborates-Everything）· 论文版面精准裁剪 · dsh 插件 `gencd-1`
> Commit: `a0982e7` | 门禁：`GATE_RESULT: PASS`（4 项 CI 检查全过，exit 0）

## 交付内容
- **Super Tool 盘点**（`gcd_detect backend=list`）：maclens_* 5 项 + doclayout + gcd_discern + gcd_refine；对外基线 = **maclens_ocr/classify/document/describe 四项**。
- **gcd_refine**：`reasoningEffort=off` 小模型精修，产出修正 box，**14px/2.1% 波动阈值** + `seed`/`modelVersion`/`paramsSource` + `reasoning`(推理消耗) 与 `text`(文本产出) **分开记账**。
- **CI 门禁**（`scripts/gcd_ci_gate.sh`，GitHub Actions 接入）：① gcd 契约 ② 指标出处交叉核验 ③ Super Tool 盘点 ④ README↔inventory 同源一致。
- **报告**：回归 / 出处 / 交叉核验 / runlog / SOP / 案例+PR / 主 README `## GCD` 章节。

## 关键数值（verified）
- 版面裁剪 recall：`disc-gen-collab-v1 0.724` / `doclayout 0.714` / 轻量 0.38。
- 小模型精修：`reasoningEffort=off` 后 **≈8× 提速**（≈1.2s vs 9.6s），单样本 `input 124 / output 44`（reasoning 0）。
- 波动阈值：`maxΔpx≤14 && pct_w≤2.1% && pct_h≤4.2%` → PASS（自然波动）。

## 记录
- 每条指标均已标注**出处/口径/不确定性**（`reports/gcd-indicator-provenance-2026.md`），并经**交叉核验+校验和留痕**（`reports/gcd-indicator-crosscheck-2026.*`）。
- 对外主张仅限召回提升；**不作 mean_score 领先主张**；发布附 §4 边界声明（`reports/gcd-industry-case-pr-2026.md`）。
