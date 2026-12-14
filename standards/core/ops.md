# 运维与发布规范

> **文档类型**：规范｜**状态**：生效｜**所有者**：发布/运维 owner｜**适用**：CI 门禁、云上验证、分支与发布、标准成熟度
> **关联**：`.github-private/CI-INFRA.md`、`.github-private/BRANCHING.md`、`.github-private/RELEASE.md`、`testing.md`、`performance.md`

## 1. 目的与范围

本册约束**仓库侧的 CI 门禁、云上验证与凭据、分支与发布纪律、标准成熟度与自检门**。
机群容量、运维值班、自愈与监控细节属内部运维，正典在 `.github-private/CI-INFRA.md`，本册只写仓库必须遵守的条款。

## 2. 规则索引

| 编号 | 级别 | 规则摘要 | 检查位置 |
|---|---|---|---|
| OPS-001 | MUST | 单入口 `gate.yml`；触发/分层/时限/快速通道/tag 发布 | workflow 注册表 |
| OPS-002 | MUST | 长稳与压测走专用机；凭据只从环境变量读、最小权限 | 专用机记录/CI secrets |
| OPS-003 | MUST | 集成分支/发布分支/预发布 tag/GA tag/hotfix 语义 | Branch/Tag/Policy |
| OPS-004 | MUST | 仓标准成熟度 C0–C4 登记并可核查 | LEDGER/仓 AGENTS |
| OPS-005 | MUST | 规范自检作为门：编号登记、结构、禁叙事 | standards-check 门 |

## 3. 规则

### OPS-001 CI 门禁

- **级别**：MUST
- **规则**：每仓唯一入口 `.github/workflows/gate.yml`（工作流名 `Gate`），PR 门禁、快速通道、发布、文档站、nightly 与手动全部经它分流；入口层恒跑，非法输入即红；非 `main` 分支单 job 硬上限 30 分钟，超线验证移入重线节点；发布以 tag 为开关；规矩细节见 `CI-GATE.md`。
- **理由**：单入口保证门禁一致，时长上限保证 PR 反馈可预期。
- **检查**：workflow 注册表；run 列表；PR 状态。
- **例外**：组织级 reusable 的变更按 CI-GATE 变更规则验证。
- **判例**：各仓 `docs/cases/` 索引。

### OPS-002 云上验证与凭据

- **级别**：MUST
- **规则**：长稳、对抗与规模压测走独立云机，不占开发机、不进 CI 单元套件；云资源按生命周期脚本管理，用完回收；云凭据只从环境变量或 CI secrets 读取，禁止入库、回显或经聊天传递；凭据疑似泄漏立即轮换并复核；使用专用最小权限子账号。
- **理由**：本地资源与噪声会污染结果；凭据泄漏不可逆。
- **检查**：专用机记录；CI secrets 清单；权限复核；日志扫描。
- **例外**：快速功能验证可本地运行，但不得作为性能或长稳验收。
- **判例**：各仓 `docs/cases/` 索引。

### OPS-003 分支与发布

- **级别**：MUST
- **规则**：`dev` 为集成分支，功能分支从 `dev` 创建并经 PR 回合；`main` 为发布线，只接收 `dev` 与 `hotfix/*`；禁止直接 push `main`/`dev`；预发布 tag 只能从 `dev` 可达提交打，GA tag 只能从 `main` 可达提交打；tag 不可移动、删除或重打，错误版本发新补丁；hotfix 修复后必须回灌 `dev`。
- **理由**：分支与 tag 错位会发错版本且不可追溯。
- **检查**：Tag 可达性策略；PR base；发布检查单。
- **例外**：规则正典仓的纯文档改动可直推 `main`，详见 BRANCHING。
- **判例**：各仓 `docs/cases/` 索引。

### OPS-004 标准成熟度

- **级别**：MUST
- **规则**：每个仓必须登记标准成熟度并保持可核查：

| 级别 | 判据 |
|---|---|
| C0 | 有 `AGENTS.md` 门表与规则源指针 |
| C1 | 引用的规则编号全部在 `registry.json` 登记 |
| C2 | 语言栈的格式化、lint、类型检查配置在位 |
| C3 | CI 强制执行格式化、lint、类型检查与测试 |
| C4 | 棘轮门在位：告警、覆盖率、复杂度或依赖只降不升 |

成熟度降级视为回归；新仓从 C0 起步，按 PR 逐步升级。
- **理由**：没有分级就无法判断"规范是否真的在跑"。
- **检查**：仓 `AGENTS.md`；`standards-check`；CI 门；棘轮脚本。
- **例外**：无。
- **判例**：无。

### OPS-005 规范自检门

- **级别**：MUST
- **规则**：规范自身必须过门：`standards-check` 校验元数据、编号登记、正文无日期与叙事、相对链接可达；规范改动与规则引用改动必须在 CI 中执行该检查；检查失败按代码缺陷处理。
- **理由**：规范是其它规则的可信来源，自身漂移会让引用全面失真。
- **检查**：`standards/tools/standards-check.py`；CI 日志。
- **例外**：无。
- **判例**：无。

## 4. 审查核对清单

- [ ] OPS-001 gate 单入口、入口恒跑、30 分钟上限、tag 发布？
- [ ] OPS-002 云机专用、生命周期回收、凭据只读环境变量？
- [ ] OPS-003 dev/main/tag/hotfix 语义与不可重打？
- [ ] OPS-004 成熟度已登记且未降级？
- [ ] OPS-005 standards-check 通过？

## 5. 关联与边界

机群、自愈、监控与排障见 `.github-private/CI-INFRA.md`；门禁节点与路由见 `CI-GATE.md`；分支细节见 `.github-private/BRANCHING.md`；发布细节见 `.github-private/RELEASE.md`。