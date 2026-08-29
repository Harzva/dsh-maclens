# GCD v0.1.0 发布前置核验记录 v2（2026-08-29）

> 决策：**BLOCKED（不发布）**——认证已可，但**目标仓库未确认/不存在**，且无法新建私有仓（gh token 失效）。按"避免未验证发布"先确认目标再 push/release。

## 核验结果（v2，更新）
| 项 | 状态 |
|---|---|
| GitHub 认证 | ✅ `~/.ssh/12080_rsa` 认证 **Harzva** 成功（`ssh -T` 返回 "Hi Harzva! You've successfully authenticated"） |
| gh CLI | ❌ 未登录（hosts.yml token 失效；`GH_TOKEN` 无）——**不能用 gh 建仓/发 release** |
| git remote | ❌ 本仓（paper-crop-bench）无 remote |
| 可 push 的现有 Harzva 仓 | `Harzva/digital-me`（106050f）、`Harzva/dsh-maclens`（e7179） |
| **目标仓** | ❌ `Harzva/paper-crop-bench` / `pdfcrop` / `dsh-plugin-suite` 均 **Repository not found** |
| 本地就绪 | ✅ HEAD=`80d89a9`；tag `v0.1.0` 已打；门禁 5 项 `GATE_RESULT: PASS` |

## 阻塞点（需用户确认）
GCD 交付目前位于 `paper-crop-bench` 仓库（本地），但 **`Harzva/paper-crop-bench` 在 GitHub 不存在**，且无法用当前凭据新建。请确认发布目标：
1. **新建 `Harzva/paper-crop-bench`**（需你建仓，或提供有效 gh token / 新 remote 地址）；或
2. 推到现有 **`Harzva/digital-me`**；或
3. 推到现有 **`Harzva/dsh-maclens`**（更贴合"判别 SuperTool"插件）；或
4. 其它目标仓库 URL（你指定）。

## 确认后的后续命令（示例，视目标而定）
```bash
git remote add origin <确认的repo-url>
git push origin main --tags
gh release create v0.1.0 --title "GCD v0.1.0" --notes "$(cat reports/gcd-release-notes-2026.md)"
```
> 若走 `digital-me`：该仓由 `digital_me_public/` 投影维护（AGENTS.md），需在对应投影内组织 GCD 内容，不宜直接把 paper-crop-bench 整仓推到它。
