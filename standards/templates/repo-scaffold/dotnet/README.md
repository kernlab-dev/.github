# <仓库名>

<一句话定位>

## 开发

- .NET 8 SDK（`global.json` 钉 8.0.426，rollForward latestFeature）
- 包版本集中在 `Directory.Packages.props`；禁止 csproj 私定版本
- 项目：`src/KernLab.App` + `tests/KernLab.App.Tests`

```bash
dotnet build KernLab.App.sln -c Release
dotnet test KernLab.App.sln -c Release
```

## 规范

- 仓规则入口：[`AGENTS.md`](AGENTS.md)
- 组织标准：[`standards/lang/csharp/`](https://github.com/kernlab-dev/.github/tree/main/standards/lang/csharp)
- 门禁：[`gate.yml`](.github/workflows/gate.yml)（组织单入口，`stacks: dotnet`）

## License

MIT © 2026 kernlab.dev
