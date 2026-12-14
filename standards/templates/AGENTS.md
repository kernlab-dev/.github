# AGENTS.md —— <仓库名> 规则入口（门 + 地图）

> 本文件只保留每会话必载的部分：执行铁律、规则源地图、目录契约、硬门槛表。
> **组织标准**：<链到 .github/standards/README.md>（核心册 + `<语言>` 语言包）
> **本仓规则全文**：`docs/rules/`（索引 = `docs/rules/README.md`）
> **判例**：`docs/cases/`（索引 = 其 README）；设计档案：`docs/design/`
> **标准成熟度**：C<N>（判据见标准 OPS-004）

## ⚠️ 执行铁律（每次操作前必查——违反任何一条 = 立即停止并纠正）

1. **开工前**：按任务域查 §4 硬门槛表，读对应规则全文再动手——门行只是底线，不是全文。
2. **改代码后**：<本栈构建命令> 必须 0 error / 0 warning；确认产物晚于最后编辑再跑测试。
3. **长跑/压测前**：确认无残留进程；确认二进制/产物含最新代码。
4. **发现卡死**：先取证（栈/转储/线程快照）再终止；禁止先杀后取证。
5. **提交前**：本地过格式化/lint/类型检查；PR 描述含变更、验证、影响面与回滚。
6. **严禁**：为过 CI 跳过测试、删除断言、放宽阈值；环境标签不得替代根因。

## 1. 项目速览

<一段话：本仓是什么、技术栈、运行时、部署形态、外部依赖。>

## 2. 规则源地图（读出处）

| 想找什么 | 去哪读 |
|---|---|
| 组织核心规范 | `.github/standards/core/`（ARCH/DEV/CODE/TEST/REV/SEC/PERF/DOC/OPS） |
| 语言落地规范 | `.github/standards/lang/<语言>/` |
| 本仓域规则 | `docs/rules/`（索引 + 各册） |
| 判例 | `docs/cases/`（索引 README） |
| 设计档案 | `docs/design/` |
| 使用文档（公开面） | `src/*/docs/` |
| 文档站源 | `docs-site/` |
| 缺陷台账 | GitHub Issues |

## 3. 目录契约

| 目录 | 放什么 | 备注 |
|---|---|---|
| `src/` | <产品与库源码> | <依赖方向/装配契约指针> |
| `tests/` | <单元/场景/契约/对抗> | <哪些进 CI> |
| `benchmarks/` | <基准> | 显式运行，不进单元 CI |
| `docs/` | <rules / cases / design> | 内部面 |
| `src/*/docs/` | <使用文档> | 公开面 |
| `scripts/` | <运维与跑批> | — |

**落位铁律**：

1. <新建项目/包的归属与加入构建系统的方式>
2. <构建产物目录必须同步忽略规则>
3. <禁止在约定位置外新建文档目录>

## 4. 硬门槛表（门行不变式 = 未读全文也必须守的底线）

| 任务域 | 全文册 | 底线不变式 |
|---|---|---|
| 设计/架构 | `standards/core/architecture.md` + 本仓 `docs/rules/design.md` | 设计文档字段齐全；模块边界；依赖单向；单写者状态；容量与降级有账 |
| 编码 | `standards/core/coding.md` + `<语言包 coding>` + 本仓 `docs/rules/coding.md` | 注释只写当前契约；无空吞；0 警告；常量登记；生成物禁手改 |
| 实现 | `standards/core/development.md` | 失败可辨；取消是预算；资源租还配对；无未观测异步任务 |
| 测试 | `standards/core/testing.md` + `<语言包 testing>` + 本仓 `docs/rules/testing.md` | 分层；Skip 底线；超时先取证；确定性故障格；flake=bug |
| 审查 | `standards/core/review.md` + 本仓 `docs/rules/review.md` | 证据优先；A–H 多维；三态结论；记录随分支 |
| 安全 | `standards/core/security.md` | 威胁模型；fail-closed；无降级；输入先验；密钥不落日志 |
| 性能 | `standards/core/performance.md` + 本仓 `docs/rules/performance.md` | 基准可复现；多轮分布；阈值登记；三态判定 |
| 文档 | `standards/core/documentation.md` + 本仓 `docs/rules/documentation.md` | 类型落位；规范无叙事；公开面不链内部 |
| CI/发布 | `standards/core/ops.md` + `CI-GATE.md` | gate 单入口；30 分钟上限；tag 发布；凭据只读环境变量 |
| <本仓域规则> | `docs/rules/<域>.md` | <本仓专有红线> |

## 5. 判例

正文 `docs/cases/`，唯一索引 = `docs/cases/README.md`。
新判例手续：dated 正文 + README 加行 + 对应规则册补条款——**不在本文件堆判例叙事**。