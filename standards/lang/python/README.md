# Python 语言包

> **文档类型**：规范（语言包）｜**状态**：规划（规则编号未分配）｜**所有者**：Python 工程 owner｜**适用**：Python 服务、脚本与数据/ML 组件
> **关联**：`../../core/`、`../../README.md`

## 1. 范围

本包覆盖 Python 应用、CLI 脚本与 ML/数据处理组件：工具链、工程布局、Ruff/类型检查、pytest、依赖与虚拟环境。
通用条款引用 `core/`，本包不复述。

## 2. 工具链目标

| 组件 | 版本 | 说明 |
|---|---|---|
| Python | 3.13 | 组织自建机预装 CPython 3.13（uv 管理） |
| 依赖与虚拟环境 | uv 0.13.x | `uv.lock` 入库；`uv sync --frozen` 安装 |
| 格式化 | `ruff format` | CI 用 `--check` |
| Lint | `ruff check` | 规则集随 `pyproject.toml` 钉定 |
| 类型检查 | mypy（按仓启用） | 新代码默认开启严格模式 |
| 测试 | pytest | 单元与集成分目录 |
| 打包 | `pyproject.toml`（PEP 621） | 不使用 `setup.py` |

## 3. 工程布局（目标）

```
src/<package>/      源码（可安装包）
tests/              单元测试
tests/integration/  集成测试（独立运行）
scripts/            运维与跑批脚本
docs/               内部文档
```

## 4. 配置清单（目标）

| 文件 | 作用 |
|---|---|
| `pyproject.toml` | 项目元数据、依赖、ruff/mypy/pytest 配置 |
| `uv.lock` | 锁文件，必须入库 |
| `.python-version` | 解释器钉版 |

## 5. 命令矩阵（目标）

| 阶段 | 命令 |
|---|---|
| 安装 | `uv sync --frozen` |
| format | `uv run ruff format --check .` |
| lint | `uv run ruff check .` |
| type | `uv run mypy src` |
| test | `uv run pytest -q` |

CI 走组织 `reusable-v10-ci.yml` 的 `stacks: python`；自建机使用 `toolchain_mode: preinstalled`。

## 6. 待落地

规则编号段 `PY-1xx`（编码）、`PY-2xx`（测试）、`PY-3xx`（数据/ML 组件）在 `registry.json` 注册后生效。
抽取来源：现有 Python 脚本与 ML 组件的 uv/ruff/pytest 实践。

## 7. 与核心册的映射（草案）

| 核心条款 | Python 落地 |
|---|---|
| DEV-001 失败模型 | 禁止裸 `except:`；异常链保留 |
| DEV-005 API 契约 | `__all__` 与类型注解即公开面 |
| DEV-006 依赖治理 | uv 锁文件 + 依赖组 |
| CODE-007 静态门禁 | ruff format / ruff check / mypy |
| TEST-001 分层 | 单元与集成分目录，集成不进单元门 |
| CODE-005 常量 | 枚举与常量集中，禁散落字面量 |