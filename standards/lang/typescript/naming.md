# TypeScript / Web 命名规范

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：Web 工程 owner｜**适用**：TypeScript、JavaScript、Vue 与 Node 工程
> **关联**：`../../core/coding.md`（CODE-004/009）、`README.md`

## 1. 目的与范围

本册定 TS / JS / Vue 的大小写、词形与切分口径：文件与目录、类型、变量与函数、缩写、Vue 单文件组件、测试与契约面。
工具链、工程布局与 CI 命令见本包 [`README.md`](README.md)；跨语言意图命名与词汇基线见 `core/coding.md` CODE-004/009。

TS 没有强制的文件命名规则，`@typescript-eslint/naming-convention` 只约束标识符，文件名靠审查与目录清单保证；Vue 组件名同时受 ESLint 与运行时组件解析约束。

## 2. 规则索引

| 编号 | 级别 | 规则摘要 | 检查位置 |
|---|---|---|---|
| TS-401 | MUST | 文件名 kebab-case；组件 PascalCase；`index.ts` 只作 facade | 文件清单/审查 |
| TS-402 | MUST | 类型 PascalCase；禁 `I` 前缀；枚举优先 union | ESLint/审查 |
| TS-403 | MUST | 变量/函数 camelCase；布尔前缀；私有 `#` 字段 | ESLint/审查 |
| TS-404 | MUST | 类型中缩写全大写、变量中 camel；同仓不并存 | 命名扫描/审查 |
| TS-405 | MUST | Vue 组件多词 Pascal；props/emit/slot 词形 | 组件清单/审查 |
| TS-406 | MUST | `*.test.ts`；`describe` 单元、`it` 行为条件 | 测试名扫描 |
| TS-407 | MUST | 显式导出；环境变量/配置/CSS/i18n 词形 | 导出面审查 |
| TS-408 | MUST | 裸数值单位入名；金额最小单位带币种；时间 `At` | 字段审查 |

## 3. 规则

### TS-401 文件与目录

- **级别**：MUST
- **规则**：源文件名 kebab-case，多个词用连字符分隔（`ask-quota.ts`、`quota-policy.ts`），禁止 camelCase、PascalCase（组件例外）与无分隔多词；目录名 kebab-case；Vue 单文件组件用 PascalCase 且文件名与组件名一致（`AskQuotaPanel.vue`）；组合式函数 `useAskQuota.ts`；测试文件 `<name>.test.ts`；`index.ts` 只作目录公开 facade，禁止在其中堆实现。
- **理由**：文件名是导入路径与大小写敏感文件系统的共同契约；kebab-case 在 Linux 与 macOS 上都不会产生大小写歧义。
- **检查**：文件清单与命名正则；导入图；审查。
- **例外**：`README.md`、配置文件名按工具约定（`vite.config.ts`、`eslint.config.js`）。
- **判例**：仓 `docs/cases/` 索引。

### TS-402 类型与接口

- **级别**：MUST
- **规则**：类型别名、接口、类、枚举用 PascalCase；禁止 `I` 前缀与 `Interface` / `Type` 后缀；类型参数用 `T`，多参数用 `K` / `V` 或带约束语义的名；枚举优先用字面量联合类型，必须用 `enum` 时成员 PascalCase 且枚举名单数；禁止用 `Data` / `Info` / `Model` 泛化类型名掩盖职责。
- **理由**：TS 的结构化类型不需要 `I` 前缀区分接口与实现；`Data` 类命名会让类型系统失去表达能力。
- **检查**：`@typescript-eslint/naming-convention`（启用时）；类型清单；审查。
- **例外**：与外部 `.d.ts` 声明对齐时保留原名。
- **判例**：仓 `docs/cases/` 索引。

### TS-403 变量与函数

- **级别**：MUST
- **规则**：变量、参数、函数与方法 camelCase；函数以动词或动词短语开头；返回布尔用 `is` / `has` / `can` / `should` 前缀；模块级共享常量 UPPER_SNAKE（`DEFAULT_TIMEOUT_MS`），局部 `const` 用 camelCase；类私有字段用 `#field`；禁止 `data` / `info` / `temp` / `handle` / `res` 单独作名；禁止拼音与中英混写。
- **理由**：camelCase 是 JS 生态唯一通用词形；`#` 私有字段是运行时真私有，命名前缀只是约定。
- **检查**：`@typescript-eslint/naming-convention`；审查。
- **例外**：事件回调参数按第三方库签名。
- **判例**：仓 `docs/cases/` 索引。

### TS-404 缩写与大小写

- **级别**：MUST
- **规则**：类型名中的缩写全大写（`HTTPClient`、`URL`、`JSONCodec`、`UserID`）；变量、属性与函数中的缩写按 camelCase（`userId`、`url`、`httpClient`）；同一仓禁止 `userId` 与 `userID`、`Url` 与 `URL` 两种写法并存。
- **理由**：类型与值使用不同的缩写词形，能在调用点区分"这是类型"与"这是数据"；混写会让检索与重命名漏改。
- **检查**：命名扫描；审查。
- **例外**：外部 API 字段按对方契约，在映射层显式转换。
- **判例**：仓 `docs/cases/` 索引。

### TS-405 Vue 组件与模板

- **级别**：MUST
- **规则**：组件名用多词 PascalCase，禁止单词组件名（与 HTML 元素冲突）；组件文件名与组件名一致；props 在脚本中 camelCase 声明，模板中使用 kebab-case；自定义事件用 kebab-case（`update:modelValue` 等 Vue 内置模式除外）；slot 名 kebab-case；Pinia store 用 `use<Domain>Store`；路由页面文件 `index.vue` 只用于路由入口，可复用组件放 `components/`。
- **理由**：Vue 模板编译器按 kebab-case 解析 props 与事件；单词组件名会被当作原生标签。
- **检查**：组件清单；ESLint `vue/component-name-in-template-casing` 等规则（启用时）；审查。
- **例外**：第三方组件包装保留其对外名。
- **判例**：仓 `docs/cases/` 索引。

### TS-406 测试命名

- **级别**：MUST
- **规则**：测试文件 `<name>.test.ts`，与被测文件同目录或集中于 `tests/`，同一仓只选一种并写入 `docs/rules/testing.md`；`describe('<被测单元>')` 用名词，`it('<行为> when <条件>')` 用行为短语；测试工厂 `make<X>`；端到端测试放 `e2e/`，不进单元门；禁止 `test1`、`works` 这类无名用例。
- **理由**：`describe` / `it` 的名字直接进入失败报告与测试过滤，是测试的公开说明。
- **检查**：测试名扫描；审查。
- **例外**：快照测试的用例名按被测组件名。
- **判例**：仓 `docs/cases/` 索引。

### TS-407 导出与契约面命名

- **级别**：MUST
- **规则**：包入口显式列出导出，禁止 `export *` 泛滥；环境变量按构建器前缀（`VITE_`、`NEXT_PUBLIC_`）并 UPPER_SNAKE；配置对象键 camelCase；CSS 变量与类名 kebab-case；i18n key 点分小写；内部 JSON 字段 camelCase，外部 API 字段按对方契约并在适配层映射；公开导出改名按 CODE-009 的契约变更处理。
- **理由**：`export *` 会把内部符号变成事实公开面，后续重构即破坏；环境变量前缀决定构建期注入与泄露边界。
- **检查**：导出面清单；环境变量清单；审查。
- **例外**：类型声明文件按外部包契约。
- **判例**：仓 `docs/cases/` 索引。

### TS-408 单位、时间与金额

- **级别**：MUST
- **规则**：裸数值必须单位入名（`timeoutMs`、`sizeBytes`、`retryCount`）；时间点字段以 `At` 结尾，并在类型上区分 `Date` 与 ISO 字符串（`createdAt` 为 `Date`，`createdAtIso` 为字符串）；周期用 `intervalMs`；金额用整数最小单位并带币种（`amountCentsUsd`）或专用十进制库，禁止 `number` 浮点直接表示金额；比例与百分比区分命名（`ratio` / `pct`）。
- **理由**：JS 的 `number` 没有单位与精度语义，只能靠名字承载；浮点金额在累加与序列化时会静默失真。
- **检查**：字段类型与名称对照；审查。
- **例外**：图表库要求的百分比数值在边界处转换并注释。
- **判例**：仓 `docs/cases/` 索引。

## 4. 审查核对清单

- [ ] TS-401 文件 kebab、组件 Pascal、`index.ts` 只作 facade？
- [ ] TS-402 类型 Pascal、无 `I`/`Interface` 后缀、枚举单数？
- [ ] TS-403 变量 camel、布尔前缀、`#` 私有、无泛名？
- [ ] TS-404 类型缩写全大写、变量缩写 camel、无并存写法？
- [ ] TS-405 组件多词、props/emit/slot 词形正确？
- [ ] TS-406 测试文件与 `describe`/`it` 命名、目录策略统一？
- [ ] TS-407 显式导出、环境变量前缀、配置/CSS/i18n 词形？
- [ ] TS-408 单位入名、金额最小单位、时间 `At`？

## 5. 关联与边界

工具链、工程布局与命令矩阵见 [`README.md`](README.md)；跨语言命名基线见 `../../core/coding.md` CODE-009。
