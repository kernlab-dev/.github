# Python 编码规范

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：Python 工程 owner｜**适用**：Python 源码、脚本与包
> **关联**：`../../core/coding.md`、`../../core/development.md`、`README.md`

## 1. 目的与范围

本册是 `core/coding.md` 与 `core/development.md` 在 Python 上的落地：类型、异常、资源、并发、依赖、配置、日志与脚本。
通用条款直接引用核心册，本册只写 Python 特有判据。

## 2. 规则索引

| 编号 | 级别 | 规则摘要 | 检查位置 |
|---|---|---|---|
| PY-101 | MUST | 公共接口全类型注解；禁裸 `Any`；mypy 按仓 strict/ratchet | mypy CI |
| PY-102 | MUST | 禁裸 `except`；捕获具体异常；`raise ... from` 保留链 | ruff/审查 |
| PY-103 | MUST | 资源用 `with`/上下文管理器；失败路径也释放 | 代码扫描/审查 |
| PY-104 | MUST | asyncio 任务持有并可取消；线程池关闭；事件循环内禁阻塞 | 并发审查 |
| PY-105 | MUST | PEP 621 `pyproject.toml`；`uv.lock` 入库；禁 `setup.py` 与裸 pip 安装 | 打包审计 |
| PY-106 | MUST | 配置集中解析；密钥只环境变量；禁 `eval`/`exec` | 代码扫描 |
| PY-107 | MUST | 标准 `logging`；库不配置 root；惰性格式化；日志无秘密 | 代码扫描 |
| PY-108 | MUST | CLI 用 `argparse` + `__main__` 入口；幂等；退出码明确 | 脚本审查 |
| PY-109 | MUST | 不可信输入禁 pickle/marshal、yaml 用 safe_load、subprocess 禁 shell | 安全扫描 |
| PY-110 | MUST | import 无副作用：不联网/不写盘/不起子进程；入口显式 | 导入审计 |
| PY-111 | MUST | 体量与复杂度：模块 400/800、函数 40/80、复杂度 15、依赖 8 | ruff/审查 |

## 3. 规则

### PY-101 类型注解

- **级别**：MUST
- **规则**：公共函数、方法与类属性必须有类型注解，返回类型不得省略；禁止裸 `typing.Any`（确需时限定在边界并用 `cast` 收口）；新仓 mypy 默认 `strict`，存量仓按模块 ratchet（只收紧不放松）；`# type: ignore` 必须带错误码与理由。
- **理由**：注解是 Python 的契约与静态分析入口；`Any` 扩散会让类型检查失效。
- **检查**：mypy；`Any` 与 `type: ignore` 扫描。
- **例外**：动态元编程边界，需局部隔离并注明。
- **判例**：仓 `docs/cases/` 索引。

### PY-102 异常处理

- **级别**：MUST
- **规则**：禁止裸 `except:` 与 `except Exception: pass`；捕获具体异常类型；跨层传播用 `raise NewError(...) from e` 保留异常链；库层不吞掉调用方需要知道的错误；错误信息包含可行动上下文，不含密钥；CLI 入口按失败类型返回非零退出码。
- **理由**：裸捕获会吞掉取消与系统退出；丢失异常链会让根因不可见。
- **检查**：`except` 扫描；`raise ... from`；退出码。
- **例外**：显式 best-effort 收尾，需注释为什么安全。
- **判例**：仓 `docs/cases/` 索引。

### PY-103 资源管理

- **级别**：MUST
- **规则**：文件、网络连接、数据库会话、锁与临时资源必须用 `with` 或显式上下文管理器；自定义资源实现 `__enter__/__exit__` 或 `contextlib.contextmanager`；失败路径同样释放；临时路径使用 `tempfile`/`pathlib`，不手拼字符串。
- **理由**：Python 依赖引用计数释放，异常路径容易泄漏句柄与锁。
- **检查**：资源创建点；`with` 覆盖；失败路径审查。
- **例外**：进程级常驻资源由生命周期管理，需注明。
- **判例**：仓 `docs/cases/` 索引。

### PY-104 并发与异步

- **级别**：MUST
- **规则**：`asyncio.create_task` 创建的 task 必须被持有并在退出时取消/等待，禁止 fire-and-forget；事件循环内禁止阻塞调用（CPU 密集或同步 I/O 用 `asyncio.to_thread`/`run_in_executor`）；线程池/进程池必须显式关闭；共享可变状态用锁或限定单写者；`async with`/`async for` 资源同样遵循 PY-103。
- **理由**：未持有的 task 会被垃圾回收并静默丢失异常；阻塞事件循环会让整个服务停顿。
- **检查**：`create_task` 使用点；`to_thread`；池关闭；锁范围。
- **例外**：进程级常驻后台任务，需在模块文档声明退出条件。
- **判例**：仓 `docs/cases/` 索引。

### PY-105 依赖与打包

- **级别**：MUST
- **规则**：项目元数据用 PEP 621 `pyproject.toml`；依赖用 uv 管理，`uv.lock` 入库；禁止 `setup.py`/`setup.cfg` 旧式打包；禁止在 CI 中裸 `pip install`（一律 `uv sync --frozen`）；运行依赖与开发依赖分组（`dependency-groups`）；新增依赖需 owner 审视许可证与维护性。
- **理由**：锁文件是构建可复现的前提；裸 pip 会绕过锁并漂移。
- **检查**：`pyproject.toml`；`uv.lock` diff；CI 安装命令。
- **例外**：单文件脚本可仅声明标准库，不建包。
- **判例**：仓 `docs/cases/` 索引。

### PY-106 配置与密钥

- **级别**：MUST
- **规则**：配置集中解析为结构化对象（dataclass 或 pydantic-settings），业务代码不直接读 `os.environ`；密钥、令牌只从环境变量或密钥注入读取，禁止入库、回显或写日志；禁止对不可信输入使用 `eval`/`exec`；解析失败 fail-loud 并给出缺失项。
- **理由**：散落的环境变量读取会制造隐式依赖与不一致默认值。
- **检查**：`os.environ` 读取点；`eval/exec` 扫描；脱敏。
- **例外**：进程启动引导代码可读环境变量，需集中在一处。
- **判例**：仓 `docs/cases/` 索引。

### PY-107 日志

- **级别**：MUST
- **规则**：使用标准库 `logging`，按模块取 logger（`logging.getLogger(__name__)`）；库代码不配置 root logger 与 handler，由应用入口统一配置；日志参数用惰性 `%s` 占位，禁止 f-string 拼日志；结构化输出可用 JSON formatter；日志不得包含密钥、令牌与个人敏感信息。
- **理由**：库配置 root 会劫持宿主应用日志；f-string 在禁用级别也产生开销。
- **检查**：logger 获取；root 配置点；日志脱敏。
- **例外**：CLI 脚本可在入口配置一次 basicConfig。
- **判例**：仓 `docs/cases/` 索引。

### PY-108 CLI 与脚本

- **级别**：MUST
- **规则**：可执行脚本必须提供 `if __name__ == "__main__":` 入口；参数解析用 `argparse`（或已登记 CLI 框架），不手写 `sys.argv` 下标；脚本必须幂等可重入；退出码区分成功/失败/用法错误；数据输出走 stdout，日志与进度走 stderr；破坏性操作必须有显式确认或 dry-run。
- **理由**：脚本是运维面，入口与退出码决定能否被自动化安全调用。
- **检查**：入口形态；argparse；退出码；stdout/stderr 分离。
- **例外**：一次性探针，需标注不承诺幂等。
- **判例**：仓 `docs/cases/` 索引。

### PY-109 输入与反序列化安全

- **级别**：MUST
- **规则**：不可信输入禁止 `pickle` / `marshal` 反序列化；YAML 一律 `yaml.safe_load`；JSON/消息体解析前校验大小上限；`subprocess` 使用参数列表，禁止 `shell=True` 与字符串拼接命令；文件路径 `resolve()` 后校验仍在根目录内（含 `..` 负例）；HTTP 客户端不得关闭证书校验。
- **理由**：反序列化与命令拼接是 Python 最常见的远程执行入口。
- **检查**：`pickle/marshal/eval` 扫描；`safe_load`；`subprocess` 调用；路径校验测试。
- **例外**：仅处理本进程自己产生且带完整性校验的缓存文件，需注明。
- **判例**：仓 `docs/cases/` 索引。

### PY-110 导入与副作用

- **级别**：MUST
- **规则**：模块 import 不得产生网络请求、磁盘写入、子进程启动或全局可变状态初始化；配置解析、连接创建与模型加载必须在显式入口（`main()` / `cli()` / 应用工厂）执行；包级单例只允许惰性初始化并可测试替换。
- **理由**：import 副作用会让测试、CLI 帮助与打包工具意外触发 I/O。
- **检查**：模块顶层语句；入口函数；单例初始化点。
- **例外**：纯常量与类型定义。
- **判例**：仓 `docs/cases/` 索引。

### PY-111 体量与复杂度

- **级别**：MUST
- **规则**：模块有效行软阈值 400、硬上限 800；函数有效行 40/80；圈复杂度 10/15；嵌套深度 3/4；参数个数 4/5（`self` / `cls` 不计）；单类公共方法 20/30；直接依赖 5/8。模块按领域拆分，禁止把新增逻辑继续堆进 `utils.py` / `common.py`。`ruff` 启用 `C901`（配合 `[tool.ruff.lint.mccabe] max-complexity = 10`）、`PLR0912`、`PLR0913`、`PLR0915`；测试与迁移目录按 `per-file-ignores` 豁免行数与语句数，但函数复杂度仍受约束。
- **理由**：Python 模块常被当作杂物抽屉；圈复杂度与参数个数是唯一能静态判定"这个函数已经装不下"的信号。
- **检查**：`ruff check`；行数与基线脚本；审查。
- **例外**：迁移、生成代码、vendored 与测试 fixture 按路径豁免；`scripts/` 下的单文件脚本按模块硬上限执行，不因"一次性"放宽。
- **判例**：仓 `docs/cases/` 索引。

## 4. 审查核对清单

- [ ] PY-101 公共接口注解完整、无裸 Any、mypy 通过？
- [ ] PY-102 无裸 except、异常链保留、退出码明确？
- [ ] PY-103 资源 with、失败路径释放？
- [ ] PY-104 task 持有可取消、事件循环无阻塞、池关闭？
- [ ] PY-105 pyproject + uv.lock、无 setup.py/裸 pip？
- [ ] PY-106 配置集中、密钥环境变量、无 eval/exec？
- [ ] PY-107 标准 logging、库不配 root、无秘密？
- [ ] PY-108 `__main__` + argparse、幂等、stdout/stderr 分离？
- [ ] PY-109 无 pickle/marshal、yaml safe_load、subprocess 无 shell？
- [ ] PY-110 import 无副作用、入口显式？
- [ ] PY-111 模块/函数行数、复杂度、公共方法与依赖在阈值内？

## 5. 关联与边界

通用编码条款见 `../../core/coding.md`；实现层失败、并发与资源见 `../../core/development.md`；测试见 `testing.md`；仓模板见 `../../templates/repo-scaffold/python/`。