# Workflows 注册表（组织 reusable）

> **文档类型**：注册表｜**状态**：生效｜**所有者**：CI owner
> **规范**：[CI-GATE.md](../../CI-GATE.md)（节点定义、路由、契约）
> 本目录只放被产品仓入口 `uses:` 引用的 reusable 节点实现；入口文件在各仓 `.github/workflows/`。

## 1. 现行标准（新接线只用这些）

| 文件 | 节点码 | 职责 |
|---|---|---|
| `reusable-e10-policy.yml` | e10 | 强校验：来源分支 / Tag / 版本 / CHANGELOG（唯一合法红） |
| `reusable-e20-triage.yml` | e20 | 分诊：PR diff → `docs_only` 路由信号（恒跑） |
| `reusable-v10-ci.yml` | v10 | 完整门禁：多栈 build + test（`stacks` / `toolchain_mode`） |
| `reusable-v30-docs.yml` | v30 | docs 质量门：站内链接解析 |
| `reusable-m10-docs-merge.yml` | m10 | docs 自动合并：竞态复核 + squash + 删分支 |
| `reusable-r10-release.yml` | r10 | 发布管线：build → pack → publish |
| `reusable-w10-docs-deploy.yml` | w10 | 文档站：构建 → 聚合 → 上站 |
| `o10-nuget-unlist.yml` | o10 | 运维：NuGet 软下架（dispatch-only，组织中央单实例） |

## 2. 兼容旧名（仍在被引用，禁止删除）

| 旧文件 | 等价节点 | 当前引用方 |
|---|---|---|
| `reusable-policy-check.yml` | e10 | `kernlab-loom`（policy.yml / release.yml）、`ci-gate-lab` |
| `reusable-ci.yml` | v10（单栈 .NET 形态） | `kernlab-loom`、`kernlab-cell`、`kernlab-synod`、`kernlab-cohort`、`kernlab-charter` |
| `reusable-release.yml` | r10 | `kernlab-cell`、`kernlab-charter`、`kernlab-loom`（钉 SHA） |
| `reusable-docs-triage.yml` | e20 | `ci-gate-lab` |
| `reusable-docs-check.yml` | v30 | `ci-gate-lab` |
| `reusable-docs-merge.yml` | m10 | `ci-gate-lab` |
| `reusable-docs-deploy.yml` | w10 | `kernlab-traffic`、`kernlab-claim`、`kernlab-cell`、`kernlab-loom`（钉 SHA） |

**删除条件**：该文件的全部引用消失（`@main` 与钉 SHA 引用都算）且消费仓完成入口迁移。删除时同步更新本表与 CI-GATE。

## 3. 入口迁移状态

| 仓 | 入口 | 状态 |
|---|---|---|
| `kernlab-tier` | `gate.yml` | 已迁移（e10 / e20 / v10 / v30 / m10 / r10 / w10） |
| `repo-template` | `gate.yml` | 已迁移（模板实例） |
| `ci-gate-lab` | `gate.yml` | 部分：入口为 gate，入口层仍调旧名 reusable |
| `kernlab-traffic` | `ci.yml` / `release.yml` / `docs-deploy.yml` | 未迁移 |
| `kernlab-loom` | `ci.yml` / `policy.yml` / `release.yml` / `docs-deploy.yml` | 未迁移 |
| `kernlab-cell` | `ci.yml` / `release.yml` / `docs-deploy.yml` | 未迁移 |
| `kernlab-synod` | `ci.yml` / `release.yml` | 未迁移 |
| `kernlab-cohort` | `ci.yml` / `release.yml` / `baseline-gate.yml` | 未迁移 |
| `kernlab-claim` | `ci.yml` / `release.yml` / `docs-deploy.yml` | 未迁移 |
| `kernlab-charter` | `ci.yml` / `release.yml` | 未迁移 |

迁移步骤见 CI-GATE 附录 A；迁移完成的仓删除旧入口文件，并把本表状态改为「已迁移」。

## 4. 模板

`workflow-templates/gate.yml` 是唯一入口模板（Actions 页实例化）。旧 `ci` / `policy` / `docs-deploy` 三件套模板已退役，不再提供。