# Python 命名规范

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：Python 工程 owner｜**适用**：Python 包、模块、标识符与契约面
> **关联**：`../../core/coding.md`（CODE-004/009）、`coding.md`、`testing.md`、`README.md`

## 1. 目的与范围

本册定 Python 的大小写、词形与切分口径：包与模块、类与异常、函数与变量、常量、缩写、测试与对外契约面。
类型、异常、资源与打包机制见 `coding.md`；跨语言意图命名与词汇基线见 `core/coding.md` CODE-004/009。

Python 的标识符允许下划线，没有 Go 包名那种硬约束，因此**多词一律用下划线切分，不存在"挤连小写"的正当理由**。机器强制能力：`ruff` 的 `N` 规则集覆盖类名、函数名、参数名、变量名与异常后缀；模块与文件名由审查与目录清单保证。

## 2. 规则索引

| 编号 | 级别 | 规则摘要 | 检查位置 |
|---|---|---|---|
| PY-401 | MUST | 模块/包 snake_case；一文件一职责；`__init__` 只导出 | 目录清单/审查 |
| PY-402 | MUST | 类 PascalCase；异常 `Error` 后缀；枚举成员 UPPER_SNAKE | ruff `N` /审查 |
| PY-403 | MUST | 函数/变量 snake_case；私有 `_` 前缀；禁泛名与内置同名 | ruff `N` /审查 |
| PY-404 | MUST | 常量 UPPER_SNAKE + `Final`；禁函数内定义常量 | 常量清单/审查 |
| PY-405 | MUST | 缩写小写或类名全大写；同仓不并存两种写法 | 命名扫描/审查 |
| PY-406 | MUST | 测试 `test_<unit>.py`、`test_<behavior>_<condition>` | 测试名扫描 |
| PY-407 | MUST | `__all__` 显式导出；配置/环境变量/CLI 参数词形 | 导入面审查 |
| PY-408 | MUST | 裸数值单位入名；时间 `_at` 带时区；金额 `Decimal` 带币种 | 字段审查 |

## 3. 规则

### PY-401 包与模块

- **级别**：MUST
- **规则**：包目录与模块文件一律 snake_case，多个词用下划线分隔（`ask_quota.py`），禁止连字符、camelCase 与无分隔多词（`askquota.py`）；模块名用单数领域名词，一个文件一个主职责；`__init__.py` 只做导出、版本与包文档，不放业务逻辑；私有模块以 `_` 开头；禁止 `utils.py` / `common.py` / `helpers.py` / `misc.py`。
- **理由**：模块名即 import 路径，改名会破坏调用方；下划线是 Python 生态唯一被工具与文档共同接受的切分方式。
- **检查**：目录与文件清单；导入图；审查；`ruff` 的 `N999` 在启用时纳入。
- **例外**：单文件脚本放 `scripts/`，不建包。
- **判例**：仓 `docs/cases/` 索引。

### PY-402 类与异常

- **级别**：MUST
- **规则**：类名 PascalCase；异常类以 `Error` 结尾（`QuotaExceededError`），基类按领域命名；抽象基类与 `Protocol` 用能力名词（`Store`、`Embedder`），禁止 `I` 前缀与 `Interface` / `Impl` 后缀；枚举类 PascalCase、成员 UPPER_SNAKE；类型别名 PascalCase；`TypeVar` 用 `T`，多参数用 `KT` / `VT` 或带约束语义的名；数据类用名词，不用 `Data` / `Info` 收尾。
- **理由**：异常后缀让 `except` 子句一眼可辨；`Impl` 与 `I` 前缀是其他语言的迁移残留。
- **检查**：`ruff` 的 `N801` / `N818`；类清单；审查。
- **例外**：与外部库基类对齐时保留原名并注释。
- **判例**：仓 `docs/cases/` 索引。

### PY-403 函数与变量

- **级别**：MUST
- **规则**：函数、方法与变量 snake_case；函数以动词或动词短语开头；返回布尔用 `is_` / `has_` / `can_` / `should_` 前缀；私有成员与辅助函数以 `_` 开头，双下划线仅用于真实的名称改写；禁止与内置同名（`id`、`type`、`list`、`input`、`format`）；禁止 `data` / `info` / `temp` / `result` / `obj` / `value` 单独作名；禁止拼音与中英混写。
- **理由**：遮蔽内置名会让同文件的后续调用出现难查的类型错误；无信息量的泛名让审查无法判断意图。
- **检查**：`ruff` 的 `N802` / `N803` / `N806` / `A` 规则（启用时）；审查。
- **例外**：实现外部接口或回调签名时按对方参数名。
- **判例**：仓 `docs/cases/` 索引。

### PY-404 常量

- **级别**：MUST
- **规则**：模块级常量 UPPER_SNAKE 并用 `Final` 注解（`MAX_RETRY: Final = 5`）；类内常量同样 UPPER_SNAKE；常量集中在模块顶部或 `constants.py`（按域建文件，不建全局大杂烩）；禁止在函数体内定义"常量"；配置默认值与常量分开，默认值属于配置模型。
- **理由**：大写是 Python 唯一的常量信号；函数内大写名会被误读为模块常量，实际每次调用都会重建。
- **检查**：常量清单；`Final` 注解；审查。
- **例外**：循环内的临时不变值按局部变量命名。
- **判例**：仓 `docs/cases/` 索引。

### PY-405 缩写与大小写

- **级别**：MUST
- **规则**：函数与变量中的缩写小写（`user_id`、`url`、`http_client`、`api_key`）；类名中的缩写全大写（`HTTPClient`、`URLParser`、`JSONCodec`）；同一仓禁止 `HTTPClient` 与 `HttpClient`、`user_id` 与 `userId` 两种写法并存。
- **理由**：缩写大小写混写会让 grep 与重命名漏改；PEP 8 允许类名中缩写全大写，正好与函数变量的全小写形成稳定对照。
- **检查**：命名扫描；审查；`ruff` 的 `N` 规则集覆盖部分场景。
- **例外**：外部 API 字段按对方契约，在序列化层显式映射。
- **判例**：仓 `docs/cases/` 索引。

### PY-406 测试命名

- **级别**：MUST
- **规则**：测试文件 `tests/test_<unit>.py`，多词用下划线；测试函数 `test_<behavior>_<condition>`（`test_ask_quota_rejects_anonymous`），禁止 `test_1` / `test_case` 这类无名测试；测试类 `Test<Unit>`；fixture 用名词短语，工厂 fixture 用 `make_<x>`；`pytest.mark.parametrize` 的 `ids` 用短横线短语；集成测试放 `tests/integration/` 并按 marker 门控。
- **理由**：`pytest -k` 与失败报告直接使用函数名，名字就是测试的对外说明。
- **检查**：测试名正则；审查。
- **例外**：参数化用例的生成名由 `ids` 控制，允许短横线。
- **判例**：仓 `docs/cases/` 索引。

### PY-407 导出与契约面命名

- **级别**：MUST
- **规则**：包的公开面用 `__all__` 显式列出，禁止依赖"没有下划线就是公开"的隐式约定；配置键 snake_case；环境变量 UPPER_SNAKE 并带仓前缀；CLI 参数用 kebab-case（`--dry-run`），`argparse` 的 `dest` 保持 snake_case；内部 JSON 字段 snake_case，外部契约按对方字段并在序列化层映射；公开名改名按 CODE-009 的契约变更处理。
- **理由**：`__all__` 是 Python 唯一可机械读取的公开面；隐式导出会让内部重构变成外部破坏。
- **检查**：`__all__` 与导出清单；配置与环境变量清单；审查。
- **例外**：单文件脚本不需要 `__all__`。
- **判例**：仓 `docs/cases/` 索引。

### PY-408 单位、时间与金额

- **级别**：MUST
- **规则**：裸数值必须单位入名（`timeout_ms`、`size_bytes`、`retry_count`）；`datetime` 字段以 `_at` 结尾且必须是 timezone-aware；周期用 `interval`；金额用 `Decimal` 并在名字中带币种（`amount_usd`），禁止 `float` 表示金额；比例与百分比区分命名（`ratio` 与 `pct`）。
- **理由**：单位只在注释里等于没有单位；naive datetime 在跨时区比较时静默出错；浮点金额会累积舍入误差。
- **检查**：字段类型与名称对照；审查。
- **例外**：与外部 schema 对齐时按对方字段，注释换算关系。
- **判例**：仓 `docs/cases/` 索引。

## 4. 审查核对清单

- [ ] PY-401 模块 snake_case、一文件一职责、`__init__` 无业务逻辑？
- [ ] PY-402 类 PascalCase、异常 `Error` 后缀、无 `I`/`Impl`？
- [ ] PY-403 函数变量 snake_case、私有前缀、无泛名与内置遮蔽？
- [ ] PY-404 常量 UPPER_SNAKE + `Final`、无函数内常量？
- [ ] PY-405 缩写词形统一、无两种写法并存？
- [ ] PY-406 测试文件与函数命名、参数化 `ids` 可读？
- [ ] PY-407 `__all__` 显式、配置/环境变量/CLI 词形正确？
- [ ] PY-408 单位入名、时间带时区、金额 `Decimal` 带币种？

## 5. 关联与边界

类型与异常机制见 `coding.md`，测试形态见 `testing.md`，模型与数据组件见 `ml.md`；跨语言命名基线见 `../../core/coding.md` CODE-009。
