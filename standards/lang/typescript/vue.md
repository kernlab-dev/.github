# Vue 组件规范

> **文档类型**：规范（语言包）｜**状态**：生效｜**所有者**：Web 工程 owner｜**适用**：Vue 3 单文件组件与前端工程
> **关联**：`naming.md`（TS-405）、`coding.md`（TS-101）、`README.md`、`../../core/coding.md`、`../../core/architecture.md`

## 1. 目的与范围

本册约束 Vue 单文件组件的**职责分离与边界**：SFC 形态、script 逻辑、template 展示、style 隔离、组件分层、props/emits 契约、状态与副作用、测试。
模板/脚本/样式写在同一个 `.vue` 文件是 SFC 的默认形态，本册不禁止；禁止的是把业务逻辑、数据转换与全局样式混进组件。

命名（组件名、props/emit 词形）见 `naming.md` TS-405；体量阈值见 `coding.md` TS-101；跨语言结构原则见 `../../core/architecture.md` 与 `../../core/coding.md`。

## 2. 规则索引

| 编号 | 级别 | 规则摘要 | 检查位置 |
|---|---|---|---|
| TS-301 | MUST | SFC 形态与块顺序；一个文件一个组件；禁 Options API/mixins | SFC lint/审查 |
| TS-302 | MUST | script 只做视图胶水；业务规则与 API 调用外移 | 代码审查/AST |
| TS-303 | MUST | template 只做展示；复杂表达式与分支外移 | 审查 |
| TS-304 | MUST | 样式默认 scoped；全局样式集中；禁 `!important` 与魔法值 | stylelint/审查 |
| TS-305 | MUST | views 容器 / components 展示；展示组件不发请求不碰 store | import 图/审查 |
| TS-306 | MUST | props/emits/model 类型契约；props 只读 | vue-tsc/审查 |
| TS-307 | MUST | 本地状态与跨组件状态分层；watch 只做副作用并可清理 | 审查/测试 |
| TS-308 | MUST | 组件测试按行为断言；审查覆盖三块职责 | 测试/审查 |

## 3. 规则

### TS-301 SFC 形态与块顺序

- **级别**：MUST
- **规则**：新代码使用 `<script setup lang="ts">`，块顺序固定为 `script` → `template` → `style`；一个 `.vue` 文件只放一个组件，禁止同文件定义多个组件。禁止 Options API 与 `mixins`（存量按新代码生效策略，触碰时迁移）；组合逻辑用 composable。需要额外命名导出时允许第二个普通 `<script>` 块，只导出类型或常量，不放逻辑。
- **理由**：SFC 是编译单元，形态统一才能被 lint 与审查机械识别；mixins 的隐式合并会让来源不可追踪。
- **检查**：ESLint Vue 规则；SFC 结构审查。
- **例外**：`<script>` 与 `<script setup>` 共存仅限类型/常量导出，且两块的导出面必须一致可读。
- **判例**：仓 `docs/cases/` 索引。

### TS-302 script 只做视图胶水

- **级别**：MUST
- **规则**：`<script setup>` 只允许承载 props/emits/model、本地 UI 状态、computed 派生、生命周期、调用 composable/store 与事件转发。业务规则、输入校验、数据转换、金额/时间计算必须移到 `composables/`、`domain/` 或 `utils/`；API 调用统一经 `api/` 模块或 composable，组件内不得直接创建 HTTP/gRPC 客户端。达到以下任一阈值必须抽 composable 或在 PR 写明不抽理由：本地 `ref`/`reactive` 超过 7 个、`watch` 超过 3 个、同一处理函数内顺序副作用超过 3 步。禁止在组件内定义可复用纯函数。
- **理由**：组件的改变理由是"界面如何呈现"，业务规则与取数逻辑混入后，测试只能挂载组件才能验证。
- **检查**：script 结构审查；composable 提取点；API 客户端引用扫描。
- **例外**：仓登记的页面级容器组件可做数据编排，但取数实现仍留在 `api/` 或 composable。
- **判例**：仓 `docs/cases/` 索引。

### TS-303 template 只做展示

- **级别**：MUST
- **规则**：模板只做展示与事件绑定，禁止在模板内做数据转换、格式化或业务判断。复杂表达式（超过 3 个操作符、嵌套三元、链式方法调用）必须移到 `computed`；事件处理器只写方法引用，禁止多语句内联。`v-if`/`v-else-if` 分支超过 4 个或嵌套超过 3 层必须拆子组件或用状态到组件的映射；列表渲染必须有稳定 `:key`，禁止用数组下标（静态不变列表除外）；props 超过 7 个必须拆分组件或改用 `v-model` + 插槽组合。
- **理由**：模板里的表达式无法单测、无法复用，复杂分支会让一次改动牵动整个页面。
- **检查**：模板审查；ESLint Vue 规则（启用时）。
- **例外**：纯展示的格式化（如固定单位后缀）可在模板内完成，涉及规则判断的一律外移。
- **判例**：仓 `docs/cases/` 索引。

### TS-304 样式隔离与组织

- **级别**：MUST
- **规则**：组件样式默认 `<style scoped>`；全局样式只允许放在 `styles/`（tokens、reset、布局基类），组件内禁止 `html`/`body`/`:root`/`*` 等全局选择器。禁止 `!important`，覆盖第三方组件时必须在注释写明来源并限定选择器；`:deep()` 只用于穿透第三方组件，且必须带父级限定。颜色、间距、字号、圆角必须走设计令牌（CSS 变量），禁止魔法值；动态样式通过 `:style` 绑定 CSS 变量，不拼字符串。选择器嵌套不超过 3 层，禁止裸元素选择器；单组件样式超过 150 行时抽到同目录 `.css` 并用 `<style scoped src>` 或 CSS Modules 引入。CSS 方案（scoped CSS / CSS Modules / 原子化）仓内统一，禁止混用。
- **理由**：SFC 的 scoped 只解决"不污染出去"，解决不了组件内部选择器过深与魔法值扩散；全局样式一旦进组件，主题与覆盖关系不可控。
- **检查**：stylelint 或 ESLint Vue 样式规则；令牌扫描；审查。
- **例外**：第三方组件库的深度覆盖集中放 `styles/overrides/`，需登记来源与升级影响。
- **判例**：仓 `docs/cases/` 索引。

### TS-305 组件分层与边界

- **级别**：MUST
- **规则**：`views/`（或仓登记的 `pages/`）放页面容器，负责路由参数、数据编排与页面级布局；`components/` 放可复用展示组件，只接收 props、发出 emits，不直接请求数据、不依赖 store 与 router（仓登记的容器组件除外）。同一展示需求第二次出现时必须抽公共组件，不提前为"可能复用"抽象；禁止跨页面直接 import 另一个页面的组件，公共组件上移到 `components/`。组件通信保持 props 向下、emits 向上；`provide/inject` 只用于主题、配置与表单上下文，不用于传业务数据。单文件组件超过 TS-101 软阈值时按区块拆子组件，不以拆文件代替拆职责。
- **理由**：页面与展示组件混层后，任何数据源变更都会波及所有组件；跨页 import 会把路由结构固化成依赖。
- **检查**：目录结构与 import 图；props/emits 面；审查。
- **例外**：路由页面必须作为入口时保留在 `views/`，其内部仍按本规则拆展示组件。
- **判例**：仓 `docs/cases/` 索引。

### TS-306 props、emits 与 model 契约

- **级别**：MUST
- **规则**：props 用 `defineProps<Props>()` 类型声明，默认值用 `withDefaults`，禁止 `any` 与运行时对象声明并存两套；布尔 prop 用 `is`/`has`/`can` 前缀；props 只读，禁止在子组件内修改，需要双向绑定用 `defineModel<T>()` 或 emit。emits 用 `defineEmits<{ event: [payload] }>()` 声明载荷类型；事件名 kebab-case；插槽用 `defineSlots` 显式类型。props/emits/slots 属组件对外契约，改名按 `../../core/coding.md` CODE-009 处理；命名词形按 `naming.md` TS-405。
- **理由**：Vue 的运行时 props 校验不进入类型系统，缺类型声明时契约只在文档里；props 被直接修改会让数据流方向不可追踪。
- **检查**：`vue-tsc`；ESLint `vue/require-typed-*`（启用时）；审查。
- **例外**：第三方组件包装层可按对方 props 原样透传，需注释来源。
- **判例**：仓 `docs/cases/` 索引。

### TS-307 状态与副作用

- **级别**：MUST
- **规则**：只在组件内使用的 UI 状态留在组件；跨组件、跨页面共享的状态才进 store；服务端数据经 `api/` 与请求缓存层获取，禁止在组件内手写轮询或缓存。`watch` 只用于副作用，派生数据一律用 `computed`；`watch` 必须用 `onCleanup` 清理订阅与定时器，禁止 watch 链（A 改 B、B 改 C）。异步请求必须处理 loading / error / empty 三态；组件卸载后不得继续写状态，用 `AbortController` 或卸载标记收口。禁止在组件顶层直接发请求（SSR 兼容）。
- **理由**：watch 链与卸载后写状态是前端最难复现的两类缺陷；状态放错层会让组件无法独立测试。
- **检查**：watch 使用点；请求三态；卸载清理；审查。
- **例外**：一次性页面初始化可在 `onMounted` 触发，但仍经数据层；SSR 框架提供的 `useAsyncData` / `useFetch` 等数据层原语不视为组件顶层直连请求。
- **判例**：仓 `docs/cases/` 索引。

### TS-308 组件测试与审查

- **级别**：MUST
- **规则**：组件测试按行为断言（渲染结果、用户交互、emit 载荷、插槽输出），不测内部实现与私有状态；API 在 `api/` 层 mock，不在组件内打桩；快照测试只用于稳定的纯展示组件，且必须与交互测试并存。审查必须覆盖：三块职责是否分离、业务逻辑是否外移、模板表达式与分支复杂度、样式是否 scoped 与走令牌、props/emits 契约是否完整、组件体量与拆分是否合规。
- **理由**：按内部实现写的测试会在重构时全部失效，反而阻止拆分；审查不列固定项就会只看页面能不能跑。
- **检查**：Vitest 组件测试；审查清单。
- **例外**：纯静态展示组件可用快照替代交互测试，需在仓 `docs/rules/testing.md` 登记。
- **判例**：仓 `docs/cases/` 索引。

## 4. 审查核对清单

- [ ] TS-301 SFC 形态与块顺序正确、单文件单组件、无 Options API/mixins？
- [ ] TS-302 script 无业务规则与直连 API、达到阈值已抽 composable？
- [ ] TS-303 模板无复杂表达式、分支与 props 数量受控、key 稳定？
- [ ] TS-304 样式 scoped、无全局选择器/`!important`/魔法值、方案统一？
- [ ] TS-305 views/components 分层正确、展示组件不发请求不碰 store？
- [ ] TS-306 props/emits/model 类型完整、props 只读、契约变更已登记？
- [ ] TS-307 状态分层正确、watch 可清理、异步三态与卸载收口？
- [ ] TS-308 组件测试按行为断言、审查覆盖三块职责？

## 5. 关联与边界

命名见 [`naming.md`](naming.md) TS-405；体量与复杂度见 [`coding.md`](coding.md) TS-101；工具链与命令矩阵见 [`README.md`](README.md)；跨语言结构原则见 `../../core/architecture.md`。
