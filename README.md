# kernlab-dev/.github

本仓是 GitHub 约定的**组织级特殊仓库**，承载以下职责：

1. **组织公开门面**：`profile/README.md` 渲染在组织 Overview 页（public 视图）。
2. **组织级默认社区健康文件**：本仓根部的 `SECURITY.md` / `SUPPORT.md` 等，
   会被组织内**没有自建同名文件**的仓库当作回退继承。注意这些默认文件
   **不会**出现在文件浏览器、git 历史、克隆与下载里——它们是隐形的回退。
3. **组织公共文档**：[`ENGINEERING.md`](ENGINEERING.md)（工程纪律公共索引）、
   [`VERSIONING.md`](VERSIONING.md)（对外版本与兼容性承诺）。
   .NET 文档站模板在 [`standards/templates/docs-site/dotnet-docfx/`](standards/templates/docs-site/dotnet-docfx/)；
   诊断 ID 注册表已移入 [`standards/lang/csharp/diagnostics-ids.md`](standards/lang/csharp/diagnostics-ids.md)，
   根 [`RULES.md`](RULES.md) 保留指引页。

4. **组织共享流水线（逻辑单源）**：[`CI-GATE.md`](CI-GATE.md) 是门禁规范正典——单入口 `gate.yml`、
   节点注册表、路由矩阵、节点契约与多语言栈（dotnet / node / python / go）。执行实现为
   [`.github/workflows/`](.github/workflows/) 下的 `reusable-<节点码>.yml`；各仓只留调用桩，
   新仓从 [`workflow-templates/`](workflow-templates/)（Actions 页可选）取模板。
   注意：本仓 workflows **不会自动跑在别的仓**——事件只触发事件所在仓的 workflow，
   共享靠各仓显式 `uses:` 调用。

5. **多语言工程标准（正典）**：[`standards/`](standards/)——核心册（语言无关：架构/开发/编码/测试/审查/安全/性能/文档/运维）+
   语言包（csharp / typescript / python / go）+ 规则编号注册表 + 规范自检工具；
   仓接入模板与 `AGENTS.md` 模板见 [`standards/templates/`](standards/templates/)。

分支模型（`main` + `dev`）、发布流程、仓地图与迁移台账在成员可见的 **`.github-private`**（不在此公开仓）；
对外只需要版本承诺时读 [`VERSIONING.md`](VERSIONING.md)。

> GitHub 要求组织级默认社区健康文件的载体仓为 public（托管型组织可 internal），故本仓为 public。

MIT © 2026 kernlab.dev
