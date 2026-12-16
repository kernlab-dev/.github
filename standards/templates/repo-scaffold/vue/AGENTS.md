# AGENTS.md —— <仓库名> 规则入口（门 + 地图）

> **文档类型**：仓规则入口｜**用法**：复制到仓根，替换 `<...>` 占位，删除未使用的表行与本节
> **组织标准（正典）**：[standards/README.md](https://github.com/kernlab-dev/.github/blob/main/standards/README.md) > **语言包**：typescript｜**门禁模型**：[CI-GATE.md](https://github.com/kernlab-dev/.github/blob/main/CI-GATE.md) > **本仓规则全文**：`docs/rules/`（如启用，索引 = README）｜**判例**：`docs/cases/`（索引 = README）
> **标准成熟度**：C<N>（判据见标准 `core/ops.md` OPS-004）

## 0. 填写说明（生成后删除本节）

| 语言       | 语言包                                               | 仓脚手架                                    |
| ---------- | ---------------------------------------------------- | ------------------------------------------- |
| C#         | `standards/lang/csharp/`                             | `standards/templates/repo-scaffold/dotnet/` |
| Go         | `standards/lang/go/`                                 | `standards/templates/repo-scaffold/go/`     |
| Python     | `standards/lang/python/`                             | `standards/templates/repo-scaffold/python/` |
| TypeScript | `standards/lang/typescript/`（命名/体量/Vue 已生效） | `standards/templates/repo-scaffold/vue/`    |

- 本文件只做「门 + 地图」：不复制标准条文、不写设计说明、不堆判例叙事。
- 没有的内容写「无」并删除整行，不要留空占位。

## ⚠️ 执行铁律（每次操作前必查——违反任何一条 = 立即停止并纠正）

1. **开工前**：按任务域查 §4 硬门槛表，读对应规则全文再动手——门行只是底线，不是全文。
2. **分支**：从 `dev` 拉短分支（`feat/fix/docs/chore/*`），PR 回 `dev`；禁止直推 `main`/`dev`（模型见 `standards/core/branching.md`）。
3. **改代码后**：pnpm format && pnpm lint && pnpm type-check && pnpm test 必须 0 error / 0 warning；确认产物晚于最后编辑再跑测试。
4. **依赖变更**：走本栈锁文件（C#：`Directory.Packages.props`；Go：`go.mod/go.sum`；Python：`uv.lock`；Node：`pnpm-lock.yaml`），禁止裸安装。
5. **长跑/压测前**：确认无残留进程与旧产物；卡死先取证（栈/转储/线程快照）再终止，禁止先杀后取证。
6. **提交前**：本地过格式化/lint/类型/测试；PR 描述含变更、验证、影响面与回滚。
7. **规范改动**：跑 `standards-check`（e30）；新增/修改规则先在 `registry.json` 登记编号。
8. **严禁**：为过 CI 跳过测试、删除断言、放宽阈值；环境标签不得替代根因。

## 1. 项目速览

<一段话：本仓是什么、技术栈与版本、运行形态、外部依赖、部署形态。>

## 2. 规则源地图（读出处）

| 想找什么           | 去哪读                                                                                  |
| ------------------ | --------------------------------------------------------------------------------------- |
| 组织核心规范       | `standards/core/`（ARCH / DEV / CODE / CMP / TEST / REV / SEC / PERF / DOC / OPS / BR） |
| 语言落地规范       | `standards/lang/typescript/`（coding / naming / testing / 语言专项册）                  |
| 门禁模型与节点契约 | `CI-GATE.md`                                                                            |
| 本仓域规则         | `docs/rules/`（如启用）                                                                 |
| 判例               | `docs/cases/`（索引 README）                                                            |
| 设计档案           | `docs/design/`                                                                          |
| 公开使用文档       | <按语言包：C# 为 `src/*/docs/`；其它按包内约定>                                         |
| 缺陷台账           | GitHub Issues                                                                           |

## 3. 目录契约

| 目录           | 放什么                   | 备注                    |
| -------------- | ------------------------ | ----------------------- |
| `src/`         | <产品与库源码>           | <依赖方向/装配契约指针> |
| `tests/`       | <单元/场景/契约/对抗>    | <哪些进 CI>             |
| `benchmarks/`  | <基准>                   | 显式运行，不进单元 CI   |
| `docs/`        | <rules / cases / design> | 内部面                  |
| <公开文档目录> | <使用文档>               | 公开面                  |
| `scripts/`     | <运维与跑批>             | 幂等、退出码明确        |

**落位铁律**：

1. <新建项目/包的归属与加入构建系统的方式>
2. <构建产物目录必须同步忽略规则>
3. <禁止在约定位置外新建文档目录>

## 4. 硬门槛表（门行不变式 = 未读全文也必须守的底线）

| 任务域      | 全文册                                                                                             | 底线不变式                                                                                                                              |
| ----------- | -------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| 设计/架构   | `core/architecture.md` + 本仓 `docs/rules/design.md`                                               | 设计文档字段齐全；模块边界；依赖单向；单写者状态；容量与降级有账                                                                        |
| 编码        | `core/coding.md` + `lang/<语言>/coding.md` + `lang/<语言>/naming.md` + 本仓 `docs/rules/coding.md` | 命名按语言册（文件/类型/测试/契约面）；公开名改名=契约变更；注释只写当前契约；无空吞；0 警告；常量登记；生成物禁手改                    |
| 实现        | `core/development.md`                                                                              | 失败可辨；取消是预算；资源租还配对；无未观测异步任务                                                                                    |
| 体量/复杂度 | `core/complexity.md` + `lang/<语言>/coding.md`                                                     | 函数 50/80 行、复杂度 15、嵌套 4、参数 5；文件与类型按语言册；依赖束内聚、禁上帝容器（CMP-007）；生成物/迁移/快照豁免；存量基线只降不升 |
| 前端组件    | `lang/typescript/vue.md`                                                                           | SFC 三块可同文件但职责分离；script 不写业务与取数；template 不做转换；样式 scoped 默认；展示组件不发请求不碰 store；props/emits 类型化  |
| 测试        | `core/testing.md` + `lang/<语言>/testing.md` + 本仓 `docs/rules/testing.md`                        | 分层；Skip 底线；超时先取证；确定性故障格；flake=bug                                                                                    |
| 审查        | `core/review.md` + 本仓 `docs/rules/review.md`                                                     | 证据优先；A–H 多维；三态结论；记录随分支                                                                                                |
| 安全        | `core/security.md` + 本仓 `docs/rules/security.md`                                                 | 威胁模型；fail-closed；无降级；输入先验；密钥不落日志                                                                                   |
| 性能        | `core/performance.md` + 本仓 `docs/rules/performance.md`                                           | 基准可复现；多轮分布；阈值登记；三态判定                                                                                                |
| 文档        | `core/documentation.md` + 本仓 `docs/rules/documentation.md`                                       | 类型落位；规范无叙事；公开面不链内部                                                                                                    |
| 分支/发布   | `core/branching.md` + `core/ops.md` + `CI-GATE.md`                                                 | 双线分支；tag 归属；gate 单入口；30 分钟上限；凭据只读环境变量                                                                          |
| 规范自检    | `core/ops.md` OPS-005                                                                              | 规则编号已登记；规范册结构/禁叙事/链接通过 `standards-check`（e30）                                                                     |
| 本仓域规则  | `docs/rules/<域>.md`                                                                               | <本仓专有红线>                                                                                                                          |

## 5. 标准成熟度

| 级别 | 判据                                      |
| ---- | ----------------------------------------- |
| C0   | 本文件（门表 + 规则源指针）               |
| C1   | 引用的规则编号全部在 `registry.json` 登记 |
| C2   | 本栈格式化/lint/类型检查配置在位          |
| C3   | CI 强制执行 format/lint/type/test         |
| C4   | 告警/覆盖率/复杂度/依赖棘轮在位           |

目标：新仓按 C0 起步，随 PR 逐级升到 C3；C4 按仓需要启用。

## 6. 判例

正文 `docs/cases/`，唯一索引 = `docs/cases/README.md`。
新判例手续：dated 正文 + README 加行 + 对应规则册补条款——**不在本文件堆判例叙事**。
