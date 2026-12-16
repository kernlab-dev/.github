# <仓库名>

<一句话定位>

## 开发

- Go 1.27；模块路径 `github.com/kernlab-dev/<仓库名>`（创建后替换）
- 分层：`cmd/` 只装配；`internal/{domain,app,infra,delivery}` 依赖单向

```bash
make fmt
make vet
make test
make lint
```

## 规范

- 仓规则入口：[`AGENTS.md`](AGENTS.md)
- 组织标准：[`standards/lang/go/`](https://github.com/kernlab-dev/.github/tree/main/standards/lang/go)
- 门禁：[`gate.yml`](.github/workflows/gate.yml)（组织单入口，`stacks: go`）

## License

MIT © 2026 kernlab.dev
