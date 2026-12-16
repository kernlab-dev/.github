# 仓脚手架（repo-scaffold）

新建仓的标准骨架，按语言自包含：`python/`、`go/`、`dotnet/`、`vue/`。复制目标语言目录到新仓根即可，不是运行时代码，也不参与本仓 CI。

## 通用根文件（四种语言都有）

| 文件 | 作用 |
|---|---|
| `.gitattributes` | 全部文本 LF；脚本/源码强制 LF |
| `.editorconfig` | UTF-8、LF、缩进、行尾空白；C# 命名样式仅 `dotnet/` 启用 |
| `.gitignore` | OS/IDE/构建/环境变量 + 语言产物 |
| `AGENTS.md` | 仓规则入口（门 + 地图），语言包已固定 |
| `README.md` | 仓说明模板（定位、开发命令、规范入口） |
| `CHANGELOG.md` | 版本段模板（e10 tag policy 读取） |
| `LICENSE` | MIT（Copyright (c) 2026 kernlab.dev） |
| `docs/rules/`、`docs/cases/` | 仓域规则与判例索引占位（e30 refs 模式入口） |
| `.github/workflows/gate.yml` | 组织单入口；只改 v10 的 `stacks` |

## 复制

```bash
cp -r standards/templates/repo-scaffold/python/* <新仓>/
cp -r standards/templates/repo-scaffold/go/*     <新仓>/
cp -r standards/templates/repo-scaffold/dotnet/* <新仓>/
cp -r standards/templates/repo-scaffold/vue/*    <新仓>/
```

## 语言差异

| 目录 | 工具链 | 入口 | v10 stacks |
|---|---|---|---|
| `python/` | uv + CPython 3.13 + ruff + mypy + pytest | `python -m kernlab_app` | `python` |
| `go/` | Go 1.27 + gofmt + vet + race + golangci-lint | `go run ./cmd/app` | `go` |
| `dotnet/` | .NET 8 SDK + Roslyn 分析器 + xUnit | `dotnet test KernLab.App.sln` | `dotnet` |
| `vue/` | Node 24 + pnpm 12 + Vue 3 + Vite + TypeScript strict + Vitest | `pnpm dev` | `node` |

`dotnet/` 额外含 `NuGet.config`：`<clear />` 后只保留 `nuget.org`，并用 `packageSourceMapping` 把全部包固定到该源；需要镜像/私有源时在该文件显式追加，禁止依赖用户级 NuGet 配置。

`vue/` 额外含 `pnpm-workspace.yaml`（`allowBuilds.esbuild: true`）：pnpm 12 不再读取 `package.json` 的 `pnpm` 字段，构建脚本白名单必须写在这里；锁文件 `pnpm-lock.yaml` 入库，CI 用 `--frozen-lockfile`。

## 规则

- 通用根文件保持同源；`gate.yml` 的公共节点（e10/e20/e30/v10/v30/m10）必须与 `workflow-templates/gate.yml` 的节点、`needs`、显示名一致，仅 v10 `stacks`/路径可按栈不同；r10/w10 按仓按需启用，启用时同步模板。
- 新语言脚手架必须同时给出门禁命令、`AGENTS.md` 硬门槛表与可运行冒烟。
- 模板不得引入组织标准之外的工具链；版本钉定，禁止 `latest`。
