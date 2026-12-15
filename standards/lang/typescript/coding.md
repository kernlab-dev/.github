# TypeScript / Web 编码规范

> **文档类型**：规范（语言包）｜**状态**：部分生效（体量与复杂度已登记，其余编码规则规划中）｜**所有者**：Web 工程 owner｜**适用**：TypeScript、JavaScript、Vue 与 Node 工程
> **关联**：`../../core/coding.md`、`../../core/complexity.md`、`README.md`

## 1. 目的与范围

本册当前只收录**体量与复杂度**条款；类型、错误处理、模块边界等编码规则在 `registry.json` 登记后补充。
通用条款见 `../../core/coding.md` 与 `../../core/complexity.md`，本册只写 TS / Vue 的阈值与工具映射。

## 2. 规则索引

| 编号 | 级别 | 规则摘要 | 检查位置 |
|---|---|---|---|
| TS-101 | MUST | 体量与复杂度：文件 300/600、SFC 250/500、函数 40/80、依赖 8 | ESLint/审查 |

## 3. 规则

### TS-101 体量与复杂度

- **级别**：MUST
- **规则**：源文件有效行软阈值 300、硬上限 600；Vue 单文件组件按脚本与模板合计 250/500；函数有效行 40/80；圈复杂度 10/15；嵌套深度 3/4；参数个数 4/5；单类公共方法 20/30；直接依赖 5/8。ESLint 启用核心规则 `max-lines`（`skipBlankLines` 与 `skipComments` 开启）、`max-lines-per-function`、`complexity`、`max-depth`、`max-params`、`max-classes-per-file`；测试文件与 `e2e/` 豁免 `max-lines`，函数规则仍生效。禁止用 `// eslint-disable`、拆 barrel 文件或一层转发函数规避阈值。
- **理由**：TS 的模块与 barrel 让文件行数很容易被"搬家"隐藏；组件同时含模板与逻辑，必须按合计行数约束。
- **检查**：ESLint 输出；行数与基线脚本；审查。
- **例外**：生成代码、`*.d.ts`、vendored 与快照按 ESLint `ignores` 或路径豁免。
- **判例**：仓 `docs/cases/` 索引。

## 4. 审查核对清单

- [ ] TS-101 文件/SFC/函数行数、复杂度、参数与依赖在阈值内？

## 5. 关联与边界

命名规则见 [`naming.md`](naming.md)；工具链与命令矩阵见 [`README.md`](README.md)；体量口径与棘轮见 `../../core/complexity.md`。
