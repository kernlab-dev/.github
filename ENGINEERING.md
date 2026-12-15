# KernLab 工程纪律（公共索引）

> **文档类型**：索引｜**状态**：生效｜**所有者**：工程规范 owner｜**适用**：kernlab-dev 全部仓库
> **正典**：[`standards/README.md`](standards/README.md)（核心册 + 语言包）
> 本文只保留**跨语言身份、协作与承诺**；具体规则一律引用标准册，不在此复述。

## 1. 规则去哪读

| 内容 | 位置 |
|---|---|
| 语言无关规则 | [`standards/core/`](standards/core/)（架构/开发/编码/测试/审查/安全/性能/文档/运维） |
| 语言落地规则 | [`standards/lang/`](standards/lang/)（csharp / typescript / python / go） |
| 仓域红线与域判例 | 各仓 `AGENTS.md`（门 + 地图）与 `docs/rules/` |
| 仓域判例 | 各仓 `docs/cases/`（索引 README） |
| 内部运维与分支/发布 | `.github-private`（成员可见） |

## 2. 组织身份

- GitHub 仓名：`kernlab-<product>`（小写连字符）。
- 代码、包与命名空间前缀：**`KernLab.*`**（大写 L）。各生态的包名显示规则由其注册表决定：.NET 包显示大小写在首次发布时锁定，改名需等上游发版（详见 C# 语言包）。
- 每个仓必须有 `AGENTS.md`：只放执行铁律、规则源地图、目录契约与本仓硬门槛；通用条文引用标准册。

## 3. 跨仓协作

- **下层有的不自研**：缺能力向下游仓提 issue 排期；不在上游自研补丁绕过，也不在消费仓手搓替代品。等待期的临时实现必须标注过期条件并可追踪。
- **通用能力优先复用**：产品域专属能力才留仓内；跨产品共用的编译期或运行时能力由既有基础仓提供。
- **跨仓静默契约**：改而漏改不报错、只让规则静默失效或能力静默关闭的契约，必须成批同步。C# 场景（源生成器 FQN、分析器配置键、诊断 ID）见 `standards/lang/csharp/coding.md` CS-114。

## 4. 质量与交付

- **零警告红线**：编译警告视为缺陷；抑制必须带理由并限定范围（`standards/core/coding.md` CODE-007）。
- **命名基线**：英文标识符、一词一义、多词可切分；各语言分册见 `standards/lang/<语言>/naming.md`，公开名改名按契约变更处理（`standards/core/coding.md` CODE-009）。
- **单元体量**：函数/类型/文件超硬阈值禁合入；依赖束必须内聚、禁上帝容器；生成物、迁移、快照与数据表按路径豁免；存量基线只降不升（`standards/core/complexity.md`）。
- **前端组件**：SFC 允许三块同文件，但业务逻辑、模板转换与全局样式必须外移；展示组件不取数、不碰 store（`standards/lang/typescript/vue.md`）。
- **规范机械化**：代码规范检查内嵌 v10-ci（`standards/ci/README.md`），仓库只提供配置、基线与模式；首期 advisory，不覆盖仓库配置。
- **测试是质量门**：分层、Skip 底线、超时先取证、flake 按缺陷处理（`standards/core/testing.md`）。
- **审查三态**：PASS / FAIL / NO-GATE；结论必须主体验证并覆盖 A–H 维度（`standards/core/review.md`）。
- **文档分型**：规范、指南、决策、判例、台账、设计各归其位；规范不写过程叙事（`standards/core/documentation.md`）。

## 5. 版本、发布与支持

- 分支模型（双线：`main` 发布线 + `dev` 集成线）见 [`standards/core/branching.md`](standards/core/branching.md)；对外版本与兼容承诺：[`VERSIONING.md`](VERSIONING.md)。
- 内部例外登记、发布操作与 CI 资源：`.github-private` 的 `ops/BRANCHING.md` / `ops/RELEASE.md` / `ops/ci/README.md`；门禁模型见 [`CI-GATE.md`](CI-GATE.md)。
- 安全报告：[`SECURITY.md`](SECURITY.md)；支持渠道：[`SUPPORT.md`](SUPPORT.md)。

## 6. 产品族消费纪律

Tier 产品族的消费纪律（存储结构、IO 抽象、生成器复用等）属产品域规则，见成员仓 `.github-private/domain/TIER.md` 与对应仓 `AGENTS.md`；本文不复制。