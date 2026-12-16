# KernLab 工程标准（Standards）

> **文档类型**：规范体系总则｜**状态**：生效｜**所有者**：工程规范 owner
> **适用**：kernlab-dev 组织全部仓库与语言栈

本目录是组织工程标准的**唯一正典**。规则正文按册存放；各仓 `AGENTS.md` 只保留本仓硬门槛与本仓域规则，不复制本目录条文。
公开面只收录通用条款；涉及内部主机、凭据、拓扑的内容留在 `.github-private` 与各私有仓。

## 1. 分层模型

| 层 | 内容 | 位置 | 例子 |
|---|---|---|---|
| **L0 核心** | 语言无关：架构、开发、编码原则、体量复杂度、测试、审查、安全、性能、文档、运维、分支 | `standards/core/` | `ARCH-003` 依赖单向 |
| **L1 语言包** | 落地差异：工具链、工程布局、静态规则、惯用法、反模式、测试框架、CI 命令 | `standards/lang/<lang>/` | `CS-105` 层间 IVT 禁令 |
| **L2 仓域** | 本仓架构红线、领域不变量、本仓判例 | 各仓 `AGENTS.md` + `docs/rules/` | Tier 五环、KV、raft |
| **L3 门禁** | 可执行检查：门禁工作流、格式化/lint/类型检查、规范自检 | `.github/workflows/`、`standards/tools/` | `v10-ci`、`e30-standards` |

**铁律**：语言包不得复述核心条款，只写落地差异；仓域规则不得上收核心。

## 2. 规范词

| 词 | 含义 |
|---|---|
| **必须** / MUST | 不满足即不合入 |
| **禁止** / MUST NOT | 任何情况下不得出现 |
| **应当** / SHOULD | 默认遵守；例外需在 PR 说明并获 owner 认可 |
| **可** / MAY | 允许的选择，不构成义务 |

## 3. 规则编号

格式 `<AREA>-<NNN>`，**全组织唯一、永不复用**；废止规则保留编号并标 `DEPRECATED`。

| 区域 | 前缀 | 规范册 |
|---|---|---|
| 架构/设计 | `ARCH` | `core/architecture.md` |
| 开发/实现 | `DEV` | `core/development.md` |
| 编码原则 | `CODE` | `core/coding.md` |
| 体量/复杂度 | `CMP` | `core/complexity.md` |
| 测试 | `TEST` | `core/testing.md` |
| 审查 | `REV` | `core/review.md` |
| 安全 | `SEC` | `core/security.md` |
| 性能/容量 | `PERF` | `core/performance.md` |
| 文档 | `DOC` | `core/documentation.md` |
| 运维/发布 | `OPS` | `core/ops.md` |
| 分支管理 | `BR` | `core/branching.md` |
| C# 落地 | `CS` | `lang/csharp/*.md` |
| TypeScript/Web 落地 | `TS` | `lang/typescript/*.md` |
| Python 落地 | `PY` | `lang/python/*.md` |
| Go 落地 | `GO` | `lang/go/*.md` |

新规则必须先在 `registry.json` 登记编号，再写正文；`standards-check` 校验登记与正文一致。

## 4. 文档类型

| 类型 | 允许 | 禁止 | 位置 |
|---|---|---|---|
| **规范 Spec** | 编号条款、MUST/SHOULD、检查方法、例外 | 日期、过程、判例正文、"曾经/修复前"类叙事 | `standards/`、仓 `docs/rules/` |
| **指南 Guide** | 定位/快速上手/概念/怎么选/怎么用/反模式/深入 | 历史叙事、内部文件引用 | 仓 `src/*/docs/` |
| **决策 ADR** | 背景、决策、替代、后果、状态 | 过程日记 | 仓 `docs/design/`、`decisions/` |
| **判例 Case** | dated 叙事、证据、根因、修复 | 出现在规范正文 | 仓 `docs/cases/` |
| **台账 Ledger** | 表格化的状态、版本、清单 | 段落叙述 | `LEDGER.md` |
| **设计 Design** | 状态/目标/非目标/替代/接口/验收/风险/回滚 | 实现流水账 | 仓 `docs/design/` |

规范正文出现日期或过程叙事 = 违规；事实归判例，状态归台账。

## 5. 单册结构

每册固定结构，见 [`_template.md`](_template.md)：

1. 元数据块（类型/状态/所有者/适用/关联）
2. 目的与范围
3. 规则索引表（编号/级别/摘要/检查位置）
4. 规则正文：`规则 / 理由 / 检查 / 例外 / 判例`
5. 审查核对清单（只列编号）
6. 关联与边界

## 6. 目录

```
standards/
├── README.md            本文件（总则）
├── _template.md         单册模板
├── registry.json        规则编号注册表
├── core/                L0：语言无关规范
├── lang/                L1：语言包
│   ├── csharp/
│   ├── typescript/
│   ├── python/
│   └── go/
├── templates/           仓模板、AGENTS 模板、CI 槽位模板（`ci/slots/`）
├── ci/                  L3：代码规范 CI 契约、体量基线与豁免
└── tools/               standards-check / ci-standards 自检与检测
```

## 7. 变更流程

1. 新规则：在 `registry.json` 登记编号 → 写入对应册 → 跑 `standards-check`。
2. 改规则：直接改正文；编号与级别变更须走 owner 评审并在 PR 说明影响面。
3. 语言包新增：先在 `registry.json` 注册前缀与册，再写落地条款。
4. 规范自检与门禁：`python standards/tools/standards-check.py`；CI 接入见 `OPS-005`。
5. 判例不写进规范：新增判例入仓 `docs/cases/` 并回链规则编号。
6. 存量按新代码生效：新文件与新代码必须合规；存量文件只在本次改动范围内顺手修正，不单独开纯改名 PR。存量仓的机械检查按模块 ratchet，只收紧不放松。

## 8. 仓域规则边界

| 归属 | 例子 | 去向 |
|---|---|---|
| 语言通用 | 注释纪律、错误处理、测试分层 | L0 核心 |
| 语言落地 | analyzers、`TaskSink`、`golangci-lint`、`ruff` | L1 语言包 |
| 项目架构 | Tier 五环登记表、KV 语义、raft 状态机 | L2 仓域 |
| 内部运维 | 机群、凭据、拓扑、发布凭据 | `.github-private`（不公开） |