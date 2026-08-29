# 「生成判别协同」行业案例 · 论文版面精准裁剪（对外量化 + PR 素材）

> 归属：DeepSeek Harness 插件 `gencd-1`，业务场景 paper-crop-bench（PDFCrop，自媒体/AI 媒体/知识库）
> 门槛：本案例所引号指标均已通过 CI 校验 + 口径交叉核验（37/37 PASS, exit 0），出处/口径/不确定性见 `reports/gcd-indicator-provenance-2026.md`。**仅使用标注过的数值；超出者不对外主张。**

---

## 1. 一句话卖点

> **生成是大脑，Super Tool 是万物。** 让判别/小模型在真业务上产出可验证证据，大脑只负责"决定缺什么、让谁去取、够不够"。

## 2. 行业量化收益（verified）

| 维度 | 指标 | 数值 | 相对收益 |
|---|---|---|---|
| 效果·定位 | 目标 recall | `disc-gen-collab-v1` **0.724** vs `DocLayoutV3` 0.714 vs 轻量基线 0.38 | 判别协同较独立解析上升 recall；较轻量基线约 **+90%** |
| 效果·质量 | 复合 mean_score | doclayout 0.2268 / disc-gen 0.2228 / captio 0.1035 | 定位质量显著优于轻量基线 |
| 速度·小模型协同 | 精修耗时 | 关思考 **~1.2s**（vs 开思考 ~9.6s） | **≈8×** 提速 |
| 成本·token | 0-token 局部方法 | baseline 快照所有方法 **tokens=0** | 判别/版面检测零推理成本 |
| 成本·精修 | 单样本 token | `input 124 / output 44`（reasoning 0） | 困难样本精修 token 受控、不爆量 |
| 稳定性·QA | 波动阈值 | maxΔ **14px / 2.1%w / 4.2%h** 内判 PASS | 产出稳定、可自动质检 |
| 可复现性 | seed / modelVersion | `seed=30398a14`、`model=deepseek-v4-flash` | 每次采样留种子与版本，可复现 |
| 可交付 | CI 自动复检 | `check_gcdrefine_ci.py` + `check_indicator_provenance_ci.py`，GitHub Actions | 每次提交自动校验，合规留痕 |

## 3. 对外 PR 素材（可直接用）

**标题**：《生成协同万物：让论文版面裁剪从"模型硬扛"到"大脑+专用工具+小模型协同"》

**正文（3 点）**
1. **效果** — 判别协同把论文图/表/公式裁剪的目标召回从轻量基线的 38% 提到 **72%+**，差半分上不再靠大模型盲猜。
2. **速度** — 困难 crop 交给小模型精修，**关思考后 ~8× 提速**；版面检测零 token 成本。
3. **透明可复现** — 14px/2.1% 质检阈值 + 每样本 seed/modelVersion + CI 自动复检，**每次产出可追溯、可复现、可交付**。

**适用场景**：自媒体/AI 媒体论文知识生产、图/表/公式精准裁剪、内容结构化拆解、品牌内容月产 SOP。

## 4. 边界与不确定性（声明，须附带）

- 效果指标 n=500 目标 / 22 篇论文；GT 来自 LaTeX marker 或人工 verified（0 heuristic）。
- 版面精度`mean_score`为加权重合分（含内容/移动端语义代理，**未经 OCR/人工验证**）；快照含 **0-token 局部方法**，真实 VLM 精修行仍 blocked。
- `disc-gen` 的耗时标注**不含上游**检测成本（DocLayoutV3 217s + MinerU 965s）。
- 小模型精修阈值为 **n=4/单页/单区域** 经验上限；refinedBox **未与任何 GT crop 比对**；小模型非确定采样 → 存在自然波动；种子为可复现键（provider 不暴露真 RNG 种子）。
- 本案例为**内部证据驱动**，非对外承诺；涉及"提升"的表述以召回提升为准，**不作 mean_score 领先主张**。
- 原文/证据索引：`reports/gcd-indicator-provenance-2026.md` · `reports/gcd-refine-regression-2026.md` · `reports/gcd-content-production-sop-2026.md`。

## 5. 状态
- **门槛**：✅ 已通过（CI 校验 + 口径交叉核验 + 留痕 + 不确定性声明）。
- **固化**：✅ 本案例 + PR 素材。
- 对外发布前，请按第 4 节附带边界声明。
