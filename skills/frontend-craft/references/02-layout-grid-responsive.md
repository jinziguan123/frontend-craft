# 02 · 布局骨架、栅格与响应式防崩指南（Layout, Grid & Responsive）

> 适用场景：页面结构搭建、容器体系、Bento/多栏网格、间距节奏、响应式断点、容器查询与极端视口/长文本防溢出。

---

## 一、容器与空间体系（Container & Spacing System）

布局是用户在读文字之前最先感受到的骨架。**禁止随手猜测 margin/padding**，统一使用语义化容器阶梯与 4px 基准间距：

### 1. 标准容器阶梯
| 容器角色 | 推荐最大宽度 | 典型用途 |
| :--- | :--- | :--- |
| `--container-prose` | `680px` ~ `720px`（约 `65ch` / 36–40 汉字） | 长文阅读、文档正文、文章导语、单栏表单 |
| `--container-narrow` | `960px` | 聚焦型产品介绍、设置页、登录/引导流 |
| `--container-main` | `1200px` ~ `1280px` | 通用官网、营销页、标准业务内容区 |
| `--container-wide` | `1440px`（或流体 `100%`） | 数据密集型 ToB 后台、宽表格、多栏看板 |

- **流式水平内边距**：`padding-inline: clamp(1rem, 4vw, 3rem);`（16px 到 48px 平滑过渡），确保窄屏不贴边、宽屏有呼吸。
- **4px 基准间距阶梯**：`4 / 8 / 12 / 16 / 20 / 24 / 32 / 40 / 48 / 64 / 80 / 96 / 128px`。用 4px 阶梯而非纯 8px，因为 12px / 20px 是紧凑界面最常用的过渡档位。

### 2. 亲密性法则：先留白，次底色，最后分割线
- **组间间距 ≥ 2× 组内间距**：例如卡片内部元素间距 `8px`，卡片与卡片间距至少 `16px`–`24px`；小节内部 `16px`，大区块之间 `64px`–`96px`。
- **标题的视觉归属**：标题上方的外边距必须**明显大于**下方外边距（例如 `margin-top: 2em; margin-bottom: 0.6em;`），让标题紧紧“吸附”在它所领衔的内容上，而不是悬浮在两段之间。
- **先用 `gap`，少用子元素 `margin`**：兄弟元素间距统一交给父容器的 Flex/Grid `gap`，避免最后一个元素多余外边距和折叠陷阱。
- **共享对齐边线（Shared Alignment Edges）**：整页严格收束到极少数垂直对齐基准线；每深一层嵌套只退进 1 个标准间距步长（如 `16px`），避免东歪西扭。

---

## 二、现代布局模式选型

### 1. 什么时候不用卡片网格？
- 如果每项内容只有「标题 + 简短说明」，优先使用**清晰的排版列表、双栏图文清单或轻量细线表格**，而不是千篇一律套上圆角阴影盒子。
- **严禁卡片套卡片**（Nested Cards）：若外层已是带边框/阴影的卡片，内部子分组用留白、浅底色块（surface tint）或极细分割线区分。

### 2. Bento Grid（便当盒布局）的正确打开方式
- 适用于功能总览、产品亮点与数据概览；**灵魂在于面积与权重差异**，而非均等方块。
- 常见 12 栏配比：主视觉项占 `span 7` 或 `span 8`，次要项占 `span 5` 或 `span 4`，下一行反向交错（`span 4 + span 8`），手机端平滑塌缩为单列。
- 保证同类格子的内边距与圆角完全统一，内部不要塞满 5 种不同风格的组件。

### 3. 视觉顺序必须等于 DOM 顺序
- 重要内容位于顶部和起始侧（Leading Edge）；同一行内，**识别主体在左/前，元数据与操作按钮在右/后**。
- **禁止**用 CSS `order`、`flex-direction: row-reverse` 或跨格 Grid 定位把视觉顺序与 DOM 顺序拧反——否则键盘 Tab 焦点和读屏器会乱跳。

### 4. 一屏只设一个主行动（One Primary Action）
- 一个视图只给 **1 个主按钮**（填充强调色）；次要操作超过 3 个时收纳进「更多（`...`）」菜单。
- **隐藏内容必须有视觉线索**：横向滚动条让下一项露出 `16–32px` 边缘（Peek），折叠内容配清晰展开控件，截断文本提供 Tooltip（且支持键盘聚焦）或详情展开路径。

---

## 三、响应式与容器查询准则

1. **断点由内容决定，而非背诵机型像素**：保持当前结构直到文本开始挤压、按钮开始换行或列宽过窄，再在该处折行/重构。
2. **复用组件优先用 `@container` 容器查询**：
   - 一个卡片/表单既可能放在 1200px 主区，也可能放在 320px 侧边栏，用 `@media` 会失效；在父容器声明 `container-type: inline-size`，让组件随自身容器宽度自适应。
   - *陷阱提示*：不要给没有明确宽度的 `inline-block`、绝对定位元素或 shrink-to-fit Flex 项设 `container-type: inline-size`，否则尺寸会塌缩为 `0`。
3. **满出血与安全区（Content Bleeds, Controls Float）**：
   - 背景与大图可延伸至视口边缘；所有正文与交互控件必须停留在布局安全边距内。
   - *仅 `Responsive Web` / `Mobile H5`*：使用 `env(safe-area-inset-*)` 前，`<meta name="viewport">` **必须**包含 `viewport-fit=cover`，否则安全区变量永远解析为 `0`。
4. **吸顶导航与锚点避让**：
   - 只要页面有 `position: sticky` 或 `fixed` 顶栏，就必须在滚动容器（如 `html`）上设置 `scroll-padding-block-start: calc(var(--header-height) + 1rem);`，防止锚点跳转和键盘 Tab 聚焦时目标被顶栏遮挡。
5. **逻辑属性（Logical Properties）**：
   - 方向相关的间距与对齐优先写 `margin-inline`、`padding-inline`、`padding-block`、`inset-inline-start`、`text-align: start`，天然兼容国际化与 RTL 镜像。

---

## 四、高频 CSS 布局防崩对照表（必查）

以下 10 条是 AI 生成前端最常出现的真实布局 Bug，写完立即对照排查：

| 常见坑（Detection Pattern） | 正确修法（Fix） | 原因 |
| :--- | :--- | :--- |
| `grid-template-columns: 240px 1fr` 放长文本或宽表格 | `grid-template-columns: 240px minmax(0, 1fr)` | `1fr` 默认最小宽为 `auto`，会被长 URL/表格撑破视口 |
| Flex 子项里有 `truncate` / `text-overflow: ellipsis` 却不生效 | 在该 Flex 子项上加 `min-width: 0` | Flex 子项默认 `min-width: auto`，不设 `0` 无法收缩触发省略号 |
| Flex 行内的头像、圆形徽章、`<svg>` 图标被长文本挤扁成椭圆 | 在图标/头像（或其直接 Flex 包裹层）加 `flex-shrink: 0` | Flex 默认 `flex-shrink: 1` |
| 全宽容器写 `width: 100vw` | 改为 `width: 100%` | 桌面端有经典滚动条时，`100vw` 包含滚动条宽度，必定触发横向滚动条 |
| 移动端全屏容器写 `height: 100vh`（仅 `Responsive / Mobile H5`） | 改为 `min-height: 100dvh`（或 `height: 100dvh`）；纯桌面 Web 用 `100vh` 无碍 | `100vh` 在手机浏览器地址栏展开时会把底部按钮顶出屏幕外 |
| 文本容器写死 `height: 48px` 或 `width: 120px` | 改为 `min-height` / `max-width`，允许自然折行 | 字号放大（200% zoom）或翻译变长（英文/德文）时文字会直接裁切重叠 |
| 用 `overflow-x: hidden` 贴在 `body` 上遮盖横向溢出 | 删掉它，找到真正撑破宽度的元素修复约束 | 掩盖问题且会破坏内部 `position: sticky` 吸顶行为 |
| 滚动弹窗/抽屉没锁滚透 | 给内部滚动容器加 `overscroll-behavior: contain` | 滑到底部时会连带把底层页面一起滚走 |
| 无边框文字/图标按钮挤在一起 | 有边框/填充控件间距 ≥ `12px`，无边框文字/图标控件可视间距 ≥ `24px` | 防止触控误点且保持清晰分组 |
| 长数字、长 URL、连续英文单词撑破卡片 | 在容器加 `overflow-wrap: break-word`（Tailwind `break-words`）+ `min-width: 0` | 防止无空格长字符串撕裂移动端布局 |
