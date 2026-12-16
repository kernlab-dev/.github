# Workflows 注册表（组织 reusable）

> **文档类型**：注册表｜**状态**：生效｜**所有者**：CI owner
> **规范**：[CI-GATE.md](../../CI-GATE.md)（节点定义、路由、契约）
> 本目录只放被产品仓入口 `uses:` 引用的 reusable 节点实现；入口文件在各仓 `.github/workflows/`。

## 1. 现行标准（新接线只用这些）

| 文件 | 节点码 | 职责 |
|---|---|---|
| `reusable-e10-policy.yml` | e10 | 强校验：来源分支 / Tag / 版本 / CHANGELOG（唯一合法红） |
| `reusable-e20-triage.yml` | e20 | 分诊：PR diff → `docs_only` 路由信号（恒跑） |
| `reusable-e30-standards.yml` | e30 | 规范语料自检：corpus（正典仓）/ refs（产品仓规则编号登记）；v10/m10 的前置 |
| `reusable-v10-ci.yml` | v10 | 完整门禁：多栈 build + 代码规范阶段 + test（`stacks` / `toolchain_mode`） |
| `reusable-v30-docs.yml` | v30 | docs 质量门：站内链接解析 |
| `reusable-m10-docs-merge.yml` | m10 | docs 自动合并：竞态复核 + squash + 删分支 |
| `reusable-r10-release.yml` | r10 | 发布管线：build → pack → publish |
| `reusable-w10-docs-deploy.yml` | w10 | 文档站：构建 → 聚合 → 上站 |
| `reusable-v50-standards.yml` | v50 | **DEPRECATED** 兼容 wrapper → `e30`；仅旧 gate 使用 |
| `o10-nuget-unlist.yml` | o10 | 运维：NuGet 软下架（dispatch-only，组织中央单实例） |

## 2. 兼容旧名（仍有引用，禁止删除）

| 旧文件 | 等价节点 | 当前引用方（分支） |
|---|---|---|
| `reusable-policy-check.yml` | e10 | `kernlab-loom`（main：policy.yml / release.yml） |
| `reusable-ci.yml` | v10（单栈 .NET 形态） | `kernlab-cohort` / `kernlab-loom` / `kernlab-cell` / `kernlab-synod` / `kernlab-charter`（均 main） |
| `reusable-release.yml` | r10 | `kernlab-cell` / `kernlab-charter`（main）、`kernlab-loom`（main，钉 SHA） |
| `reusable-docs-deploy.yml` | w10 | `kernlab-traffic` / `kernlab-claim` / `kernlab-cell`（main）、`kernlab-loom`（main，钉 SHA） |

**已退役**：`reusable-docs-triage.yml` / `reusable-docs-check.yml` / `reusable-docs-merge.yml`——唯一消费方 `ci-gate-lab` 已切标准节点名（e20 / v30 / m10），零引用后删除。

**删除条件**：只统计**移动引用**（`@main`、`@dev` 等分支引用）。钉 SHA 引用不阻塞删除——文件保留在历史提交中，`@<sha>` 仍可解析。剩余 4 个旧名的移动引用全部消失后，按 §4 步骤退役。

旧名均为**单栈 .NET 形态**，不含代码规范阶段；只服务 `main` 旧入口，`dev` 已迁移仓不得新接。

## 3. 入口迁移状态（按双线分支看）

> 判断口径：`dev` = 集成线，迁移是否完成看这里；`main` = 发布线，只在 `dev→main` 发布 PR 后同步。分支模型见 [`standards/core/branching.md`](../../standards/core/branching.md)。

| 仓 | dev | main |
|---|---|---|
| `kernlab-tier` | `gate.yml` | `gate.yml` |
| `repo-template` | `gate.yml` | `gate.yml` |
| `kernlab-traffic` | `gate.yml` | 旧入口（待下一次 `dev→main`） |
| `kernlab-loom` | `gate.yml` + `v10-ci.yml` 槽位 | 旧入口（待下一次 `dev→main`） |
| `kernlab-cell` | `gate.yml` | 旧入口（待下一次 `dev→main`） |
| `kernlab-synod` | `gate.yml` | 旧入口（待下一次 `dev→main`） |
| `kernlab-claim` | `gate.yml` | 旧入口（待下一次 `dev→main`） |
| `kernlab-charter` | `gate.yml` | 旧入口（待下一次 `dev→main`） |
| `kernlab-cohort` | `gate.yml`（+ `r10-release.yml` 槽位；`baseline-gate.yml` 白名单保留） | 旧入口（待下一次 `dev→main`） |
| `ci-gate-lab` | `gate.yml`（入口层已切标准节点名） | 同左 |

迁移步骤见 CI-GATE 附录 A；`dev` 迁移完成的仓在发布到 `main` 后删除旧入口文件，并把本表 `main` 列改为「已迁移」。

**标准门迁移**：`e30-standards` 已接入全部产品仓 `dev` gate（10/10），`v10` / `m10` 均以 e30 为前置。`kernlab-tier` 的 `docs/rules` 仍使用未登记的本地编号（COMP / DIAG / REV-016），e30 `refs` 会红并阻断 v10——由 Tier 自行整改规则编号，组织侧不改检查逻辑。

## 4. 旧名退役步骤（统一 `dev→main` 后执行）

1. 全仓扫描 4 个旧名（含 `dev` 与 `main`）：`reusable-ci.yml@`、`reusable-release.yml@`、`reusable-policy-check.yml@`、`reusable-docs-deploy.yml@`。
2. 若只剩钉 SHA 引用 → 直接删；仍见移动引用 → 先完成该仓的 `dev→main` 同步。
3. 删除文件后更新本表、`CI-GATE.md` 的节点注册表与 `.github-private/governance/LEDGER.md` §4。

## 5. 模板

`workflow-templates/gate.yml` 是唯一入口模板（Actions 页实例化）。旧 `ci` / `policy` / `docs-deploy` 三件套模板已退役，不再提供。

## 6. 执行流程（现行标准节点）

| 节点 | 执行序列 |
|---|---|
| `e10` | checkout → PR branch policy →（tag）Setup .NET → tag policy |
| `e20` | checkout → PR 全量 diff 分诊 → `docs_only` |
| `e30` | checkout → `corpus` / `refs` 自检（v10 与 m10 的前置） |
| `v10` | checkout → 栈解析/预检/setup → `standards-contract` action（契约/体量，无二次 checkout）→ node install/build → 规范检查 → test → python sync → format/lint/type → test → go build/vet → gofmt/golangci → test → dotnet build → format → test（前端按 Node 栈，不设 UI 特例） |
| `v20` | 仓槽位（仅 `workflow_call`）→ 外部端点 / e2e / 集群；契约 §7.0，模板 `standards/templates/ci/slots/v20-extension.yml` |
| `v30` | checkout → 改动 md/mdx 的站内相对链接解析 |
| `v40` | 仓槽位 → AOT / 长稳 / 压测 / 全矩阵（仅 schedule/dispatch/push main）；契约 §7.0，模板 `standards/templates/ci/slots/v40-heavy.yml` |
| `v50` | **DEPRECATED** 兼容 wrapper → e30 `corpus` / `refs` |
| `m10` | 竞态复核 → `mergeable` 退避 → squash 合并 + 删临时分支 |
| `r10` | build job：checkout/setup → build+test（可选）→ pack → upload；publish job：**仅 tag `v*`** → 登录 → push nupkg/snupkg |
| `w10` | checkout → 运行守卫（step output `run`）→ Setup .NET/DocFX → metadata → build → upload → 触发聚合 |
| `o10` | 确认词/GA 保护守门 → Setup .NET → unlist → 结果回显 |
| `standards-selfcheck` | 规范路径变更 → e30 `corpus` |

**多栈覆盖**：`v10` 覆盖 dotnet / node / python / go；`r10` 当前只做 .NET/NuGet，`w10` 当前只做 .NET/DocFX；其它生态的发布/文档站尚未有中央节点，需在 gate 槽位或后续节点扩展，不在本表假装已支持。