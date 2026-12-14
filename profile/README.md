# KernLab

**可组合的基础设施体系** —— .NET 底层产品 + 多语言工程标准；自研内核、零黑盒依赖、可嵌可组合。

*Composable infrastructure stack — .NET low-level products with multi-language engineering standards.
Self-built, zero black-box dependencies, embeddable and composable.*

## 产品矩阵

| 产品 | 定位 | 文档 | 包 |
|---|---|---|---|
| **KernLab.Tier** | 字节存储内核：KV / WAL / Blob / Queue / TimeSeries；编译期序列化消费 Loom | [tier](https://docs.kernlab.dev/tier/) | `alpha`（组件包） |
| **KernLab.Loom** | 编译期层：源生成器 + 规则分析器 + 构建骨架；Tier 为 0 号消费者 | [loom](https://docs.kernlab.dev/loom/) | `alpha`（组件包） |
| **KernLab.Cell** | 运行时容器：一租户一进程 + 池化 + OS 级资源边界 | [cell](https://docs.kernlab.dev/cell/) | `alpha` |
| **KernLab.Claim** | 统一认证中心：身份验证与声明签发 | 筹备中 | `alpha` |
| **KernLab.Traffic** | 全协议统一流量平台：单端口多协议复用、指令流编排、原生多租户 | [traffic](https://docs.kernlab.dev/traffic/) | 开发中 |
| **KernLab.Synod** | Raft 强一致分布式 K-V：多副本表决 | 设计阶段 | — |
| **KernLab.Cohort** | 分布式开发框架底座：注册中心 + 配置中心 + 源生成端点 | 开发中 | — |

> 包状态以 [nuget.org](https://www.nuget.org/packages?q=KernLab) 为准；`alpha` / `beta` / `rc` 为预览版，不承诺兼容，语义见 [`VERSIONING.md`](https://github.com/kernlab-dev/.github/blob/main/VERSIONING.md)。
> 产品门户：[kernlab.dev](https://kernlab.dev) · 统一文档站：[docs.kernlab.dev](https://docs.kernlab.dev)

## 工程立场（.NET 产品线）

- **纯托管自研内核**：零 Native 黑盒依赖，无第三方存储引擎与中间件。
- **编译期优先**：协议、内存布局、端点与装配由源生成器在编译期织出；运行期零反射、稳态零分配、AOT 就绪。
- **零警告红线**：全解决方案 `TreatWarningsAsErrors`；`NoWarn` 豁免必须带理由。

## 工程标准

- **分层**：[`standards/`](https://github.com/kernlab-dev/.github/tree/main/standards)——语言无关核心（架构/开发/编码/测试/审查/安全/性能/文档/运维/分支）+ 语言包（C# / TypeScript / Python / Go）+ 仓域规则。
- **可执行**：规范自身过自检（编号登记、结构、禁叙事、链接），CI 统一 `gate.yml` 单入口。
- **可审计**：每个仓 `AGENTS.md` 做「门 + 地图」，判例与缺陷台账在各自仓库；文档是契约，不是日志。

## 维护模式

个人维护的预览项目：问题与提案尽力处理，**不承诺 SLA**；渠道仅 GitHub Issues / Discussions，不接受私下咨询。

## 安全

漏洞请走私密报告渠道，见 [`SECURITY.md`](https://github.com/kernlab-dev/.github/blob/main/SECURITY.md)。**不要在公开 Issue 披露未修复的安全问题。**

## License

MIT © 2026 kernlab.dev