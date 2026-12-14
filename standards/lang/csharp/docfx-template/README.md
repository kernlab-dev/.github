# C# 文档站模板（docfx）

> **文档类型**：指南｜**状态**：生效｜**所有者**：C# 工程 owner｜**适用**：.NET 产品仓 `docs-site/`
> **范围**：仅 .NET/docfx——`docfx metadata` 依赖 csproj 与 dll 旁 XML 注释。其它语言栈的生成器与模板在各自语言包登记。
> **规则**：[`core/documentation.md`](../../../core/documentation.md)（DOC-007）；发布节点：[`CI-GATE.md`](../../../../CI-GATE.md) 的 `w10-docs-deploy`。

## 1. 定位

组织内 .NET 产品文档站的标准形态：样式、导航、构建与发布统一，产品仓照抄即可与 `docs.kernlab.dev/<product>/` 组织文档站一致。

## 2. 快速开始

1. 产品仓建 `docs-site/`，放入本目录四个文件（`docfx.json` / `main.css` / `toc.yml` / `index.md`），按占位符填写产品名与项目清单。
2. 各发布项目做 Release 构建——docfx metadata 依赖 dll 旁的 XML 注释。
3. 配 `DOCS_SYNC_TOKEN`（对 `kernlab-dev/kernlab-docs` 有 `actions:write`）。
4. `push main` 触发：构建 → artifact `docs-site` → 聚合仓部署到 `docs.kernlab.dev/<product>/`。
5. 本地挂 `/<product>/` 前缀预览并逐链接核对后上线。

## 3. 文件清单

| 文件 | 用途 | 用法 |
|---|---|---|
| [`docfx.json`](docfx.json) | metadata + build 配置骨架 | 复制到 `docs-site/docfx.json`，按注释改项目清单与产品名 |
| [`main.css`](main.css) | 组织统一样式 | 原样复制，禁止私改——一致性优先 |
| [`toc.yml`](toc.yml) | 顶部导航骨架 | 按产品章节改名改链接 |
| [`index.md`](index.md) | landing 页骨架（hero + 特性卡 + 文档导航 + 快速链接） | 填产品名/简介/卡片并补全导航 |
| [`../../../../workflow-templates/gate.yml`](../../../../workflow-templates/gate.yml) | CI 入口模板 | Actions 页实例化；文档站参数配在 `w10-docs-deploy` 节点 |

## 4. 反模式

| 症状 | 为什么错 | 正确形态 |
|---|---|---|
| metadata 项目清单不全 | 缺失项目对应的 API 参考整层消失，构建仍成功 | `docfx.json` 列全发布项目；CI 逐项目构建且失败即停 |
| 对外链接使用项目层级路径 | URL 随目录摊平变 404 | 固定短名映射（`core` / `core-net` / …），对外只用短名 |
| 资源写根绝对路径（`/favicon.ico`） | 部署在 `/<product>/` 子路径下全部断链 | 全相对链接；模板保持相对 |
| 配置 `_appBasePath` 解决子路径 | 当前 docfx modern 模板下无效 | 不配置；子路径兼容靠相对链接 |
| 根路径 `serve` 当作验证 | 子路径断链只在子路径下暴露 | 本地挂 `/<product>/` 前缀 + 真浏览器核对 |
| 改模板默认样式 | 各产品分叉，组织文档站观感漂移 | `main.css` 原样复制，样式变更先改模板再全组织同步 |
| `toc.yml` 引用未生成页面 | 构建警告刷屏，真问题被淹没 | 只引用确实生成的页面；新增警告清零 |
| 发布 workflow 的 `paths` 漏文档源 | 文档改了站不更新 | `paths` 覆盖 `src/**/docs/**`、站点目录、根 README |
| `DOCS_SYNC_TOKEN` 未配 | dispatch 静默失败 | workflow 对空 token 显式打日志跳过（不假绿） |
| perf 文档平铺在 docs 根 | 与使用指南混排，导航混乱 | perf 族统一 `docs/<层>/perf/` |
| 首页缺文档导航区块 | 与组织文档站不一致，发现面缺失 | 使用 `index.md` 完整骨架（hero + 卡片 + 导航 + 快速链接） |
| 聚合仓裸路径直出页面 | 相对 CSS 解析到根，整页裸排 | 聚合仓对裸路径一律 301 到带斜杠 |

## 5. 维护与升级

- 样式单源：改 `main.css` 先改本模板，再逐产品仓同步。
- docfx 版本：CI 安装最新 stable；升级先在单个产品仓全量构建绿，再升模板。
- 非 .NET 栈接入文档站时，在本语言包登记生成器与目录契约，不复制本模板。