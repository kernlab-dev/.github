# Go 语言包

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：Go 工程 owner｜**适用**：Go 服务、CLI 与库
> **关联**：`../../core/`（语言无关条款）、`coding.md`、`naming.md`、`testing.md`、`service.md`

## 1. 范围

本包只写 **Go 落地差异**：工具链、目录布局、命名、错误与并发、装配、日志、测试与运行时服务。
语言无关条款引用 `core/`，本包不复述。

## 2. 工具链基线

| 组件 | 版本 | 说明 |
|---|---|---|
| Go | 1.27.x | 组织自建机预装 1.27.5；仓内 `go.mod` 的 `go` 指令钉定 |
| 格式化 | `gofmt` | CI 用 `gofmt -l` 判定（有输出即失败） |
| Vet | `go vet ./...` | 必须零输出 |
| 测试 | `go test -race ./... -count=1` | 并发/时序回归必须有 CI 拦截面 |
| Lint（可选） | golangci-lint | 仓内有 `.golangci.yml` 时启用，版本随仓钉定 |
| 依赖 | Go modules | `go.mod` / `go.sum` 入库；禁本地 `replace` 指向仓外路径 |

## 3. 工程布局

```
cmd/<app>/        可执行入口：只做装配、启动与信号处理
internal/         私有实现（按层分包）
  domain/         模型与端口（接口由消费方定义）
  app/            用例编排
  infra/          适配器（DB、对象存储、外部 API）
  delivery/       协议入口（HTTP、MCP、CLI）
pkg/              需要对外暴露的库（谨慎使用）
docs/             内部文档（design / reviews / eval）
deploy/           部署与运维资产
```

**布局铁律**：

1. `cmd/` 不写业务逻辑；只调用装配根并启动服务。
2. `internal/` 分层依赖单向：`delivery → app → domain`；`infra` 实现 `domain` 端口，由装配根注入。
3. 跨层不得直接引用具体适配器；端口定义在消费方。
4. 新增包先答"属于哪一层"，不属于任何层的工具代码放 `internal/<域>/` 下的子包，不建 `utils`/`common` 大杂烩。

## 4. 命令矩阵

| 阶段 | 命令 |
|---|---|
| format | `gofmt -l .`（有输出即失败） |
| build | `go build ./...` |
| vet | `go vet ./...` |
| test | `go test -race ./... -count=1` |
| bench | `go test -bench . -benchmem ./<pkg>`（显式运行） |

CI 走组织 `reusable-v10-ci.yml` 的 `stacks: go`。
需要外部服务（PostgreSQL、搜索引擎等）的仓用 `v20-extension` 槽位自行编排服务容器与前置步骤；门禁时长仍受 30 分钟上限约束。

## 5. 册索引

| 册 | 内容 | 编号段 |
|---|---|---|
| `coding.md` | 错误包装、context、并发、包边界、装配、日志、资源关闭、依赖与生成、体量与复杂度 | `GO-101`–`GO-109` |
| `naming.md` | 包名、文件名、类型与接口、函数、变量、常量、缩写、测试、契约面、单位 | `GO-401`–`GO-410` |
| `testing.md` | 表驱动、临时目录、时间等待、集成门、基准 | `GO-201`–`GO-204` |
| `service.md` | HTTP 服务、存储与迁移、输入与路径安全 | `GO-301`–`GO-303` |

## 6. 与核心册的映射

| 核心条款 | Go 落地 |
|---|---|
| ARCH-002/003 模块边界 | `internal/` 分层与 `cmd/` 装配根（GO-104/105） |
| DEV-001 失败模型 | 错误包装与判定（GO-101） |
| DEV-002 取消与超时 | `context` 首参与传播（GO-102） |
| DEV-003 并发 | goroutine 生命周期与 `-race`（GO-103） |
| DEV-004 资源与池 | `defer Close`、优雅停机、连接池（GO-107） |
| CODE-007 静态门禁 | gofmt / go vet / `-race`（GO-108 + README §4） |
| CODE-004/009 命名 | 包名、文件、测试与契约面的 Go 口径（GO-401–GO-410） |
| CMP-002/003 体量与职责 | 文件/函数阈值与 `golangci-lint` 映射（GO-109） |
| TEST-001 分层 | 单元与集成门分离（GO-203） |
| DOC-004 使用指南 | `cmd` 帮助与 README 用法 |

## 7. 成熟度目标

| 级别 | Go 仓判据 |
|---|---|
| C0 | `AGENTS.md` 门表 + 规则源指针 |
| C1 | 引用的 `GO-*` 编号全部登记 |
| C2 | `go.mod` + `gofmt`/`vet` 可执行（可选 golangci 配置） |
| C3 | CI 执行 format/build/vet/test（`-race`） |
| C4 | 覆盖率/静态检查/依赖棘轮在位 |

Go 仓脚手架见 [`../../templates/repo-scaffold/go/`](../../templates/repo-scaffold/go/)。
