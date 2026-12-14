# Go 语言包

> **文档类型**：规范（语言包）｜**状态**：规划（规则编号未分配）｜**所有者**：Go 工程 owner｜**适用**：Go 服务与 CLI
> **关联**：`../../core/`、`../../README.md`

## 1. 范围

本包覆盖 Go 服务、CLI 与库：工具链、目录布局、格式化与静态检查、测试与并发纪律、错误处理。
通用条款引用 `core/`，本包不复述。

## 2. 工具链目标

| 组件 | 版本 | 说明 |
|---|---|---|
| Go | 1.27.x | 组织自建机预装 1.27.5；`go.mod` 钉定 |
| 格式化 | `gofmt` | CI 用 `gofmt -l` 判定 |
| Vet | `go vet ./...` | 必须零输出 |
| Lint | golangci-lint | 规则集随仓钉定版本 |
| 测试 | `go test` | 并发代码必须 `-race` |
| 依赖 | Go modules | `go.sum` 入库；禁 vendor 与模块混用 |

## 3. 工程布局（目标）

```
cmd/<app>/        可执行入口（main 只做装配与启动）
internal/         私有实现（按域分包）
pkg/              需要对外暴露的库（谨慎使用）
api/              契约（proto/openapi 生成物）
tests/            集成测试
docs/             内部文档
```

## 4. 配置清单（目标）

| 文件 | 作用 |
|---|---|
| `go.mod` / `go.sum` | 模块与依赖钉版 |
| `.golangci.yml` | lint 规则集与超时 |
| `Makefile` | build/test/lint/format 统一入口 |

## 5. 命令矩阵（目标）

| 阶段 | 命令 |
|---|---|
| format | `gofmt -l .`（有输出即失败） |
| vet | `go vet ./...` |
| lint | `golangci-lint run` |
| build | `go build ./...` |
| test | `go test -race ./...` |

CI 走组织 `reusable-v10-ci.yml` 的 `stacks: go`；自建机使用 `toolchain_mode: preinstalled`。

## 6. 待落地

规则编号段 `GO-1xx`（编码）、`GO-2xx`（测试）、`GO-3xx`（服务与并发）在 `registry.json` 注册后生效。
抽取来源：首个 Go 仓落地时按其真实结构补条款，禁止先写空话规则。

## 7. 与核心册的映射（草案）

| 核心条款 | Go 落地 |
|---|---|
| ARCH-002/003 模块边界 | `internal/` 边界与包依赖方向 |
| DEV-001 失败模型 | 错误必须包装与判定（`errors.Is/As`）；禁忽略返回值 |
| DEV-002 取消与超时 | `context.Context` 首参 + 超时 |
| DEV-003 并发 | goroutine 必须有生命周期与退出路径；共享状态单一写者 |
| CODE-007 静态门禁 | gofmt / go vet / golangci-lint |
| TEST-001 分层 | 单测与集成（`//go:build integration`）分离 |