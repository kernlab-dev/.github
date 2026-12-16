# KernLab CI 门禁规范（Gate）

> **文档类型**：规范｜**状态**：生效｜**适用**：kernlab-dev 组织全部代码仓
> **关联**：[`standards/README.md`](standards/README.md)（工程标准正典）· [`.github-private/ops/ci/`](https://github.com/kernlab-dev/.github-private/tree/main/ops/ci)（资源池 / runner / 工具链 / 自愈）· [`.github-private/ops/BRANCHING.md`](https://github.com/kernlab-dev/.github-private/blob/main/ops/BRANCHING.md)（分支）· [`.github-private/ops/RELEASE.md`](https://github.com/kernlab-dev/.github-private/blob/main/ops/RELEASE.md)（发布）· [`.github-private/cases/ci-gate.md`](https://github.com/kernlab-dev/.github-private/blob/main/cases/ci-gate.md)（判例）· [`VERSIONING.md`](VERSIONING.md)

## 1. 定位与范围

本文件规定组织内所有仓库的 CI 门禁形态：唯一入口、节点注册表、路由矩阵、节点契约、工具链契约、安全边界与变更规则。
执行实现单源在本仓 `.github/workflows/reusable-*.yml`；各仓 `gate.yml` 只做触发、接线与仓参数。

**两类"规范检查"不得混淆**：

| 阶段 | 检查对象 | 载体 | 节点 |
|---|---|---|---|
| **代码规范阶段** | 源码格式、命名、体量、配置契约 | v10 内嵌步骤 | `v10-ci` |
| **规范语料自检** | 规范文档的编号、册结构、禁叙事、链接 | 独立工作流 | `e30-standards` |

资源容量、runner 机群、自愈与监控见私有仓 `ops/ci/`；事故与判例见 `cases/ci-gate.md`，本文件不复述。

## 2. 术语

| 术语 | 定义 |
|---|---|
| **Gate** | 仓内唯一 CI 工作流（文件 `gate.yml`，工作流名 `Gate`） |
| **节点** | Gate 内的一个 job（job 键 = 节点码） |
| **层码** | 节点所属层：`e` 入口 / `v` 验证 / `m` 汇合 / `r` 发布 / `w` 文档站 / `o` 运维 |
| **reusable** | 组织单源可复用工作流 `kernlab-dev/.github/.github/workflows/reusable-<节点码>.yml` |
| **槽位** | 仓内 `workflow_call` 文件 `<节点码>.yml`，用于替代 reusable 的仓专属形态 |
| **代码规范阶段** | v10 内嵌的契约校验、体量度量与 format/lint/type 门（advisory / enforce） |
| **快速通道** | `docs/*` → `dev` 且 diff 纯文档的 PR 路径（免全量 CI，自动合并） |
| **重线** | 长耗时验证（AOT / 长稳 / 全矩阵），只在 `schedule` / `dispatch` / `push main` 激活 |

## 3. 不变量

| 编号 | 不变量 |
|---|---|
| **INV-1 单入口** | 每仓只有一个工作流文件 `gate.yml`。PR 门禁、docs 快速通道、发布、文档站、nightly、手动全部经它分流，不存在第二个入口文件。 |
| **INV-2 入口恒跑** | `e10-policy` 与 `e20-triage` 不挂任何 `if`，任何事件都执行。 |
| **INV-3 唯一合法红** | `e10-policy` 红 = 非法输入，下游短路是正确行为；其余节点不得用跳过伪装成功，也不得失败后假绿。 |
| **INV-4 显式传递** | 凡挂 `needs` 的节点一律显式求值：`!cancelled() && needs.<父>.result == 'success' && <业务条件>`；禁用隐式 `success()`。 |
| **INV-5 单源收口** | 执行逻辑只在 reusable；`gate.yml` 只含触发块、节点接线与仓参数。 |
| **INV-6 命名** | 节点码 `<层码><序号>-<语义名>`（全小写 kebab）；reusable 文件名 `reusable-<节点码>.yml`；槽位文件名 `<节点码>.yml`。新增节点必须落入既有层码；新增层码须先改本文件。 |
| **INV-7 顶层授权** | `gate.yml` 顶层固定 `contents: read` + `id-token: write`。r10 的 OIDC 发布权限由 caller 顶层授予，缺失 = 整条 workflow `startup_failure`。 |
| **INV-8 时长红线** | 非 `main` 分支的单 job 硬上限 30 分钟（`timeout-minutes: 30`）。超线验证必须移入 `v40-heavy`（只在 `schedule` / `dispatch` / `push main` 跑）。 |
| **INV-9 工具链预装** | 自建 runner 的工具链由机器预装（`ops-kit/images/ci-runner/install.sh` 钉版），作业步骤禁止 `sudo` / `apt-get` 安装；缺工具 = 红并指向安装器。 |
| **INV-10 secrets 最小面** | secrets 只在需要它的节点做 `secrets:` 映射；其他节点不可见。 |

## 4. 入口契约

`.github/workflows/gate.yml` 的固定骨架：

| 项 | 规定值 |
|---|---|
| 工作流名 | `Gate` |
| 触发 | `push: branches [main], tags ['v*']`；`pull_request: branches [main, dev]`；`schedule`（仓按需）；`workflow_dispatch` |
| 并发组 | `gate-${{ github.workflow }}-${{ github.ref }}`，`cancel-in-progress: true` |
| 权限 | `contents: read`、`id-token: write` |
| job 键 | 必须等于节点码（`e10-policy` / `v10-ci` / …） |
| job 显示名 | SHOULD `<节点码>：<中文职责>`（如 `v10-ci：完整门禁`），日志可直接定位节点 |
| 脚本 | `gate.yml` 不得含 `run:`；逻辑只在 reusable 或 composite action |
| 节点 | `e10-policy`、`e20-triage` 恒在；`e30-standards`、`v10-ci`、`v30-docs`、`m10-docs-merge` 为缺省接线；`v20-extension`、`v40-heavy` 按需启用；`r10-release`、`w10-docs-deploy` 自带触发自守卫 |
| 模板 | `workflow-templates/gate.yml`（新建仓从 Actions 页实例化） |

## 5. 节点注册表

| 节点 | 职责 | 执行载体 | reusable |
|---|---|---|---|
| `e10-policy` | 来源分支 / Tag / 版本 / CHANGELOG 强校验 | `ubuntu-latest` | `reusable-e10-policy.yml` |
| `e20-triage` | 分诊，产出路由信号 `docs_only` | `ubuntu-latest` | `reusable-e20-triage.yml` |
| `e30-standards` | 规范语料自检（编号登记 / 册结构 / 禁叙事 / 链接） | `ubuntu-latest` | `reusable-e30-standards.yml` |
| `v10-ci` | 完整门禁（多栈 build + test + 代码规范阶段） | `runner` / `runners_matrix`（缺省 `ubuntu-latest`） | `reusable-v10-ci.yml` |
| `v20-extension` | 仓扩展验证（外部端点 / e2e / 集群） | 按仓（`linux-h` / `linux-l`） | 仓槽位 |
| `v30-docs` | docs 质量门（文档站内死链） | `ubuntu-latest` | `reusable-v30-docs.yml` |
| `v40-heavy` | 重线（AOT / 长稳 / 全矩阵） | `linux-l` / `linux-h` | 仓槽位 |
| `m10-docs-merge` | 快速通道 squash 合并 + 删临时分支 | `ubuntu-latest` | `reusable-m10-docs-merge.yml` |
| `r10-release` | 发布管线（build → pack → publish） | `ubuntu-latest` | `reusable-r10-release.yml` |
| `w10-docs-deploy` | 文档站构建 → 聚合 → 上站 | `ubuntu-latest` | `reusable-w10-docs-deploy.yml` |
| `o10-nuget-unlist` | 运维工具（dispatch-only，组织中央单实例） | `ubuntu-latest` | `o10-nuget-unlist.yml` |

## 6. 路由矩阵

| 节点 | 激活条件 | runner |
|---|---|---|
| `e10-policy` | 无（恒跑） | `ubuntu-latest` |
| `e20-triage` | 无（恒跑；非 PR 上下文返回 `docs_only=false`） | `ubuntu-latest` |
| `v10-ci` | `e10` 绿 ∧ `e30` 绿 ∧ `¬schedule` ∧ `¬tag` ∧ `¬快速通道` | `linux-h` / 矩阵 |
| `v20-extension` | `e10` 绿 ∧ `v10` 绿 ∧ `pull_request` | 按仓 |
| `v30-docs` | `e10` 绿 ∧ `docs_only=true` ∧ `docs/* → dev` | `ubuntu-latest` |
| `v40-heavy` | `e10` 绿 ∧（`schedule` ∨ `dispatch` ∨ `push main`） | `linux-l` / `linux-h` |
| `e30-standards` | `e10` 绿 ∧ `¬schedule` ∧ `¬tag` | `ubuntu-latest` |
| `m10-docs-merge` | `e30` 绿 ∧ `v30` 绿 ∧ 快速通道 ∧ 非 draft | `ubuntu-latest` |
| `r10-release` | `push` ∧ tag `v*` | `ubuntu-latest` |
| `w10-docs-deploy` | `push main`（内部再判参数与文档路径） | `ubuntu-latest` |

**快速通道** = 来源 `docs/*` ∧ 目标 `dev` ∧ diff 纯文档。`.github/**` 恒非文档。
**发布 PR 编译模式**：来源 `chore/release-*` ∧ 目标 `dev` → v10 只构建不跑测试（版本 bump 零代码变更）；代码规范阶段仍随 v10 执行。

| 场景 | 激活节点 |
|---|---|
| `docs/*` 纯文档 PR → dev | e10, e20, e30, v30, m10（e30 无规范语料时 notice 跳过） |
| `feat/*` / `fix/*` 代码 PR → dev | e10, e20, e30, v10, v20* |
| `docs/*` 夹代码 PR → dev | 同上（triage 判 false） |
| 非法来源 PR（如 `feat/* → main`） | e10 红，全链短路（秒级） |
| `push main` | e10, e20, e30, v10, v40*, w10（内部守卫） |
| tag `v*` push | e10（tag policy）, r10 |
| `schedule` | e10, e20, v40* |
| `workflow_dispatch` | e10, e20, e30, v10, v40*（v20/v30/m10/r10/w10 因事件或业务条件不激活） |

`*` = 仓按需启用的节点。**代码规范阶段不是独立节点**：它随 v10 执行；完全自写的 v10 槽位不继承，需迁回中央 v10 或在槽位内单独接入。

## 7. 节点契约

### 7.0 槽位通用契约（v20 / v40）

`v20-extension` 与 `v40-heavy` 没有中央 reusable，由仓提供槽位文件。门禁的唯一入口仍是 `gate.yml`：gate 的 job 只做 `uses: ./.github/workflows/<节点码>.yml`，槽位内部才放仓专属步骤。

| 项 | 规定 |
|---|---|
| 文件 | `.github/workflows/<节点码>.yml`；工作流名 `name: <节点码>` |
| 触发 | 仅 `on: workflow_call`；禁止自带 `push` / `pull_request` / `schedule` |
| 权限 | 顶层 `permissions: contents: read`；提升只限需要它的 job |
| 超时 | `v20` 单 job ≤30 分钟；`v40` 显式 timeout（建议 60 分钟），只在 `schedule` / `dispatch` / `push main` 激活 |
| job 命名 | 单 job 槽位用 `run`；多 job 用 `<节点码>-<purpose>`（kebab，如 `v40-aot`） |
| 输入 | `workflow_call.inputs`，snake_case（`base_url` / `suite` / `runner`） |
| secrets | 逐个在 `workflow_call.secrets` 声明，UPPER_SNAKE；禁止 `secrets: inherit` |
| 产物 | artifact 名 `<节点码>-<purpose>-<run_id>` |
| 收尾 | 外部资源/容器/临时目录的释放步骤必须 `if: always()` |
| 复用 | 不重复 v10 的 build/test；gate.yml 内不得内联槽位步骤（INV-5） |
| 模板 | [`standards/templates/ci/slots/`](standards/templates/ci/slots/README.md)（`v20-extension.yml` / `v40-heavy.yml`） |

#### 7.0.1 脚本与 action 边界

`run:` 内超过 15 行、含分支/循环/解析/重试的脚本必须落文件，YAML 只做接线：

| 逻辑位置 | 存放 | 调用 |
|---|---|---|
| 中央 reusable / action | `.github/actions/<id>/scripts/` | `bash "$GITHUB_ACTION_PATH/scripts/x.sh"` 或 `python3 .../x.py` |
| 仓内 gate / v20 / v40 槽位 | 仓内 `.github/scripts/` | `bash .github/scripts/x.sh` |
| 规范度量 | `standards/tools/` | 直接调用 |

- 语言按扩展名：`.sh` 用 bash，`.py` 用 python3；不强制 shell。
- 输入只经环境变量；脚本内禁止出现 `${{ }}`，保证本地可复现。
- `.sh` 必须 `set -euo pipefail`；`.py` 标准库优先；两者都写 `$GITHUB_OUTPUT`、`::error` 与明确退出码。
- 脚本必须 LF、`bash -n` / `py_compile` 通过；CI 增加脚本自检。
- 中央脚本不得依赖调用仓路径；reusable 不得为取脚本再 checkout 自身仓（会引入 `Post checkout`）。

### 7.1 `e10-policy`

| 输入 | 缺省 | 语义 |
|---|---|---|
| `version_project` | 空 | 读取 MSBuild `Version` 的 csproj；空 = 跳过版本对齐 |
| `changelog_file` | `CHANGELOG.md` | 版本段所在 CHANGELOG |
| `tag_prefix` | 空 | 发布线前缀（如 `runtime-`）；空 = 标准 `v*` |
| `dotnet_version` | `8.0.422` | 读取 Version 用的 SDK |
| `require_dev_for_prerelease` | `true` | 预发布 Tag 必须可达 `dev` |
| `require_main_for_ga` | `true` | GA Tag 必须可达 `main` |

校验项与失败语义：

| 事件 | 校验 |
|---|---|
| PR | 目标必须是 `main` / `dev`；到 `main` 只允许来自 `dev` 或 `hotfix/*`；到 `dev` 只允许 `feat/*` `fix/*` `docs/*` `chore/*` `hotfix/*` 或 `main` 回灌 |
| Tag | 必须是 `vX.Y.Z[-alpha.N\|-beta.N\|-rc.N]`；预发布可达 `dev`、GA 可达 `main`；与 `version_project` 的 Version 一致；CHANGELOG 存在该版本段 |

任一校验失败 → 退出非 0，下游全短路。

### 7.2 `e20-triage`

| 输入/输出 | 缺省 | 语义 |
|---|---|---|
| `docs_globs` | 空 | 仓级覆盖的 docs 路径正则（`grep -E`）；空 = 组织缺省口径 |
| 输出 `docs_only` | — | `true` = 纯文档变更；非 PR 上下文恒 `false` |

组织缺省 docs 口径：`\.md$` `\.mdx$` `^docs/` `^docs-site/` `toc.yml|yaml` `COORDINATION.md` `README.*` `*.puml` `*.mermaid` `*.drawio` `repowiki/` `.qoderignore` `.gitignore`。

### 7.3 `e30-standards`

| 输入 | 缺省 | 语义 |
|---|---|---|
| `mode` | `auto` | `corpus`（仓内有 `standards/`）/ `refs`（仓内有 `docs/rules/`）/ `auto` 自动判定 |

- `corpus`：执行 `standards/tools/standards-check.py`——元数据块、规则索引与正文一致、编号唯一且已登记、禁日期与叙事、相对链接可达。
- `refs`：拉取组织 `standards/registry.json`，校验仓内 `docs/rules/**` 出现的规则编号全部已登记；未登记即红。
- 无规范语料（既无 `standards/` 也无 `docs/rules/`）→ notice 跳过，不假绿。
- 入口层：`e10` 策略通过后执行；`v10` 与 `m10` 均以本节点为前置（`needs`），规范不合法时不进入代码构建/自动合并。
- 规则正典仓 `kernlab-dev/.github` 无产品入口，使用独立自检工作流 `standards-selfcheck.yml` 调本节点；该仓不受 INV-1 单入口约束。

### 7.4 `v10-ci`

单 job，`timeout-minutes: 30`，`runs-on` 取自 `runners_matrix`（JSON 数组）或单腿 `runner`。

#### 7.4.1 栈选择与执行顺序

| 输入 | 缺省 | 语义 |
|---|---|---|
| `stacks` | `dotnet` | 逗号分隔的栈集合：`dotnet` / `node` / `python` / `go`。未知值 → 红 |
| `toolchain_mode` | `setup` | `setup` = 托管机，用 setup-* 动作下载并缓存；`preinstalled` = 自建机，只断言不下载（INV-9） |

执行顺序固定：`node → python → go → dotnet`。`node` 前置是前端构建产物在 .NET 构建期内嵌的依赖，不代表 Node 从属于 .NET；`stacks` 只表达集合，不表达顺序。

每栈内部阶段固定：**安装/还原 → 构建 → 规范门 → 测试**；Python 为 `sync → format → lint → type → test`。规范工具 checkout 与契约/体量在所有栈之前执行。前端（Vue/React）不设独立输入，按 Node 栈执行；Node 前置于 .NET 是因为前端产物在 .NET 构建期内嵌，不代表 Node 从属于 .NET。

```
规范工具 + 契约/体量
node:    install → build → format/lint/type → test
python:  sync → format → lint → type → test
go:      build → vet → gofmt/golangci → test
dotnet:  build → dotnet format → test
```

#### 7.4.2 dotnet 栈

| 输入 | 缺省 |
|---|---|
| `solution` | 空 = 根 sln 自动发现 |
| `build_config` | `Release` |
| `test_projects` | `tests/*/*.csproj`（空 = 只构建） |
| `test_solution` | `false`（`true` = 整个 solution 一次 `dotnet test`） |
| `test_filter` | 空 |
| `test_retries` | `0` |
| `dotnet_version` | `8.0.x` |
| `use_setup_dotnet` | `true`（`preinstalled` 模式下无效） |
| `install_aot_toolchain` | `false`（`setup` 模式 apt 安装；`preinstalled` 模式只断言 clang/zlib） |

#### 7.4.3 node 栈

| 输入 | 缺省 | 语义 |
|---|---|---|
| `node_project_path` | 空（仓根） | 工程目录 |
| `node_version` | `24` | `setup` 模式下载版本；`preinstalled` 模式断言 major 一致 |
| `node_build_command` | `npm run build` | 构建命令（pnpm/yarn 仓显式覆盖） |
| `node_test_command` | 空 | 测试命令；空 = 跳过 |

包管理器按锁文件自动选择：`pnpm-lock.yaml` → pnpm、`yarn.lock` → yarn、`package-lock.json` → `npm ci`、无锁 → `npm install`。

#### 7.4.4 python 栈

| 输入 | 缺省 | 语义 |
|---|---|---|
| `python_project_path` | 空（仓根） | 工程目录 |
| `python_version` | `3.13` | `preinstalled` 模式断言可解析 |
| `uv_version` | `0.13.15` | `setup` 模式 setup-uv 版本 |
| `python_lint_command` | `ruff check .` | venv 内无该工具时显式跳过（notice，不假绿） |
| `python_format_command` | `ruff format --check .` | 同上 |
| `python_type_command` | `mypy src` | 同上 |
| `python_test_command` | `pytest -q` | 同上 |

执行顺序：`uv sync → format → lint → type → test`。存在 `uv.lock` → `uv sync --frozen`；否则 `uv sync`。

#### 7.4.5 go 栈

| 输入 | 缺省 | 语义 |
|---|---|---|
| `go_project_path` | 空（仓根） | 工程目录 |
| `go_version` | `1.27` | `setup` 模式下载；`preinstalled` 模式断言（写全 `x.y.z` 则精确匹配） |
| `go_test_args` | 空 | 追加到 `go test ./...` |

构建序列：`go build ./...` → `go vet ./...` → `go test ./...`。

#### 7.4.6 代码规范阶段

| 输入 | 缺省 | 语义 |
|---|---|---|
| `standards_mode` | `advisory` | `off` 关闭；`advisory` 只报告；`enforce` 违规即红 |
| `standards_baseline` | `docs/rules/size-baseline.json` | 体量基线；不存在 = 零基线 |
| `node_format_command` / `node_lint_command` / `node_type_command` | `prettier --check .` / `eslint .` / `tsc --noEmit` | node 规范门命令（经包管理器 exec） |

执行顺序：composite action `standards-contract`（action 包内调用 `ci-standards.py`，无二次 checkout）+ 契约/体量（所有栈之前）→ Node 规范检查（build 后、test 前）→ Go 规范检查（build/vet 后、test 前）→ .NET 规范检查（build 后、test 前）；Python 为同步依赖 → `python-standards` action（format/lint/type）→ pytest。enforce 下规范检查失败会阻断该栈测试；advisory 只报告并继续。

- 契约只校验仓库配置是否包含规定规则，不覆盖仓库配置；缺配置或工具在 `advisory` 下输出 notice/warning，在 `enforce` 下为红。
- Go 命名与体量依赖 runner 预装的 `golangci-lint`；未预装时 `advisory` 记 notice，`enforce` 红。
- 阈值、豁免与基线格式见 `standards/ci/README.md`；`standards_mode=off` 时本阶段全部跳过。
- 覆盖范围只限通过 `reusable-v10-ci.yml` 执行的仓（直接引用或槽位转调）；完全自写的 v10 槽位不继承。
- 本阶段按 Linux runner 设计；Windows 腿需仓槽位自行接入。

### 7.5 `v20-extension`

仓槽位形态，契约见 §7.0；模板 [`standards/templates/ci/slots/v20-extension.yml`](standards/templates/ci/slots/v20-extension.yml)。
只放 v10 之后的扩展验证（外部端点 / e2e / 集群），`needs` 显式求值（INV-4）、单 job ≤30 分钟（INV-8）、自建机遵守 INV-9、不得复用 r10/w10 的 secrets。

### 7.6 `v30-docs`

解析 diff 中 `.md` / `.mdx` 的站内相对链接，死链 → 红（`timeout-minutes: 5`）。

### 7.7 `m10-docs-merge`

合并前复核 head 是否推进（推进 = 判定作废，由新 run 接手）与 `mergeable`；`DOCS_MERGE_PAT` 未配置时**显式跳过并告警**（不假绿）。

### 7.8 `v40-heavy`

仓槽位形态，契约见 §7.0；模板 [`standards/templates/ci/slots/v40-heavy.yml`](standards/templates/ci/slots/v40-heavy.yml)。
只在 `schedule` / `dispatch` / `push main` 激活。AOT 探针、长稳、压测、全矩阵归此节点；不得塞入 PR 路径（INV-8）。资源配额见私有仓 `ops/ci/limits.md`。

### 7.9 `r10-release`

内部阶段串行：`build`（可选全量构建/测试）→ `pack`（`IsPackable=true` 扫描或显式清单）→ `publish`（NuGet，OIDC 或 API key）。
关键输入：`run_tests`、`solution`、`test_projects`、`skip_pack`、`skip_publish`、`pack_projects`、`pack_root`、`dotnet_build`、`dotnet_publish`。
publish job 自身锁 `github.ref` 为 `refs/tags/`（只保证 tag-only；格式与前缀由 e10 校验），不只依赖 gate 条件；OIDC 依赖 caller 顶层 `id-token: write`（INV-7）。

### 7.10 `w10-docs-deploy`

运行守卫以 step output `run` 控制后续步骤：`product`/`project_paths` 未配置 → 恒成功空转；`push main` 无文档路径 → 空转。禁止用 step 级 `exit 0` 当跳过——那只结束当前 step，后续 DocFX 仍会执行。
有文档变更时：Release 构建 → DocFX metadata/build → artifact → 触发 `kernlab-docs` 聚合（`DOCS_SYNC_TOKEN` 未配则末步显式跳过）。

### 7.11 `o10-nuget-unlist`

运维层，dispatch-only、组织中央单实例、不属于仓 gate 节点；参数与回滚口径见 `ops/RELEASE.md`。

## 8. 工具链契约

| 项 | 规定 |
|---|---|
| 托管机 | `toolchain_mode: setup`；setup-* 动作带缓存，版本由仓参数钉定 |
| 自建机 | `toolchain_mode: preinstalled`；基线由 `ops-kit/images/ci-runner/install.sh` 钉版安装，版本清单回写 `.github-private/ops/ci/inventory.md` §4 |
| Go 静态检查 | `golangci-lint` 2.16.0 四机预装（代码规范阶段使用） |
| 缺工具 | `preinstalled` 预检失败 → 红，日志给出安装器路径与缺失项；不得在作业内 fallback 安装 |
| 缓存 | NuGet `~/.nuget/packages`、npm `~/.cache/npm`、uv `~/.cache/uv`、Go `~/go/pkg/mod` + `~/.cache/go-build`（`HOME=/home/runner`，作业间持久） |
| 容器 | Docker 与 compose 预装；runner 在 `docker` 组（免 sudo）；镜像加速口径见 `.github-private/ops/ci/inventory.md` |
| 升级 | 四机同步；单机升级禁止（job 轮转不可复现） |

## 9. 安全边界

| 面 | 规则 |
|---|---|
| 权限 | 顶层只给 `contents: read` + `id-token: write`；节点内不提升 |
| secrets | 只在 `r10-release`（`NUGET_*`）、`w10-docs-deploy`（`DOCS_SYNC_TOKEN`）、`m10-docs-merge`（`DOCS_MERGE_PAT`）做映射 |
| 代码规范工具 | 只读执行中央 `.github/actions/standards-contract@main`；不投递 secrets；action ref 与 reusable 引用同属供应链面 |
| fork PR | GitHub 原生不投递 secrets；同仓 PR 的 secrets 只在被映射节点可见 |
| 组织 secret | Free 计划对私有仓不投递，必须每仓各配一份（送达以运行期探针为准） |
| PAT | `DOCS_MERGE_PAT` = Contents RW + Pull requests RW，专用 machine 账号；禁用 `GITHUB_TOKEN` 做合并身份 |
| 发布 | r10 的 `if` 锁 `tag v*` push；tag 合法性已在 e10 前置完成 |

## 10. 变更规则

| 变更对象 | 规则 |
|---|---|
| `gate.yml` | 合并前必须 `workflow_dispatch` 冒烟（至少 PR + tag 两类事件）；本地先过 actionlint。单文件形态下语法错误波及全事件（含发布） |
| reusable | 先在 `ci-gate-lab` 以分支引用冒烟全部受影响路径，再提 PR；合并后**通过中央 reusable 执行**的仓无需改动即生效，完全自写的 v10 槽位不继承 |
| 模板与文档 | 本仓 `.github` 为规则正典仓：纯文档改动可直推 `main`（BRANCHING §1.5）；触碰 workflow 走 PR |
| 正典仓 main 保护 | classic protection：必须 PR + `规范自检 / standards` 必过；禁 force push/删除；管理员保留直推例外（BRANCHING §1.5）。组织级 rulesets 需 GitHub Team，Free 不可用 |
| 修订记录 | 由 git 历史承载；本规范不写变更日志、不嵌日期 |

## 附录 A 仓接入清单

1. `.github/workflows/gate.yml` 从 `workflow-templates/gate.yml` 实例化，工作流名保持 `Gate`。
2. 配 `e10` 的 `version_project` / `changelog_file`（不校验版本则留空）。
3. 选择 `v10` 形态：简单 .NET 仓零参数；多栈仓写 `stacks` 与各栈路径。**自写 v10 槽位不继承代码规范阶段**，优先让槽位转调中央 reusable。
4. 自建机作业：`runner: linux-h` + `toolchain_mode: preinstalled`；先确认机器已按 §8 基线装好。
5. 代码规范阶段：缺省 `advisory` 自动运行；切阻断加 `standards_mode: 'enforce'`，并补齐本栈配置与 `docs/rules/size-baseline.json`。
6. 需要长线：启用 `v40-heavy` 并给 `schedule`。
7. 需要发布/文档站：启用 `r10-release` / `w10-docs-deploy` 并配 secrets。
8. 删除旧入口文件（`ci.yml` / `policy.yml` / `release.yml` / `docs-deploy.yml`）。
9. `workflow_dispatch` 冒烟 PR 与 tag 两路径；`actionlint` 本地为零。
10. 启用 `e30-standards`（缺省接线，`v10` 与 `m10` 以其为前置）；规则正典仓用 `standards-selfcheck.yml` 自检。

## 附录 B 判例索引

失败模式与事故判例统一登记在 `.github-private/cases/ci-gate.md`（含传递 skip、reusable 输入面误接、rerun 快照、取消传播、迁移齐发压池等）。本规范只订正行为，不复制判例叙述。
