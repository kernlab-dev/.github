# CI 仓槽位模板（v20-extension / v40-heavy）

> **文档类型**：模板说明｜**状态**：生效｜**所有者**：CI owner
> **正典**：[`CI-GATE.md`](../../../../CI-GATE.md) §7.0（槽位通用契约）

`v20-extension` 与 `v40-heavy` 没有中央 reusable，由各仓提供槽位文件。槽位是 **`workflow_call` 子工作流**，不是第二个入口：
gate 的 job 只做 `uses: ./.github/workflows/<node>.yml`，槽位内部才放仓专属步骤。

## 1. 复制与改名

| 模板 | 复制到 | gate 接线 |
|---|---|---|
| [`v20-extension.yml`](v20-extension.yml) | `.github/workflows/v20-extension.yml` | `v20-extension: { uses: ./.github/workflows/v20-extension.yml }` |
| [`v40-heavy.yml`](v40-heavy.yml) | `.github/workflows/v40-heavy.yml` | `v40-heavy: { uses: ./.github/workflows/v40-heavy.yml }` |

复制后替换文件内 `TODO`，不要保留模板提示语。

## 2. 命名规则

| 对象 | 规则 | 例 |
|---|---|---|
| 槽位文件 | `<节点码>.yml` | `v20-extension.yml` |
| 工作流名 | `name: <节点码>` | `name: v20-extension` |
| 单 job 槽位 | job 键 `run` | `jobs.run` |
| 多 job 槽位 | job 键 `<节点码>-<purpose>`（kebab） | `v40-aot` / `v40-soak` |
| 输入 | snake_case，按语义命名 | `base_url` / `suite` / `runner` |
| secrets | UPPER_SNAKE，逐个声明 | `EXT_TOKEN` / `SOAK_DB_URL` |
| artifact | `<节点码>-<purpose>-<run_id>` | `v40-soak-123456` |

## 3. 硬约束

- 只允许 `on: workflow_call`；禁止自带 `push` / `pull_request` / `schedule` 触发。
- 顶层 `permissions: contents: read`；需要提升时只在该 job 内提升。
- 禁止 `secrets: inherit`；所有 secrets 在 `workflow_call.secrets` 声明并由 gate 显式映射。
- 自建机步骤禁止 `sudo` / `apt-get` 安装（INV-9）；缺工具指向 runner 安装器。
- 不重复 v10 的 build/test；v20 只做 v10 之后的扩展验证，v40 只做重型验证。
- 复杂脚本放仓内 `.github/scripts/`，YAML 只做接线（CI-GATE §7.0.1）；脚本 `.sh` / `.py` 均可，按扩展名选解释器。
- v20 单 job ≤30 分钟；v40 只由 `schedule` / `dispatch` / `push main` 激活，显式设置 timeout。
- 资源收尾步骤必须 `if: always()`；外部测试栈/容器/临时目录在失败路径也释放。
- gate.yml 内不得内联槽位步骤——槽位逻辑只放槽位文件（INV-5）。

## 4. 两个节点的边界

| 节点 | 激活场景 | 放什么 | 不放什么 |
|---|---|---|---|
| `v20-extension` | PR，且 v10 绿 | 外部端点、跨服务 e2e、集群/容器联调 | 长稳压测、AOT、全平台矩阵 |
| `v40-heavy` | `schedule` / `dispatch` / `push main` | AOT、长稳、压测、全矩阵 | PR 路径、快速反馈门 |

## 5. 反模式

- 在槽位文件里写 `on: pull_request` → 第二个入口，违反 INV-1。
- 把 v20/v40 步骤直接写进 `gate.yml` → 违反 INV-5，仓间不可复用。
- 用 `secrets: inherit` 图省事 → 全量 secret 暴露。
- 在槽位里重新 build/test 一遍 v10 已做的内容 → 时长翻倍且结果可能不一致。
- 无 timeout、无收尾、无 artifact 命名 → 重跑/排障不可复现。
