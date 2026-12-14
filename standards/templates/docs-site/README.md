# 文档站模板

按生成器分目录存放；每种生成器只服务对应的语言/生态，不设跨语言统一模板。

| 模板 | 生成器 | 适用 |
|---|---|---|
| [`dotnet-docfx/`](dotnet-docfx/) | DocFX（`docfx metadata` 读 csproj/dll XML 注释） | .NET / C# 产品仓 `docs-site/` |

通用规则见 [`../../core/documentation.md`](../../core/documentation.md)（DOC-004/005/007）；发布节点见 `CI-GATE.md` 的 `w10-docs-deploy`。
非 .NET 栈接入文档站时，在对应语言包登记生成器、目录契约与构建命令，再在本目录新增模板。