# C# 命名规范

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：C# 工程 owner｜**适用**：C# 类型、成员、文件与契约面
> **关联**：`../../core/coding.md`（CODE-004/009）、`coding.md`、`testing.md`、`diagnostics.md`、`README.md`

## 1. 目的与范围

本册只定 C# 命名的**工具强制清单与工具盲区**：`.editorconfig` 命名样式、分析器规则、文件与测试命名、契约面命名。
C# 的大小写本身沿用 .NET 设计准则，不在此重写风格指南；跨语言意图命名与词汇基线见 `core/coding.md` CODE-004/009。

"标准自动规范"只在被配置时才成立：`.editorconfig` 缺失时命名规则依赖默认分析器集，实际不可控。本册要求每仓显式定义命名样式，并由 CI 验证，而不是依赖 IDE 提示。

## 2. 规则索引

| 编号 | 级别 | 规则摘要 | 检查位置 |
|---|---|---|---|
| CS-401 | MUST | `.editorconfig` 显式命名样式 + CA 命名规则 + CI 验证 | 配置审查/CI |
| CS-402 | MUST | 类型/接口/枚举/类型参数词形；文件名=类型名 | 类型清单/文件对照 |
| CS-403 | MUST | 成员/字段/参数/常量词形；异步 `Async` 后缀 | IDE1006/审查 |
| CS-404 | MUST | 缩写按 CA1709：两字母全大写，三字母以上首字母大写 | CA1709/审查 |
| CS-405 | MUST | 测试 `Subject_Scenario_Expected` 下划线分段 | 测试名扫描 |
| CS-406 | MUST | 配置键/环境变量/诊断 ID/公开 API 的契约面命名 | 契约清单/审查 |

## 3. 规则

### CS-401 命名工具链

- **级别**：MUST
- **规则**：仓根 `.editorconfig` 必须显式定义 `dotnet_naming_rule` / `dotnet_naming_style` 组，覆盖类型、接口、枚举、委托、公共成员、常量、静态只读字段、私有字段、参数与局部变量；接口 `I` 前缀与私有字段 `_` 前缀由命名样式强制。CA1707（公开成员无下划线）、CA1709（缩写大小写）、CA1711（错误后缀）、CA1716（关键字）、CA1720（类型名）、CA1721（属性与 get 方法同名）必须启用并由 `TreatWarningsAsErrors` 阻断；私有字段的 `_camelCase` 由命名样式定义，不靠 CA1707。`dotnet format --verify-no-changes` 进 CI，命名违规必须在 CI 失败而不是只在 IDE 提示。禁用 `#pragma` 或 `.globalconfig` 静默关闭命名规则；确需豁免时按 `core/coding.md` CODE-007 带理由并限定路径。
- **理由**：命名准则是唯一能用零成本机械检查覆盖全仓的规范；缺配置时"自动规范"并不存在。
- **检查**：`.editorconfig` 命名节；`dotnet format --verify-no-changes`；分析器严重度清单。
- **例外**：生成代码目录按生成器命名，通过 `.editorconfig` 的路径节整体豁免。
- **判例**：仓 `docs/cases/` 索引。

### CS-402 类型与文件

- **级别**：MUST
- **规则**：类、结构、记录、枚举、委托用 PascalCase；接口以 `I` 开头且其后为 PascalCase 名词；枚举用单数名词、成员 PascalCase；类型参数用 `T`，多参数用 `TKey` / `TValue` 语义名；禁止 `Type` / `Class` / `Impl` 后缀；接口的实现类型用领域名词（`IStore` 由 `Store` 实现），不得叫 `StoreImpl`。文件名等于类型名（`AskQuota.cs`），目录名 PascalCase 且与命名空间一致；一个文件一个公共类型（CS-109），文件名禁下划线，测试文件按 CS-405。
- **理由**：文件与类型同名是 .NET 工具链（导航、`dotnet format`、源生成器）的默认假设；接口前缀让注入点一眼可辨。
- **检查**：类型清单与文件名对照；命名空间与目录对照；审查。
- **例外**：`AssemblyInfo`、`GlobalUsings` 等工具约定文件。
- **判例**：仓 `docs/cases/` 索引。

### CS-403 成员与字段

- **级别**：MUST
- **规则**：公共属性、方法、事件用 PascalCase 且以动词或名词短语表达职责；私有字段 `_camelCase`；常量与静态只读字段 PascalCase；参数与局部变量 camelCase；异步方法以 `Async` 结尾并返回 `Task` / `Task<T>` / `ValueTask`；返回布尔用 `Is` / `Has` / `Can` / `Should` 前缀；事件用现在分词表示将发生、过去分词表示已发生（`Closing` / `Closed`）。`Async` 后缀无法由 IDE1006 按 `async` 修饰符筛选，由分析器（KLSG159）或审查保证。
- **理由**：成员词形是调用点的主要信息；`Async` 后缀与返回类型共同构成异步契约。
- **检查**：IDE1006 命名样式；KLSG159（仓启用时）；审查。
- **例外**：实现外部接口或序列化契约时按对方成员名，映射处注释来源。
- **判例**：仓 `docs/cases/` 索引。

### CS-404 缩写与大小写

- **级别**：MUST
- **规则**：三个字母及以上的缩写只首字母大写（`Http`、`Url`、`Json`、`Html`），由 CA1709 强制；两个字母的缩写全大写（`IO`、`UI`）；`Id` 与 `ID` 二选一是仓级声明，本组织统一取 `Id`（`DataId`、`InstanceId`、`TraceId`），IDE1006 无法区分两种写法，由审查与 KLSG 规则保证；同一仓禁止 `ID` 与 `Id`、`URL` 与 `Url` 两种写法并存。
- **理由**：.NET 生态与 CA1709 的默认口径是三字母以上只首字母大写；`Id` 与 Go 的 `ID` 口径不同，跨语言仓必须在各自语言内保持一致。
- **检查**：CA1709；命名扫描；审查；KLSG 规则（仓启用时）。
- **例外**：品牌名与外部协议字段保留原写法并注释。
- **判例**：仓 `docs/cases/` 索引。

### CS-405 测试命名

- **级别**：MUST
- **规则**：测试方法 `Subject_Scenario_Expected`，多个词用下划线分段（`Dictionary_PublishWatchInvalidate_TranslateChain`）；测试类 `<Sut>Tests`，文件与类同名；测试辅助方法与构造器用 `Create<X>` / `Build<X>`；同一仓禁止在 `Subject_Scenario_Expected` 与 `Should` 句式之间混用。仓已整体采用 `Should` 句式时按仓登记并在 `docs/rules/testing.md` 写明，不得两种并存。
- **理由**：测试名是失败报告的第一行，被测对象、条件与期望必须可切分；混用两种句式会让检索与审查失去统一锚点。
- **检查**：测试名正则；审查。
- **例外**：理论数据用例的方法名可加 `Theory` 语义后缀。
- **判例**：仓 `docs/cases/` 索引。

### CS-406 契约面命名

- **级别**：MUST
- **规则**：配置键用 `Section:Key` 形态、每段 PascalCase；环境变量 UPPER_SNAKE 并带仓前缀；诊断 ID 按 `diagnostics-ids.md` 的段位分配，类型名、配置键与诊断 ID 三处必须一致；公开 API、配置键与诊断 ID 属跨仓静默契约，改名按 CS-114 成批同步；数据库列与 JSON 字段按外部契约，映射层显式声明；指标与日志事件命名按 `diagnostics.md` CS-301/CS-303，不在本册复述。
- **理由**：配置键与诊断 ID 改名不会编译失败，只会让消费方静默失效。
- **检查**：配置清单；`diagnostics-ids.md` 注册表；跨仓检索；审查。
- **例外**：与第三方配置节对齐时保留原名并注释。
- **判例**：仓 `docs/cases/` 索引。

## 4. 审查核对清单

- [ ] CS-401 `.editorconfig` 命名样式齐全、CA 命名规则启用、CI 验证？
- [ ] CS-402 类型/接口/枚举词形正确、文件名=类型名、无 `Impl`？
- [ ] CS-403 成员/字段/常量词形、`Async` 后缀、布尔前缀？
- [ ] CS-404 缩写按 CA1709、无 `ID`/`Id` 并存？
- [ ] CS-405 测试名下划线分段、同仓单一风格？
- [ ] CS-406 配置键/诊断 ID/公开 API 改名已按 CS-114 同步？

## 5. 关联与边界

分析器红线与装配形态见 `coding.md`，测试形态见 `testing.md`，日志/指标/追踪命名见 `diagnostics.md`；跨语言命名基线见 `../../core/coding.md` CODE-009。
