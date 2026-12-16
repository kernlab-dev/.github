# 模板

| 模板 | 用途 |
|---|---|
| [`AGENTS.md`](AGENTS.md) | 仓规则入口模板（门 + 地图）：执行铁律、规则源地图、目录契约、硬门槛表（含分支与规范自检）、成熟度、判例纪律 |
| [`ci/slots/`](ci/slots/) | v20-extension / v40-heavy 仓槽位模板：仅 workflow_call、命名/超时/secrets/收尾契约 |
| [`repo-scaffold/`](repo-scaffold/) | 新仓脚手架：`python/` / `go/` / `dotnet/` / `vue/`，每个目录自包含通用根文件 + 语言工程 + gate + AGENTS + 冒烟 |
| [`docs-site/dotnet-docfx/`](docs-site/dotnet-docfx/) | .NET/docfx 文档站模板：样式/导航/构建/发布 + 接入步骤与反模式（仅 .NET 产品仓） |

语言包与模板的对应关系：

| 语言 | 语言包 | 仓脚手架 |
|---|---|---|
| C# | [`../lang/csharp/`](../lang/csharp/) | [`repo-scaffold/dotnet/`](repo-scaffold/dotnet/) |
| Go | [`../lang/go/`](../lang/go/) | [`repo-scaffold/go/`](repo-scaffold/go/) |
| Python | [`../lang/python/`](../lang/python/) | [`repo-scaffold/python/`](repo-scaffold/python/) |
| TypeScript | [`../lang/typescript/`](../lang/typescript/) | [`repo-scaffold/vue/`](repo-scaffold/vue/) |

新建模板时必须同时给出门禁命令与 `AGENTS.md` 硬门槛表；模板不得引入组织标准之外的工具链。