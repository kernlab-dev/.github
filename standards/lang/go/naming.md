# Go 命名规范

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：Go 工程 owner｜**适用**：Go 包、文件、标识符与契约面
> **关联**：`../../core/coding.md`（CODE-004/009）、`coding.md`、`testing.md`、`README.md`

## 1. 目的与范围

本册定 Go 的大小写、词形与切分口径：包名、文件名、类型、函数、变量、常量、测试与对外契约面。
语言机制与分层见 `coding.md`，跨语言意图命名与词汇基线见 `core/coding.md` CODE-004/009。

Go 的生态硬约束是**包名与导入路径不接受下划线与大写**，因此"多词可切分"在包名上不能靠分隔符实现，只能靠**词数上限 + 拆子包**；文件名与测试名用 snake_case 补回可读性。机器强制能力有限：`gofmt` 与 `go vet` 不检查命名，仓启用 `golangci-lint` 时才纳入 `revive` 命名规则，未启用的仓按审查强制。

## 2. 规则索引

| 编号 | 级别 | 规则摘要 | 检查位置 |
|---|---|---|---|
| GO-401 | MUST | 包名单个小写单词、无下划线；多词拆子包；禁 `utils/common` | 目录/import 对照 |
| GO-402 | MUST | 文件名 snake_case；测试 `_test.go`；禁挤连小写 | 文件清单扫描 |
| GO-403 | MUST | 导出 Pascal / 未导出 camel；接口按行为命名，禁 `I` 前缀 | 类型清单/审查 |
| GO-404 | MUST | 函数动词开头；构造函数 `New`；getter 不带 `Get`；布尔 `Is/Has` | 签名审查 |
| GO-405 | MUST | 变量 camel；`ctx`/`err` 固定名；接收者短名全包一致 | 参数扫描 |
| GO-406 | MUST | 常量领域前缀；错误 `ErrXxx`/`XxxError`；禁 SCREAMING_SNAKE | 常量清单/审查 |
| GO-407 | MUST | 缩写全大写（`ID`/`URL`），首词小写时整体小写 | 命名扫描/审查 |
| GO-408 | MUST | 测试 `Test<Subject>_<Scenario>` 下划线分段；子测试短语 | 测试名扫描 |
| GO-409 | MUST | proto/JSON/DB/配置/指标/日志事件的契约面命名 | 契约清单/审查 |
| GO-410 | MUST | 裸数值单位入名；金额带币种；时间点 `At`；布尔语义 | 字段审查 |

## 3. 规则

### GO-401 包名

- **级别**：MUST
- **规则**：包名为单个小写单词，无下划线、无 mixedCaps，并与目录名一致；集合语义可用复数（`rules`），其余用单数。两个词以上优先拆子包（`internal/app/ask`），不得挤成 `askquota` 这类无分隔名；包名必须是领域名词，禁止 `utils` / `common` / `helpers` / `shared` / `base`；禁止与标准库包同名（`http`、`json`、`url`）造成调用点歧义。
- **理由**：包名是 import 后的调用前缀，短名保证调用点可读；Go 生态不接受下划线与大写包名，可读性只能由词数与分层控制。
- **检查**：`package` 声明与目录名对照；import 图；审查；启用 `golangci-lint` 的仓纳入 `revive` 的 `var-naming` 与 `package-comments`。
- **例外**：`main` 与外部测试包 `<pkg>_test` 按工具约定。
- **判例**：仓 `docs/cases/` 索引。

### GO-402 文件名

- **级别**：MUST
- **规则**：源文件名 snake_case，多个词必须用下划线分隔（`ask_quota.go`），禁止 camelCase 与无分隔多词（`askquota.go`）；测试文件 `<subject>_test.go`；构建约束后缀按工具约定（`_linux.go`、`_amd64.go`）；包文档放 `doc.go` 或包内主文件的包注释；文件名表达主职责，禁止 `helpers.go` / `common.go`。
- **理由**：文件名是导航的第一层，也是 Go 包名无法使用分隔符时唯一能补回可读性的位置。
- **检查**：文件清单与命名正则；审查。
- **例外**：`main.go` 固定；存量文件按新代码生效策略，触碰时再改。
- **判例**：仓 `docs/cases/` 索引。

### GO-403 类型与接口

- **级别**：MUST
- **规则**：导出类型 PascalCase，未导出 camelCase；接口按行为命名，单方法接口用 `-er`（`Reader`、`Store`），多方法接口用领域名词，组合接口并列命名（`ReadWriter`）；禁止 `I` 前缀与 `Interface` / `Impl` / `Type` / `Class` 后缀；类型参数用 `T`，多参数用 `K`/`V` 或带约束语义的名（`T any`）；具体实现不得叫 `XxxImpl`。
- **理由**：Go 的接口是消费方契约，行为名让实现方与调用方都按能力理解；`I` 前缀与 `Impl` 是其他语言的迁移残留。
- **检查**：类型清单；接口方法数；审查。
- **例外**：与外部协议类型对齐时保留原名，需注释来源（CODE-009 例外）。
- **判例**：仓 `docs/cases/` 索引。

### GO-404 函数与方法

- **级别**：MUST
- **规则**：导出函数 PascalCase，未导出 camelCase；名字以动词或动词短语开头；构造函数 `New<Type>`，返回接口时用 `New<Interface>` 并在注释写明返回的契约；getter 用名词本身（`Quota()`），不加 `Get` 前缀，setter 用 `Set<Field>`；返回布尔用 `Is` / `Has` / `Can` / `Should` 前缀；选项函数 `With<Option>`；禁止 `Async` 后缀（Go 没有 async 修饰符）。
- **理由**：调用点读起来是"动词 + 宾语"；`Get` 前缀在 Go 是噪声，与字段访问无法区分。
- **检查**：函数签名；布尔返回命名；审查。
- **例外**：实现标准库或第三方接口时按接口方法名。
- **判例**：仓 `docs/cases/` 索引。

### GO-405 变量与接收者

- **级别**：MUST
- **规则**：变量与参数 camelCase；短作用域用短名（`i`、`n`、`ok`），长作用域用完整词；`context.Context` 参数固定命名 `ctx`，错误固定命名 `err`；方法接收者 1–2 字母，且同一类型在全包一致（`s *Server`、`r *Repo`）；禁止 `data` / `info` / `temp` / `result` / `value` 单独作名；包级变量集中在 `var` 块并注明用途。
- **理由**：`ctx` 与 `err` 是 Go 的公共词汇，改名只增加阅读成本；短名只在短作用域安全。
- **检查**：参数名扫描；接收者一致性；审查。
- **例外**：生成代码的接口实现参数名按生成器。
- **判例**：仓 `docs/cases/` 索引。

### GO-406 常量与错误

- **级别**：MUST
- **规则**：常量 PascalCase 并以领域前缀分组（`StatusOpen`、`LimitMax`），禁止 SCREAMING_SNAKE；`iota` 组注明语义与起止；哨兵错误命名 `Err<Condition>`，错误类型命名 `<Condition>Error`；错误字符串小写且不以标点结尾；导出的常量与错误必须有注释。
- **理由**：Go 常量没有命名空间，前缀是唯一的分组手段；哨兵错误的固定词形让 `errors.Is` 调用点可 grep。
- **检查**：常量清单；`errors.New` 调用点；审查。
- **例外**：与外部协议常量对齐时保留原名并注释。
- **判例**：仓 `docs/cases/` 索引。

### GO-407 缩写与大小写

- **级别**：MUST
- **规则**：缩写全大写（`ID`、`URL`、`HTTP`、`API`、`SQL`、`RPC`）：导出名写 `UserID`，未导出写 `userID`；缩写位于首词且标识符未导出时整体小写（`url`、`id`）；包名中的缩写整体小写（`httputil`）；同一仓禁止 `Id`/`ID`、`Url`/`URL` 两种写法并存。
- **理由**：缩写大小写混写会让检索与重命名漏改，`userID` 与 `userId` 在 grep 下是两个符号。
- **检查**：命名扫描；审查。
- **例外**：外部 JSON 或数据库字段按对方契约，在结构体 tag 中显式声明。
- **判例**：仓 `docs/cases/` 索引。

### GO-408 测试命名

- **级别**：MUST
- **规则**：测试函数 `Test<Subject>_<Scenario>`，多词场景用下划线分段（`TestAskQuota_RateBucket`），禁止紧连 Pascal；子测试用 `t.Run("<场景>", ...)` 短语；表驱动用例字段名固定 `name`；基准 `Benchmark<Subject>_<Case>`；示例 `Example<Subject>`；测试辅助函数 `newTest<X>` 或 `must<X>`；测试文件与被测文件同包同目录。
- **理由**：下划线把被测对象与场景切开，失败输出可直接定位；Go 测试运行器允许下划线，没有兼容代价。
- **检查**：测试名正则；审查。
- **例外**：外部测试包 `<pkg>_test` 只测公共面，命名同规。
- **判例**：仓 `docs/cases/` 索引。

### GO-409 契约面命名

- **级别**：MUST
- **规则**：proto 字段 snake_case，Go 结构体的 JSON tag 显式声明 camelCase；数据库表与列 snake_case；迁移文件名 `<version>_<verb>_<object>.sql`；配置键仓内统一 kebab-case；环境变量 UPPER_SNAKE 并带仓前缀；指标名 `<domain>_<noun>_total` / `_seconds` / `_bytes`；日志事件 snake_case；同一名称在不同契约面不得表示不同语义。
- **理由**：契约面是跨进程、跨仓的公共面，改名成本远高于内部标识符；统一词形让生成器与检索可预测。
- **检查**：proto、tag、迁移、配置清单；审查。
- **例外**：外部系统字段原样保留并注释来源。
- **判例**：仓 `docs/cases/` 索引。

### GO-410 单位、时间与布尔

- **级别**：MUST
- **规则**：`time.Duration` 类型自带单位，字段名不加 `MS` / `Seconds` 后缀（`Timeout time.Duration`）；`time.Time` 字段以 `At` 结尾（`CreatedAt`）；裸数值必须单位入名（`TimeoutMS`、`SizeBytes`）；浮点金额禁止，金额用整数最小单位并带币种（`AmountCentsUSD`）；周期用 `Interval`；布尔用 `Is` / `Has` / `Can` / `Should` 前缀，禁止 `Flag` / `Status` 作布尔名，多状态用枚举而不是布尔堆。
- **理由**：单位在类型里还是名字里必须二选一，混用会产生 1000 倍错误；浮点金额会累积舍入误差。
- **检查**：字段类型与名称对照；审查。
- **例外**：与外部 schema 对齐时按对方字段，注释换算关系。
- **判例**：仓 `docs/cases/` 索引。

## 4. 审查核对清单

- [ ] GO-401 包名小写单词、无下划线、无 `utils/common`、与目录一致？
- [ ] GO-402 文件名 snake_case、测试后缀正确、无挤连多词？
- [ ] GO-403 导出/未导出大小写正确、接口按行为命名、无 `I` 前缀？
- [ ] GO-404 动词开头、`New` 构造、getter 无 `Get`、布尔前缀？
- [ ] GO-405 `ctx`/`err` 固定名、接收者一致、无泛名？
- [ ] GO-406 常量前缀、哨兵错误词形、无 SCREAMING_SNAKE？
- [ ] GO-407 缩写全大写、首词小写时整体小写、无两种写法并存？
- [ ] GO-408 测试名下划线分段、子测试短语、辅助函数词形？
- [ ] GO-409 proto/JSON/DB/配置/指标/日志事件命名一致？
- [ ] GO-410 单位入名、金额带币种、时间 `At`、布尔语义？

## 5. 关联与边界

语言机制见 `coding.md`，测试形态见 `testing.md`，服务运行时见 `service.md`；跨语言命名基线见 `../../core/coding.md` CODE-009。
