# Python 语言包

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：Python 工程 owner｜**适用**：Python 服务、CLI 与 ML/数据组件
> **关联**：`../../core/`（语言无关条款）、`coding.md`、`naming.md`、`testing.md`

## 1. 范围

本包只写 **Python 落地差异**：工具链、工程布局、命名、类型与异常、并发、依赖与打包、配置与日志、CLI、测试。
语言无关条款引用 `core/`，本包不复述。

## 2. 工具链基线

| 组件 | 版本 | 说明 |
|---|---|---|
| Python | 3.13 | 组织自建机预装 CPython 3.13（uv 管理）；仓内 `.python-version` 钉定 |
| 依赖与环境 | uv 0.13.x | `uv sync --frozen` 安装；`uv.lock` 入库 |
| 格式化 | `ruff format` | CI 用 `--check` |
| Lint | `ruff check` | 规则集随 `pyproject.toml` 钉定 |
| 类型检查 | mypy | 新代码默认 `strict`；存量仓可按模块 ratchet |
| 测试 | pytest | 单元与集成分目录；集成用 marker 门控 |
| 打包 | PEP 621 `pyproject.toml` | 禁用 `setup.py` |

## 3. 工程布局

```
src/<package>/      可安装包（src 布局，避免隐式路径导入）
tests/              单元测试
tests/integration/  集成测试（marker/环境门控）
scripts/            单文件运维与跑批脚本
docs/               内部文档
```

**布局铁律**：

1. 可安装代码放 `src/<package>/`，不在仓库根直接放可导入模块。
2. 单文件脚本放 `scripts/`，共享逻辑抽到包内，不在脚本之间互相 import 文件名。
3. 测试目录不在 `src/` 内；集成测试与单元测试分目录并用 marker 区分。
4. 新增子包必须有 `__init__.py` 与明确职责，不建 `utils`/`common` 大杂烩。

## 4. 命令矩阵

| 阶段 | 命令 |
|---|---|
| 安装 | `uv sync --frozen` |
| format | `uv run ruff format --check .` |
| lint | `uv run ruff check .` |
| type | `uv run mypy src` |
| test | `uv run pytest -q` |
| 集成 | `uv run pytest -m integration`（显式运行） |
| 构建 | `uv build` |

CI 走组织 `reusable-v10-ci.yml` 的 `stacks: python`。
Python 仓脚手架见 [`../../templates/repo-scaffold/python/`](../../templates/repo-scaffold/python/)。

## 5. 册索引

| 册 | 内容 | 编号段 |
|---|---|---|
| `coding.md` | 类型注解、异常、资源、并发、依赖与打包、配置与密钥、日志、CLI、输入安全、导入副作用、体量与复杂度 | `PY-101`–`PY-111` |
| `naming.md` | 模块、类与异常、函数与变量、常量、缩写、测试、导出面、单位与金额 | `PY-401`–`PY-408` |
| `testing.md` | pytest 形态、时间等待、集成门、覆盖率与基准 | `PY-201`–`PY-204` |
| `ml.md` | 模型产物、设备与批处理、可复现、长任务资源、数据边界 | `PY-301`–`PY-305` |

## 6. 与核心册的映射

| 核心条款 | Python 落地 |
|---|---|
| ARCH-002/003 模块边界 | `src/<package>` 包边界与导入方向（PY-105） |
| DEV-001 失败模型 | 异常分类与异常链（PY-102） |
| DEV-002 取消与超时 | asyncio 取消传播与超时（PY-104） |
| DEV-003 并发 | 任务持有、线程池关闭（PY-104） |
| DEV-004 资源与池 | `with` 与上下文管理器（PY-103） |
| DEV-005 API 契约 | 类型注解即公开面（PY-101） |
| CODE-007 静态门禁 | ruff format/check + mypy（README §4） |
| CODE-004/009 命名 | 模块、测试与导出面的 Python 口径（PY-401–PY-408） |
| CMP-002/003 体量与职责 | 模块/函数阈值与 `ruff` 映射（PY-111） |
| TEST-001 分层 | 单元/集成 marker 分离（PY-203） |

## 7. 成熟度目标

| 级别 | Python 仓判据 |
|---|---|
| C0 | `AGENTS.md` 门表 + 规则源指针 |
| C1 | 引用的 `PY-*` 编号全部登记 |
| C2 | `pyproject.toml` + `uv.lock` + ruff/mypy/pytest 配置在位 |
| C3 | CI 执行 format/lint/type/test |
| C4 | 覆盖率/类型覆盖/依赖棘轮在位 |