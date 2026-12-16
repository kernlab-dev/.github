# Python 仓脚手架

按组织 Python 标准（[`standards/lang/python/`](../../../lang/python/)）预置的最小可运行仓脚手架。

## 使用

1. 复制本目录到新仓根：

   ```bash
   cp -r standards/templates/repo-scaffold/python/* <新仓>/
   ```

2. 改包名：`src/kernlab_app/` → `src/<你的包名>/`，同步修改：
   - `pyproject.toml` 的 `name` / `[tool.hatch.build.targets.wheel].packages`
   - `src/<包名>/__main__.py` 与 `tests/test_smoke.py` 的 import
   - `AGENTS.md` 的仓名与域规则占位
3. 生成锁文件并提交：

   ```bash
   uv lock
   uv sync
   ```

4. 本地过门：

   ```bash
   uv run ruff format --check .
   uv run ruff check .
   uv run mypy src
   uv run pytest
   ```

5. 推 `dev` 分支并开 PR；gate 已按组织单入口接线（`stacks: python`）。

## 说明

- 模板不含 `uv.lock`（须由本仓首次 `uv lock` 生成后入库）。
- `.gitattributes` 钉 LF：ruff format 按 LF 判定，CRLF 工作树会直接判红。
- 需要外部依赖的集成测试放 `tests/integration/` 并标 `@pytest.mark.integration`；CI 用 `uv run pytest -m integration` 显式执行。
- 自建机运行：在 `gate.yml` 的 `v10-ci` 节点加 `runner: linux-h` 与 `toolchain_mode: preinstalled`。
- 发布（r10）与文档站（w10）节点按需启用，见 CI-GATE。

## License

MIT © 2026 kernlab.dev
