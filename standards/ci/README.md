# 代码规范机械检测（CI）

> **文档类型**：规范（L3 契约）｜**状态**：生效｜**所有者**：工程规范 owner
> **适用**：接入组织 `gate.yml` 的仓库（v10-ci 内嵌 standards 阶段）
> **正典规则**：`standards/core/` 与 `standards/lang/<lang>/`；本文件只定义 CI 检测契约与仓库侧数据格式

## 1. 定位

代码规范检查在 **v10-ci 节点内**执行，不新增节点、不要求仓库自己写检查逻辑。仓库只提供三类数据：

| 仓库提供 | 位置 | 说明 |
|---|---|---|
| 规范配置 | `pyproject.toml` / `eslint.config.*` / `.editorconfig` / `.golangci.yml` | CI 做**契约校验**，不覆盖仓库配置 |
| 体量基线 | `docs/rules/size-baseline.json` | 只降不升；不存在 = 零基线 |
| 模式与豁免 | `gate.yml` 的 `standards_mode`；路径/生成物豁免在脚本内置 | 生成物、迁移、快照、vendored、数据表默认豁免 |

检查逻辑与规则值单源在 `standards/tools/ci-standards.py` 与各语言册，仓库不复制脚本。

### 1.1 仓库接入

| 情形 | 要做的事 |
|---|---|
| 已接 `gate.yml`，v10 指向中央 `reusable-v10-ci.yml@main` | **无需改 CI**；下一轮代码 PR 自动执行 standards 阶段（缺省 `advisory`） |
| 本地 v10 槽位，内部转调中央 reusable | 继承；按槽位传入的 `stacks` / 路径执行，无需改 CI |
| 本地 v10 槽位完全自写（不经中央 reusable） | 不继承；在槽位 build 后直接 `uses: kernlab-dev/.github/.github/actions/{standards-contract,node-standards,python-standards,go-standards,dotnet-standards}@main` |
| 仍用旧 reusable（`reusable-ci` 等 main 线） | 不继承；等 `dev → main` 统一后迁移 |
| 要阻断违规 | 在 v10 的 `with:` 加 `standards_mode: 'enforce'`；可同时指定 `standards_baseline` |
| 纯文档 PR（`docs/* → dev`） | v10 不激活，standards 阶段不执行（快车道） |

接入前自检：

1. 本栈配置齐全（见 §4 契约）；
2. 工具在仓库依赖里（Node 的 `prettier` / `eslint` / `typescript`；Python 的 `ruff` / `mypy`；Go 的 `golangci-lint` 由 runner 预装）；
3. 存量超软阈值文件已登记 `docs/rules/size-baseline.json`。

缺第 1/2 项时，`advisory` 只报 notice/warning，**不等于规则已生效**；`enforce` 下缺配置直接红，CI 不会替仓库生成配置。

## 2. 执行顺序

1. **所有栈之前**：运行 `standards-contract` composite action → 契约校验 + 体量度量（action 包内调用脚本，无二次 checkout）。
2. **每栈内部**：安装/还原 → 构建 → 规范门 → 测试；跨栈顺序仍为 `node → python → go → dotnet`。
   - Node：install → build → `prettier` / `eslint` / `tsc` → test（Vue/React 前端同样走 Node 栈）
   - Python：同步依赖 → `python-standards`（format/lint/type）→ test
   - Go：build → vet → `gofmt` / `golangci-lint` → test
   - .NET：build → `dotnet format --verify-no-changes` → test
3. `enforce` 下规范门失败会阻断该栈测试；`advisory` 只报告并继续执行测试。

脚本单源：v10 各步在 `.github/actions/v10-step/scripts/`，四个规范门在各自 action 的 `scripts/`（`.sh` / `.py` 混用按扩展名）。reusable 不再为取脚本二次 checkout，也不在 YAML 内保留长 `run:`。

## 3. 模式

| `standards_mode` | 行为 | 退出码 |
|---|---|---|
| `off` | 不 checkout、不执行任何规范步骤 | 0 |
| `advisory` | 全部错误降级为 warning，只报告 | 0 |
| `enforce` | 契约缺失、工具缺失、度量违规、基线增长均失败 | 1 |

**不得假绿**：advisory 下缺工具/缺配置输出 `::notice` 或 `::warning`，不静默跳过；enforce 下直接红。

首期默认 `advisory`；新仓可直接 `enforce`。存量仓登记基线后再切默认值。

## 4. 配置契约

| 栈 | 必须存在（enforce=红） | 推荐项（warning） |
|---|---|---|
| C# | `.editorconfig` 且含 `dotnet_naming_rule` | `Directory.Build.props` 的 `TreatWarningsAsErrors`；`global.json`；CA1707/CA1709 显式启用 |
| Node/TS | `package.json`、`tsconfig.json`、ESLint 配置 | Prettier 配置；ESLint 中 `naming-convention` / `max-lines` / `complexity` |
| Python | `pyproject.toml`；ruff `select` 含 `N` 与 `C901`；`[tool.ruff.lint.mccabe].max-complexity ≤ 10` | ruff `PLR0912/0913/0915`；`[tool.mypy]` |
| Go | `go.mod`；`.golangci.yml` | `funlen`、`gocognit`、`nestif`；`revive` / `var-naming` |

契约校验只查"有没有配"，不覆盖规则值与例外；规则值归仓库，例外归仓库。

## 5. 体量度量

### 5.1 阈值（有效行）

| 扩展名 | 软阈值 | 硬上限 |
|---|---|---|
| `.cs` | 400 | 800 |
| `.go` | 500 | 1000 |
| `.py` | 400 | 800 |
| `.ts` / `.tsx` / `.js` / `.jsx` / `.mjs` / `.cjs` | 300 | 600 |
| `.vue` | 250 | 500 |

有效行 = 总行数 − 空行 − 纯注释行（`//`、`/* */`、`#`（仅 Python）、`<!-- -->`）。多行块注释按状态机跳过。

### 5.2 豁免

- 目录：`.git`、`.ci-standards`、`node_modules`、`obj`、`bin`、`dist`、`build`、`vendor`、`migrations`、`__snapshots__`、`fixtures`、`testdata`、`generated`；
- 文件：`.g.cs`、`.designer.cs`、`.pb.go`、`.d.ts`、`.min.js`、`*_test.go`；
- 头 5 行含 `Code generated` / `DO NOT EDIT` / `@generated` / `自动生成`。

豁免只覆盖生成物与数据，不覆盖手写逻辑。

### 5.3 基线

```json
{
  "version": 1,
  "files": {
    "src/KernLab.Foo/God.cs": 912
  }
}
```

语义：

- 只登记超过**软阈值**的文件；值为当前有效行；
- 当前值 > 基线 → 错误（只降不升）；
- 当前值 < 基线 → notice，可下调基线；
- 文件超硬上限但已登记基线且未增长 → warning（存量债务），不阻断；
- 基线条目对应文件不存在 → warning，需清理。

## 6. 本地运行

```bash
python3 standards/tools/ci-standards.py \
  --mode enforce --stacks dotnet,node,python,go \
  --baseline docs/rules/size-baseline.json
```

`--root` 指向仓库根；`--stacks` 为空表示全栈。退出码：0 通过、1 违规、2 参数或基线格式错误。

## 7. 机械化的边界

已机械化：格式、命名大小写与词形（工具支持范围内）、文件体量、函数复杂度与嵌套、参数个数、配置存在性、基线棘轮。

不机械化（审查强制）：职责宽度判定、上帝容器语义、Vue 中业务逻辑是否该外移、拆分方式是否合理、命名的意图与一词一义。CI 只提供代理指标，不代替审查。

## 8. 变更

改阈值、契约或豁免：先改对应语言册 → 改 `ci-standards.py` → 改本文件 → 跑 `standards-check` 与本地 `ci-standards.py` 验证。v10 为 `@main` 引用，合并即对**通过中央 v10 执行**（直接引用或槽位转调）的仓生效；完全自写的 v10 槽位不继承。先以 `advisory` 验证一轮再切 `enforce`。
