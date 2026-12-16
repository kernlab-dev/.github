# TypeScript / Web 语言包

> **文档类型**：规范（语言包）｜**状态**：部分生效（命名、体量、Vue 组件已生效；工具链与其余规则规划中）｜**所有者**：Web 工程 owner｜**适用**：Node、TypeScript、JavaScript、Vue 仓库
> **关联**：`../../core/`、`coding.md`、`naming.md`、`vue.md`、`../../README.md`

## 1. 范围

本包覆盖服务端 Node 与前端 Vue/TS 工程：命名、体量、Vue 单文件组件职责、工具链、工程布局、ESLint/Prettier/类型检查、测试框架。
通用条款（依赖方向、错误处理、测试分层、审查）引用 `core/`，本包不复述。

## 2. 工具链目标

| 组件 | 版本 | 说明 |
|---|---|---|
| Node | 24.x LTS | 组织自建机预装 24.24.0；`engines` 字段钉定 major |
| 包管理器 | pnpm 12.x | 锁文件 `pnpm-lock.yaml` 入库；禁用无锁安装 |
| 格式化 | Prettier | CI 用 `--check` |
| Lint | ESLint（flat config） | 类型感知规则集 |
| 类型检查 | `tsc --noEmit` | `strict: true` |
| 测试 | Vitest | 前端组件测试按仓选型登记 |
| 构建 | Vite | 构建产物不提交 |

## 3. 工程布局（目标）

```
src/            源码（按域分目录，禁止单层大目录）
tests/          单元与组件测试
e2e/            端到端测试（独立运行，不进单元门）
public/         静态资源
docs/           内部文档
docs-site/      公开文档站源（如启用）
```

## 4. 配置清单（目标）

| 文件 | 作用 |
|---|---|
| `package.json` | `engines`、`packageManager`、脚本约定 |
| `pnpm-lock.yaml` | 锁文件，必须入库 |
| `pnpm-workspace.yaml` | pnpm 12 设置入口；构建脚本白名单写 `allowBuilds`（`package.json` 的 `pnpm` 字段已不再读取） |
| `tsconfig.json` + `tsconfig.base.json` | `strict`、路径别名、`noEmit` 检查 |
| `eslint.config.js` | flat config，类型感知 |
| `.prettierrc` | 格式基线 |
| `vitest.config.ts` | 测试环境与覆盖率 |

## 5. 命令矩阵（目标）

| 阶段 | 命令 |
|---|---|
| 安装 | `pnpm install --frozen-lockfile` |
| format | `pnpm exec prettier --check .` |
| lint | `pnpm exec eslint .` |
| type | `pnpm exec tsc --noEmit` |
| test | `pnpm exec vitest run` |

CI 走组织 `reusable-v10-ci.yml` 的 `stacks: node`；自建机使用 `toolchain_mode: preinstalled`。

## 6. 册索引

| 册 | 内容 | 编号段 |
|---|---|---|
| `coding.md` | 体量与复杂度（文件/SFC、函数、嵌套、参数、依赖） | `TS-101` |
| `naming.md` | 文件与目录、类型、变量与函数、缩写、Vue 组件、测试、契约面、单位与金额 | `TS-401`–`TS-408` |
| `vue.md` | SFC 形态、script 胶水层、template 展示、样式隔离、组件分层、props/emits、状态与副作用、组件测试 | `TS-301`–`TS-308` |

## 7. 待落地

`TS-1xx` 目前只登记体量条款 `TS-101`；`TS-2xx`（测试）与其余 `TS-1xx` 编码规则在 `registry.json` 注册后生效。`TS-3xx`（Vue/组件）已生效。
抽取来源：现有 TS/Vue 仓的 ESLint 配置、组件结构与测试实践。

## 8. 与核心册的映射（草案）

| 核心条款 | TS/Vue 落地 |
|---|---|
| ARCH-002/003 模块边界 | 目录/包边界、`exports` 与路径别名；views/components 分层与 import 方向（TS-305） |
| DEV-001 失败模型 | Promise 拒绝必须被处理；禁止空 catch |
| DEV-005 API 契约 | 公开导出面最小；类型是契约；props/emits/model 类型化（TS-306） |
| CODE-007 静态门禁 | prettier/eslint/tsc 三门 |
| CODE-004/009 命名 | 文件、类型、Vue 组件与契约面口径（TS-401–TS-408） |
| CMP-002/003 体量与职责 | 文件/SFC/函数阈值与 ESLint 映射（TS-101） |
| TEST-001 分层 | 单元 / 组件 / e2e 分目录；组件测试按行为断言（TS-308） |
| DOC-004 使用指南 | 组件文档与示例 |

## 9. 仓脚手架

[`standards/templates/repo-scaffold/vue/`](../../templates/repo-scaffold/vue/)：Vue 3 + Vite + TypeScript strict + pnpm 12 + Vitest，自包含通用根文件、`gate.yml`（`stacks: node`）与冒烟测试；复制到新仓根即可。测试目录策略固定为 `tests/`（TS-406），见脚手架 `docs/rules/testing.md`。