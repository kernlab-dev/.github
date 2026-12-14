# C# 诊断与观测规范

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：可观测 owner｜**适用**：.NET 库、服务与基础设施的观测面
> **关联**：`../../core/architecture.md`（ARCH-010）、`../../core/development.md`（DEV-008）、`coding.md`

## 1. 目的与范围

本册规定 .NET 组件与服务的观测落地：**日志、追踪、指标、导出与装配、健康检查**，以及零依赖仓的例外与桥接。
默认栈是 .NET 标准观测生态：`Microsoft.Extensions.Logging`、`System.Diagnostics.DiagnosticSource`（ActivitySource）、`System.Diagnostics.Metrics`（Meter）、OpenTelemetry .NET。
自有观测中枢只在仓域规则登记的零依赖/AOT 场景允许（例：Tier 的 ObservabilityHub），且必须能桥接回标准栈。
Tier 等仓的"五环"方法学与组件登记表属仓域规则，本册不强制。

## 2. 规则索引

| 编号 | 级别 | 规则摘要 | 检查位置 |
|---|---|---|---|
| CS-301 | MUST | 日志走 `ILogger<T>` + `[LoggerMessage]`；结构化、无秘密、热路径零拼接 | 代码扫描/审查 |
| CS-302 | MUST | 追踪走 `ActivitySource`/`Activity`；有边界语义才建 span；错误置状态 | 代码扫描/审查 |
| CS-303 | MUST | 指标走 `System.Diagnostics.Metrics`；命名/单位/基数受控 | 代码扫描/审查 |
| CS-304 | MUST | 库只发信号；应用用 OpenTelemetry 装配导出；配置走 Options | 装配审查 |
| CS-305 | MUST | 健康检查用 `HealthChecks`；liveness/readiness 分离；不泄敏 | 端点审查 |
| CS-306 | MUST | 零依赖自建中枢属仓域例外；必须登记并提供到标准栈的桥接 | 仓域登记/适配器测试 |

## 3. 规则

### CS-301 日志

- **级别**：MUST
- **规则**：日志统一使用 `Microsoft.Extensions.Logging`，类型通过 `ILogger<T>` 注入；高频日志使用 `[LoggerMessage]` 源生成委托；结构化参数用命名占位符，禁止字符串插值拼日志；级别语义固定（Trace 诊断细节 / Debug 开发 / Information 业务量级 / Warning 可恢复异常 / Error 需人处理 / Critical 服务不可用）；日志字段不得含密钥、令牌或个人敏感信息；库不自行配置 sink 与输出目标。
- **理由**：标准日志抽象是宿主接管、结构化检索与统一采样的前提；插值与敏感字段会造成分配与泄漏。
- **检查**：`ILogger<T>` 注入扫描；`[LoggerMessage]` 使用；日志脱敏扫描。
- **例外**：无。
- **判例**：仓 `docs/cases/` 索引。

### CS-302 追踪

- **级别**：MUST
- **规则**：跨组件或跨网络调用使用 `ActivitySource`/`Activity`；Source 名称 `<Org>.<Product>.<Component>`，版本随包版本；只在有边界语义处建 span（入站、出站、队列投递、存储批处理），禁止逐方法建 span；错误必须 `SetStatus(ActivityStatusCode.Error)` 并记录异常事件；采样与导出由宿主决定，库不得自带采样器；上下文传播使用标准 propagator，不手工拼 trace 头。
- **理由**：`Activity` 是 .NET 与 OpenTelemetry 的通用追踪原语；滥用 span 会放大开销并污染链路。
- **检查**：Source 命名；span 边界审查；错误状态与异常事件。
- **例外**：无。
- **判例**：仓 `docs/cases/` 索引。

### CS-303 指标

- **级别**：MUST
- **规则**：指标使用 `System.Diagnostics.Metrics`；`Meter` 名称同 Source 命名规则；按语义选 `Counter` / `Histogram` / `ObservableGauge`；指标名小写点分并带单位后缀（`_seconds` / `_bytes` / `_total`）；标签基数受控——禁止用户 ID、请求 ID、原始 URL 等高基数值；热路径使用预分配 `TagList`；库可静态持有 `ActivitySource`/`Meter`，应用侧优先经 `IMeterFactory` 获取。
- **理由**：标准指标 API 才能被 OpenTelemetry 统一采集；高基数标签会造成内存与后端成本爆炸。
- **检查**：Meter/Counter 用法；指标命名与单位；标签基数审查。
- **例外**：无。
- **判例**：仓 `docs/cases/` 索引。

### CS-304 导出与装配

- **级别**：MUST
- **规则**：库只发信号，不配置 exporter、sampler 或后台导出线程；应用在宿主装配 OpenTelemetry .NET（默认 OTLP exporter），日志、追踪、指标进入同一管线；采样率、批处理、资源属性由应用配置；观测配置走 `IConfiguration`/Options，禁止裸环境变量开关；导出失败不得影响业务路径。
- **理由**：导出策略属应用运行时职责；库自带导出会造成重复上报与配置分裂。
- **检查**：库依赖中无 exporter；宿主 `AddOpenTelemetry` 装配；配置键审查。
- **例外**：无。
- **判例**：仓 `docs/cases/` 索引。

### CS-305 健康检查

- **级别**：MUST
- **规则**：服务使用 `Microsoft.Extensions.Diagnostics.HealthChecks`；liveness 与 readiness 分离；每项检查有超时与降级语义；健康端点不得暴露内部拓扑、连接串、版本细节或其它敏感信息。
- **理由**：标准健康检查契约可被宿主、容器编排与探针统一消费。
- **检查**：健康检查注册；端点输出审查。
- **例外**：无。
- **判例**：仓 `docs/cases/` 索引。

### CS-306 零依赖例外与桥接

- **级别**：MUST
- **规则**：仅在仓域规则登记的零依赖/AOT 约束下允许自带观测中枢或诊断抽象（例：Tier 的 ObservabilityHub）。该实现必须同时满足：①在仓 `AGENTS.md`/规则册登记契约、owner 与适用范围；②提供到 `ILogger`、`ActivitySource`、`Meter`（或标准事件源）的适配，使信号可被标准管线采集；③不得形成无法导出的私有轨；④新增或变更诊断信号走登记与评审。默认仓仍必须使用 CS-301–305 的标准栈。
- **理由**：标准生态保证宿主可统一采集与关联；私有中枢只能是依赖约束下的实现细节，不能成为组织默认。
- **检查**：仓域登记；适配器测试；导出抽查（OTLP 侧可见）。
- **例外**：无——"登记"本身就是例外手续。
- **判例**：仓 `docs/cases/` 索引。

## 4. 审查核对清单

- [ ] CS-301 `ILogger<T>` + `[LoggerMessage]`、结构化、无秘密？
- [ ] CS-302 Source 命名合规、span 有边界语义、错误置状态？
- [ ] CS-303 指标 API、命名/单位、标签基数受控？
- [ ] CS-304 库无 exporter；应用 OTel 装配；配置走 Options？
- [ ] CS-305 健康检查分离 liveness/readiness、不泄敏？
- [ ] CS-306 自建中枢已登记且桥接标准栈？

## 5. 关联与边界

设计要求见 `../../core/architecture.md` ARCH-010；文档与观测同步见 `../../core/development.md` DEV-008；Tier 的"五环"与组件登记表、自建中枢契约属该仓域规则，由 `kernlab-tier` 的 `docs/rules/five-ring.md` 与 `AGENTS.md` 承载。