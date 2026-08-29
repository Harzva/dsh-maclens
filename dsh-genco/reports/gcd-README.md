# 🧠⚙️ 生成协同万物 · GCD（Generative-Collaborates-Everything）

> **生成是大脑，Super Tool 是万物。** 大模型不硬扛判别，只做规划；判别/小模型产出**可验证证据**，记忆累积状态，再让大脑继续规划，直到能可靠回答。

## 🔀 系统结构

```mermaid
flowchart LR
  Q[任务/问题] --> Brain["🧠 大脑 · 语义规划器<br>(deepseek-v4-flash · 模型循环)"]
  Brain --> Decide{决定下一步<br>要什么证据 / 调哪个工具 / 够不够}
  Decide -->|Action| ST["⚙️ Super Tool 层 · 可插拔判别器"]
  ST --> Clean["反缠后的干净事实(带置信度)"]
  Clean --> Mem["📚 证据记忆 · 场景状态"]
  Mem -->|下一轮观察| Brain
  ST -.gcd_detect.-> ML["maclens_* · doclayout"]
  ST -.gcd_refine.-> SM["小模型(off) 精修"]
  ST -.gcd_discern.-> TD["文本判别"]
```

## 🛠️ Super Tool 盘点

> 来源：`gcd_detect backend=list`（运行中插件）+ `reports/gcd-supertool-inventory-2026.json`。`实测`=本会话已运行并取到真实输出；`推断`=注册但未运行/未接入。`✅ 对外基线`=仅这 4 项可用于对外主张；其余为内部能力。

| Super Tool | 类型 | 做什么 | 接入 | 实测/推断 | 对外 |
|---|---|---|---|---|---|
| **maclens_ocr** | 🖼️ 判别(本地 Vision) | OCR 文字+置信度+bbox｜离线/无key/亚秒 | `gcd_detect maclens_ocr` | 实测 | ✅ |
| **maclens_classify** | 🖼️ 判别(本地 Vision) | 图片类型 document/printed_page/screenshot/chart/diagram | `gcd_detect maclens_classify` | 实测 | ✅ |
| **maclens_document** | 🖼️ 判别(本地 Vision) | 页面 OCR + 左右栏版面 | `gcd_detect maclens_document` | 实测 | ✅ |
| **maclens_describe** | 🖼️ 判别(本地 Vision) | 一次全给 OCR+classify+faces+layout | `gcd_detect maclens_describe` | 实测 | ✅ |
| maclens_faces | 🖼️ 判别(本地 Vision) | 人脸检测(框+计数) | `gcd_detect maclens_faces` | 实测 | — |
| doclayout | 🗂️ 判别(DocLayout-YOLO) | 版面 bbox：图/表/公式/标题/摘要/脚注+score（CPU/离线/模型缓存127M） | `gcd_detect doclayout` | 实测 | — |
| gcd_discern | 📝 判别(文本) | 分类/抽取/度量；可 `registerBackend` 接真模型 | `gcd_discern kind=…` | 实测 | — |
| gcd_refine | 🤏 小模型(off) | 低置信 crop 精修；记 seed/modelVersion/qa 阈值 | `gcd_refine` | 实测 | — |

> 未接入（推断）：MinerU 版面解析 · LaTeX marker 仪器化 · caption/geometry/source-aware 候选（见 `reports/gcd-supertool-inventory-2026.json` 的 `not_wired_yet_repo`）。

**大脑（生成方，协同对象，非 Super Tool）**：`deepseek-v4-flash`（语义规划器）。

## 🚀 用法

```text
# 盘点
gcd_detect backend=list
# 视觉判别（image 为绝对路径）
gcd_detect backend=maclens_ocr|maclens_classify|maclens_document|maclens_describe|maclens_faces|doclayout image=<path>
# 小模型精修（默认 reasoningEffort=off）
gcd_refine prompt="…" inputBox='{"x0":…,"y0":…,"x1":…,"y1":…}' maxTokens=900
# 证据记忆
gcd_evidence   # 看当前场景状态
gcd_reset      # 开新场景
```

## ✅ 质检与 CI

| 项 | 值 |
|---|---|
| 波动阈值 | `maxΔpx ≤ 14` 且 `pct_w ≤ 2.1%` 且 `pct_h ≤ 4.2%` → PASS |
| 可复现性 | 每样本记录 `seed`（确定性 hash）+ `modelVersion` + `params/paramsSource` |
| 分开记账 | `reasoning`(推理消耗) 与 `text`(文本产出) 分开归档 + token/耗时 |
| CI 门禁 | `scripts/gcd_ci_gate.sh`（3 项）· GitHub Actions · 校验和留痕 |

## 🧾 对外基线 & 边界声明（引用 §4）

- **对外基线**：仅 `maclens_ocr / maclens_classify / maclens_document / maclens_describe` 四项。
- **边界**：指标 n=500/22 篇、GT 为 LaTeX marker/人工 verified；`mean_score` 为加权重合分（含未 OCR 验证的语义代理）；`disc-gen` 耗时不含上游；精修阈值为 n=4/单页经验上限、refinedBox **未与 GT crop 比对**、种子为可复现键（非真随机）；**仅主张召回提升，不作 mean_score 领先主张**。详见 `reports/gcd-indicator-provenance-2026.md`。

## 📚 证据归档

| 文件 | 内容 |
|---|---|
| `reports/gcd-industry-case-pr-2026.md` | 对外量化案例 + PR 素材（含 §4 边界） |
| `reports/gcd-supertool-inventory-2026.json` | Super Tool 盘点（实测/推断 + 对外基线） |
| `reports/gcd-indicator-provenance-2026.md(.json)` | 指标出处/口径/不确定性 |
| `reports/gcd-indicator-crosscheck-2026.md(.json)` | 口径交叉核验 + 校验和 |
| `reports/gcd-refine-regression-2026.md(.json)` | gcd_refine 回归基线 |
| `reports/gcd-content-production-sop-2026.md` | 每月品牌内容生产 SOP |
| `scripts/check_*.py` · `.github/workflows/gcd-refine-ci.yml` | CI 检查器 + 自动复检 |
