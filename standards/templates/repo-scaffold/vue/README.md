# <仓库名>

<一句话定位>

## 开发

- Node 24 + pnpm 12.29（`packageManager` 钉版）
- Vue 3 + Vite + TypeScript strict；路由 `vue-router`，状态 `pinia`
- 结构：`src/{components,views,domain,router,styles}` + `tests/`；业务逻辑放 `domain/`，组件只做视图胶水
- `pnpm-workspace.yaml` 放行 `esbuild` 构建脚本（pnpm 12 的 `allowBuilds`，不再读 `package.json` 的 `pnpm` 字段）

```bash
pnpm install
pnpm format
pnpm lint
pnpm type-check
pnpm test
pnpm build
```

## 规范

- 仓规则入口：[`AGENTS.md`](AGENTS.md)
- 组织标准：[`standards/lang/typescript/`](https://github.com/kernlab-dev/.github/tree/main/standards/lang/typescript)
- 门禁：[`gate.yml`](.github/workflows/gate.yml)（组织单入口，`stacks: node`，type 检查用 `vue-tsc`）

## License

MIT © 2026 kernlab.dev
