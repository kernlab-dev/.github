# C# 语言包

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：C# 工程 owner｜**适用**：.NET / C# 仓库
> **关联**：`../../core/`（语言无关条款）、`coding.md`、`naming.md`、`testing.md`、`diagnostics.md`

## 1. 范围

本包只写 **C#/.NET 的落地差异**：工具链、工程布局、命名工具链与盲区、分析器与编译红线、装配形态、结构切分、测试框架与取证工具。
语言无关条款一律引用 `core/`，本包不复述。

## 2. 工具链基线

| 组件 | 版本 | 说明 |
|---|---|---|
| .NET SDK | 8.0.426 / 10.0.400 | 组织自建机双 SDK 预装；仓内用 `global.json` 精确钉版 |
| 目标框架 | 按仓登记 | 新项目默认 LTS；升级属环境变更 |
| 分析器 | 内置 Roslyn 分析器 + 组织 Loom 组件（按需）+ 仓内 `.globalconfig` | 具体 ID 由仓登记，不在本包内联 |
| 格式化 | `dotnet format` | CI 用 `--verify-no-changes` |
| 依赖管理 | `Directory.Packages.props` 集中版本 + 锁文件 | 禁各 csproj 私定版本 |
| 测试框架 | xUnit | 版本由仓登记 |
| 基准 | BenchmarkDotNet | 独立项目，显式运行 |

## 3. 工程布局

```
src/            产品与库（一个组件一个项目，依赖单向）
tests/          功能测试（单元 / 场景 / 契约 / 对抗）
benchmarks/     基准（BDN，不进单元 CI）
probes/         一次性验证（入解决方案，验证完保留或删除）
docs/           内部：rules/ · cases/ · design/ · benchmarks/
docs-site/      公开文档站源（构建产物不提交）
scripts/        运维与跑批脚本
```

**布局铁律**：

1. 新建项目必须加入解决方案，禁止游离 csproj；归属判别：验证正确性 → `tests/`，压测性能 → `benchmarks/`，临时实验 → `probes/`。
2. 修改解决方案只用 `dotnet sln` 工具，禁止手改文件。
3. 改动后必须整解决方案编译：`dotnet build <sln> -c Release`。
4. 新增构建输出目录必须同步忽略规则（改名是忽略盲区）。

## 4. 配置清单

仓模板应包含并可复制（新仓直接复制 [`../../templates/repo-scaffold/dotnet/`](../../templates/repo-scaffold/dotnet/)）：

| 文件 | 作用 |
|---|---|
| `global.json` | 精确 SDK 版本与 rollForward 策略 |
| `Directory.Build.props` | `Nullable=enable`、`TreatWarningsAsErrors`、`LangVersion`、确定性构建、分析器引用 |
| `Directory.Packages.props` | 集中包版本 |
| `.editorconfig` | 命名/格式/分析器严重度（含测试路径豁免） |
| `.globalconfig` | 分析器规则开关与点名排除（需 owner） |
| `NuGet.config` | 源与镜像；凭据走环境变量 |

## 5. 命令矩阵

| 阶段 | 命令 |
|---|---|
| restore | `dotnet restore` |
| format | `dotnet format --verify-no-changes` |
| build | `dotnet build <sln> -c Release --nologo` |
| test | `dotnet test <sln or project> -c Release --no-build` |
| pack | `dotnet pack -c Release` |
| 基准 | `dotnet run -c Release -project benchmarks/<项目> -- --filter '*'` |

CI 走组织 `reusable-v10-ci.yml` 的 `stacks: dotnet`；自建机使用 `toolchain_mode: preinstalled`。

## 6. 册索引

| 册 | 内容 | 编号段 |
|---|---|---|
| `coding.md` | 注释/空吞、后台任务、编译红线、常量与布局、IVT、装配（DI/Options）、结构切分、参数预算、跨仓契约、体量与复杂度 | `CS-101`–`CS-115` |
| `naming.md` | `.editorconfig` 命名样式、CA 命名规则、类型/文件、成员/字段、缩写、测试、契约面 | `CS-401`–`CS-406` |
| `testing.md` | xUnit 形态、超时与取证、套件分层、介质切换、基准、测试特权 | `CS-201`–`CS-206` |
| `diagnostics.md` | .NET 标准观测栈：`ILogger` / `ActivitySource` / `Meter` / OpenTelemetry、健康检查、零依赖桥接 | `CS-301`–`CS-306` |
| `diagnostics-ids.md` | 诊断 ID 段位注册表（KLSG / KTSG / COH）与配置键 | 注册表 |

## 7. 文档站

公开文档站（.NET/docfx）模板在 [`templates/docs-site/dotnet-docfx/`](../../templates/docs-site/dotnet-docfx/)：

- **适用**：.NET 产品仓 `docs-site/`——docfx metadata 依赖 csproj 与 dll 旁的 XML 注释。
- **内容**：`docfx.json` / `main.css` / `toc.yml` / `index.md`，附接入步骤与反模式表。
- **发布**：gate 的 `w10-docs-deploy` 节点构建并触发文档站聚合。
- 非 .NET 栈的文档站生成器在各自语言包登记，不使用本模板。

## 8. 与核心册的映射

| 核心条款 | C# 落地 |
|---|---|
| ARCH-002/003 模块边界与依赖 | 项目/命名空间边界、可见性、`InternalsVisibleTo` 禁令（CS-105） |
| ARCH-009 线格式 | 二进制布局与线消息生成器（CS-104） |
| DEV-001 失败模型 | `BackgroundService` / 仓域受管任务原语、空吞分析器（CS-101/102） |
| DEV-003 并发 | `async void` 限制、结构切分（CS-107） |
| DEV-004 资源与池 | 释放幂等、私有实现收尾（CS-109） |
| CODE-007 静态门禁 | 0 警告与 `dotnet format`（CS-103/111） |
| CODE-004/009 命名 | `.editorconfig` 命名样式与分析器强制、测试与契约面口径（CS-401–406） |
| CMP-002/003 体量与职责 | 文件/方法/类型阈值与分析器映射（CS-115） |
| TEST-002 超时与取证 | 300 秒硬超时 + dump/栈工具（CS-202） |
| DIAG 观测 | .NET 标准观测栈（CS-301–306）；零依赖仓按 CS-306 登记桥接 |

## 9. 成熟度目标

| 级别 | C# 仓判据 |
|---|---|
| C0 | `AGENTS.md` 门表 + 规则源指针 |
| C1 | 引用的 `CS-*` 编号全部登记 |
| C2 | `global.json` + `Directory.Build.props` + `.editorconfig` 在位 |
| C3 | CI 执行 format/build/test 且 0 警告 |
| C4 | 告警/覆盖率/复杂度/依赖棘轮在位 |