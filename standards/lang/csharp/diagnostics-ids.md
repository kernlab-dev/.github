# C# 诊断注册表（KLSG / KTSG / COH）

> **文档类型**：注册表｜**状态**：生效｜**所有者**：编译期扩展 owner｜**适用**：.NET 源生成器与规则分析器
> **关联**：`README.md`、`coding.md`、`../../core/coding.md`

## 1. 用途

一页看全组织**编译器扩展产生的诊断**：谁产生、ID 段位、怎么配置、在哪登记。
本册是组织级单一事实源；每个包另有 `AnalyzerReleases.Shipped.md` / `AnalyzerReleases.Unshipped.md`（随包分发）。

| 面 | 看什么 | 面向 |
|---|---|---|
| 构建输出 | 编译期直接报 ID 与消息 | 开发者 |
| 包内登记 | 解包 nupkg → `AnalyzerReleases.*.md` | 包消费者 |
| 本册 | ID 段位与归属 | 所有人 |
| 消费方配置 | `.editorconfig` / `.globalconfig` 的 `dotnet_diagnostic.<ID>.severity` | 仓维护者 |

## 2. ID 命名与段位

格式：`K<层或产品码>SG` + 三位数字（SG = 编译期扩展诊断，生成器与分析器共用）。

| 前缀 | 产生方 | 段位 | 备注 |
|---|---|---|---|
| `KLSG` | `KernLab.Loom.*` | 001-099 生成器 / 100-157 各面增量 / 158-165 纪律族 / 200-249 Ef / 250-259 Http | 通用面，全组织复用 |
| `KTSG` | `KernLab.Tier.CodeGen(.Analyzers)` | 010-014、020-023 生成器 / 031-039 分析器 / 040-044 生成器 | Tier 域专属，不跨仓 |
| `COH` | `KernLab.Cohort.CodeGen` | 001-005 | Cohort 自有 |

**段位分配纪律**：

1. 同一包内生成器段与分析器段分离，避免撞号。
2. 新增规则先在本册查空段，再在包内 `AnalyzerReleases` 登记。
3. 退役段保留并标注 `RETIRED`，不得复用编号。

## 3. KernLab.Loom（KLSG）

### 3.1 Layout（`KernLab.Loom.Layout`）

| ID 段 | 规则 |
|---|---|
| KLSG001-006 | `[BinaryLayout]` 标注用法、字段形态、布局、校验声明、嵌套、生成失败 |
| KLSG007-013 | 位域族 |

### 3.2 Wire（`KernLab.Loom.Wire`）

| ID 段 | 规则 |
|---|---|
| KLSG045-048 | `[WireArray]` 标注用法、元素类型、声明形态、生成失败 |
| KLSG049 | `[WireField]`/`[WireMember]` 宿主非法或死旋钮（非消息族、非 Evolvable 上的 Id） |
| KLSG050-053 | `[WireMessage]` 标注用法、成员形态、tag 冲突、生成失败 |

### 3.3 Cli（`KernLab.Loom.Cli`）

KLSG054-067：命令路径冲突、非法命令名、参数未标注、不可绑定形态、GET 带体、标注宿主非法、保留前缀、嵌套组未接线、参数类型不在绑定支持集、`loom_cli.*` 配置键非法（fail-fast 回退缺省）、描述资源形态不完整、ResourceType 缺可访问 ResourceManager、Confirm 自动 `--yes` 与用户选项冲突、`[CommandGroup(Options)]` 声明非法。

### 3.4 Analyzers（`KernLab.Loom.Analyzers`）

| ID 段 | 族 | 规则 |
|---|---|---|
| KLSG130-133 | 分层引用 | 禁止引用方向与内部类型外泄 |
| KLSG134-138、152 | 禁用模式 | 反射、sync-over-async、fire-and-forget、裸线程、热路径纪律、零拷贝丢失 |
| KLSG139 | 配置合法性 | fail-fast |
| KLSG147-151 | 契约真值表 | `[StringContract]` 常量串 DSL 五级诊断 |
| KLSG153-154 | 迁移指引 | Obsolete 过时面定向提示 |
| KLSG158 | 端序纪律 | `BinaryPrimitives` 面 `[ManualEndian]` 豁免 |
| KLSG159-162 | 异步纪律 | `Async` 后缀、反向命名、`async void`、末位取消令牌 |
| KLSG163-164 | logger 尾随 | 可空可选 logger 参数尾随、带参构造缺 logger |
| KLSG165 | 吞没纪律 | 空 catch 缺说明注释 |

**配置键**（必须落在 `.globalconfig` 或 `.editorconfig` 节内，无节键会被静默忽略）：
`loom_layer.forbidden_reference`、`loom_layer.zero_internal_refs`、`loom_layer.internal_assembly_prefix`、`loom_layer.allowed_reference`、`loom_layer.namespace_prefix`、`loom_layer.allowed_framework_prefix`、`loom_forbidden.pack`（`reflection` / `sync_over_async` / `fire_and_forget` / `bare_threads` / `hotpath_discipline` / `zero_copy_loss`）、`loom_forbidden.exempt.bare_threads` / `loom_forbidden.exempt.sync_over_async` / `loom_forbidden.exempt.fire_and_forget`、`loom_forbidden.scope.hotpath_discipline`、`loom_forbidden.bare_threads.additional`、`loom_async.pack`（`naming_suffix` / `naming_reverse` / `async_void` / `ct_last_param`）、`loom_async.scope.namespace`、`loom_async.ct.parameterless`、`loom_async.exempt.<令牌>`、`loom_logger.types`、`loom_logger.factory_types`、`loom_logger.scope.namespace`。
端序纪律族（158）与吞没纪律族（165）常开、零配置；契约真值表族由 `[StringContract]` 标注驱动，无配置键。

### 3.5 Display / Query / Validation

| ID 段 | 包 | 规则 |
|---|---|---|
| KLSG100-101 | `KernLab.Loom.Display` | `[EnumDisplay]` 标注用法、生成失败 |
| KLSG110-112 | `KernLab.Loom.Query` | `[Filterable]` 字段目录、形态、生成失败 |
| KLSG140-146 | `KernLab.Loom.Validation` | 校验标注用法、形态族、生成失败、增量 |
| KLSG155-157 | 同上 | 交叉字段与条件必填：比较目标无效、两侧类型不可比较、标志无效 |

### 3.6 Ef（`KernLab.Loom.Ef`）

KLSG200-249（预留 50 位）：已用 200-243——实体声明族（200-208、210）、逃逸舱双闸（211、214）、投影族（216-219）、表名（220）、监听（221）、动态视图（222-223）、壳声明（224）、冻结模型与优化（225-242）、嵌套 DbContext 防呆（243）。

### 3.7 Http（`KernLab.Loom.Http`）

KLSG250-259：空客户端契约、路由模板与参数不匹配、契约类型不在支持集、请求头声明非法、请求体绑定非法、参数形态不支持、表单绑定非法、接口方法形态非法、未提供 Service/BaseAddress、`[HttpApi]` 记录形态非法。

### 3.8 Endpoints（`KernLab.Loom.Endpoints`）

| ID 段 | 规则 |
|---|---|
| KLSG070-079 | 契约缺标记接口、路由重复、契约无端点配对、切面未实现 IAspect、结果类型与返回类型不一致、端点方法形态非法、route 参数与契约成员不匹配、`[FromLastEventId]` 用于非 SSE 或类型非 string、`LoomEndpoints*` MSBuild 配置键非法、切面声明不可解析 |
| KLSG240-241 | 序列化底座不支持类型、端点参数无法绑定（实配于 Ef 预留段内，双方按段位对齐） |

MSBuild 属性：`LoomEndpointsNamespace`、`LoomEndpointsClassName`、`LoomEndpointsConsumerOnly`、`LoomEndpointsServiceLifetime`。

### 3.9 Di（`KernLab.Loom.Di`）

| ID 段 | 规则 |
|---|---|
| KLSG080-091 | captive dependency、依赖未登记、多实现无 Default / 多 Default、`[SingleImplementation]` 被违反、标注误用、严格档注册面越界、登记未消费（W）、依赖环、Transient 实现 IDisposable（W）、Singleton 注入 IServiceProvider（W）、约定表违规（W） |
| KLSG092-099 | `loom_di.*` 配置键非法、装饰器构造形态非法、装饰目标生命周期不确定（W）、其余预留 |

配置键（analyzer config，必须落在节内）：`loom_di.registration_face`（`interop` / `declarative`）、`loom_di.unused_registration`（`off` / `warn`）、`loom_di.lifetime_conventions`（箭头规则表，语法同 `loom_layer.*`）。
MSBuild 属性：`LoomDiProfile`（编译期档位，分号分隔；经 `build/KernLab.Loom.Di.props` 暴露）。

## 4. 产品域诊断

| 前缀 | 归属 | 登记位置 |
|---|---|---|
| `KTSG` | KernLab.Tier（域专属，不跨仓） | 仓内 `docs/rules/` 与各分析器 `AnalyzerReleases` |
| `COH` | KernLab.Cohort（品牌中性；如需统一可改 `KCSG`） | 仓内 `AnalyzerReleases` |

## 5. 登记手续

1. 新增：先在本册查空段并登记段位 → 包内 `AnalyzerReleases.Unshipped.md` 写规则 → 发布后转 `Shipped`。
2. 改名：同步 pragma、`.editorconfig` / `.globalconfig` 严重度键与消费仓豁免清单（跨仓静默契约，见 `coding.md` CS-114）。
3. 退役：保留编号并标 `RETIRED`，不得复用；包内 `AnalyzerReleases` 记录退役版本。