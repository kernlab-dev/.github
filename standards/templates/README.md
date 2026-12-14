# 模板

| 模板 | 用途 |
|---|---|
| [`AGENTS.md`](AGENTS.md) | 仓规则入口模板（门 + 地图），按语言与仓域填写占位 |
| [`repo/python/`](repo/python/) | Python 仓脚手架：pyproject（uv/ruff/mypy/pytest）、`src` 布局、gate.yml、AGENTS.md、冒烟测试 |

语言包与模板的对应关系：

| 语言 | 语言包 | 仓模板 |
|---|---|---|
| C# | [`../lang/csharp/`](../lang/csharp/) | 待建（现有 `repo-template` 仓为 C# 实例） |
| Go | [`../lang/go/`](../lang/go/) | 待建 |
| Python | [`../lang/python/`](../lang/python/) | [`repo/python/`](repo/python/) |
| TypeScript | [`../lang/typescript/`](../lang/typescript/) | 待建 |

新建模板时必须同时给出门禁命令与 `AGENTS.md` 硬门槛表；模板不得引入组织标准之外的工具链。