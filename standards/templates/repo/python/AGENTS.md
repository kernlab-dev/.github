# AGENTS.md —— <仓库名> 规则入口（门 + 地图）

> **规则源**：组织标准 [`standards/README.md`](https://github.com/kernlab-dev/.github/blob/main/standards/README.md)；
> Python 语言包 [`standards/lang/python/`](https://github.com/kernlab-dev/.github/tree/main/standards/lang/python)
> **本仓规则全文**：`docs/rules/`（索引 = README）；**判例**：`docs/cases/`；**成熟度**：C0

## ⚠️ 执行铁律（每次操作前必查——违反任何一条 = 立即停止并纠正）

1. **开工前**：按任务域查 §4 硬门槛表，读对应规则全文再动手。
2. **改代码后本地全门**：`uv run ruff format --check . && uv run ruff check . && uv run mypy src && uv run pytest`——全绿才能提交。
3. **依赖变更**：用 `uv add` / `uv lock`，`uv.lock` 必须随提交入库；禁止裸 `pip install`。
4. **发现卡死/挂死**：先取证（栈、日志、`py-spy dump`）再终止；禁止先杀后取证。
5. **严禁**：为过 CI 跳过测试、删除断言、放宽阈值；环境标签不得替代根因。
6. **提交前**：本地过格式化/lint/类型/测试；PR 描述含变更、验证、影响面与回滚。

## 1. 项目速览

<一段话：本仓是什么、Python 版本、运行形态（CLI/服务/Sidecar）、外部依赖。>

## 2. 规则源地图

| 想找什么 | 去哪读 |
|---|---|
| 组织核心规范 | `standards/core/`（ARCH/DEV/CODE/TEST/REV/SEC/PERF/DOC/OPS/BR） |
| Python 落地规范 | `standards/lang/python/`（coding / testing / ml） |
| 本仓域规则 | `docs/rules/`（索引 + 各册） |
| 判例 | `docs/cases/`（索引 README） |
| 设计档案 | `docs/design/` |
| 使用文档（公开面） | `src/*/docs/` 或仓根 `README.md` |
| 缺陷台账 | GitHub Issues |

## 3. 目录契约

| 目录 | 放什么 | 备注 |
|---|---|---|
| `src/<package>/` | 可安装包（src 布局） | 导入方向：入口 → 域 → 基础设施适配 |
| `tests/` | 单元测试 | 默认跑，禁真实网络 |
| `tests/integration/` | 集成测试 | `@pytest.mark.integration`，CI 显式执行 |
| `scripts/` | 单文件运维与跑批脚本 | 幂等、退出码明确 |
| `docs/` | rules / cases / design | 内部面 |

**落位铁律**：

1. 可导入代码只在 `src/<package>/`；不在仓根放模块。
2. 集成测试与单元测试分目录；集成必须打 marker。
3. 不在约定位置外新建 `.md` 文档目录。

## 4. 硬门槛表（门行不变式 = 未读全文也必须守的底线）

| 任务域 | 全文册 | 底线不变式 |
|---|---|---|
| 设计/架构 | `standards/core/architecture.md` | 设计文档字段齐全；模块边界；依赖单向；单写者状态；容量与降级有账 |
| 编码 | `standards/core/coding.md` + `standards/lang/python/coding.md` | 公共接口全注解；无裸 except；资源 `with`；无 import 副作用；输入反序列化安全 |
| 实现 | `standards/core/development.md` | 失败可辨；取消是预算；任务持有可取消；资源失败路径也释放 |
| 测试 | `standards/core/testing.md` + `standards/lang/python/testing.md` | 单元/集成 marker 分离；Skip 底线；无固定 sleep；flake=bug |
| 审查 | `standards/core/review.md` | 证据优先；A–H 多维；三态结论；记录随分支 |
| 安全 | `standards/core/security.md` + `standards/lang/python/coding.md` PY-109 | 威胁模型；密钥只环境变量；路径根内校验；禁 pickle/shell |
| 性能 | `standards/core/performance.md` | 基准可复现；多轮分布；阈值登记；三态判定 |
| 文档 | `standards/core/documentation.md` | 类型落位；规范无叙事；公开面不链内部 |
| CI/发布 | `standards/core/ops.md` + `CI-GATE.md` | gate 单入口；30 分钟上限；tag 发布 |
| <本仓域规则> | `docs/rules/<域>.md` | <本仓专有红线> |

## 5. 判例

正文 `docs/cases/`，唯一索引 = `docs/cases/README.md`。
新判例手续：dated 正文 + README 加行 + 对应规则册补条款——**不在本文件堆判例叙事**。