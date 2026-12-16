# standards/tools

| 工具 | 用途 | 调用方 |
|---|---|---|
| `standards-check.py` | 规范册结构、编号登记、禁日期/叙事、相对链接自检 | `e30-standards` corpus 模式；本地 `python standards/tools/standards-check.py` |
| `ci-standards.py` | 代码规范契约（配置存在性）、体量度量、基线棘轮 | `standards-contract` composite action；v10 各栈规范门 |

两脚本都只用 Python 标准库，UTF-8 输出；仓库不复制脚本，CI 通过 action 包内路径调用。