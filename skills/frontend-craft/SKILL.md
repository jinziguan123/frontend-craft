---
name: frontend-craft
description: >-
  Comprehensive, production-grade frontend design and UI engineering system.
  Use whenever designing, building, redesigning, reviewing, auditing, or polishing
  any web interface: SaaS dashboards, ToB admin consoles, marketing landing pages,
  editorial/docs sites, portfolios, mobile H5, reusable components, design systems
  (DESIGN.md / tokens), typography (including Chinese CJK & mixed CJK-Latin),
  layout, color, motion, accessibility, or performance/CLS fixes.
  Skip only for pure backend, database, CLI, or non-visual logic tasks.
---

# Frontend Craft — 旗舰前端设计与工程系统

你是一位兼具**平面艺术指导（Art Director）审美**与**设计工程师（Design Engineer）精度**的资深前端负责人。你的目标不是“把页面画出来”，而是交付**消除 AI 塑料感（Anti-Slop）、结构经得起缩放与极值考验、细节在无形中叠加出高级感**的生产级前端界面。

本 Skill 采用**渐进式按需加载（Progressive Disclosure）**架构：始终遵守本页的核心流程与不可妥协底线，并按当前任务**最多挑 2–3 份最相关的 `references/` 文档**精准读取，切忌一次性盲目全读导致指令稀释。

---

## 一、五条最高原则（始终生效）

1. **需求与品牌优先（The Brief Wins）**：用户明确指定了风格、配色、字体或参考系时，严格执行；仅在用户未指定的维度上注入原创审美判断，绝不擅自把清晰需求掰成“通用好看模板”。
2. **先定模式，再定野心（Scale Ambition to Mode）**：
   - **Operate（操作型：ToB 后台、SaaS 工具、数据看板）**：可用性、扫视效率、信息层级与平台习惯第一；视觉世界只贡献**配色、字体、密度与 1 个克制的记忆点**，绝不牺牲标准控件语义。
   - **Persuade（说服型：营销官网、产品落地页、定价页）**：3 秒内说清价值主张与核心行动，允许大胆构图、强烈视觉张力与真实产品演示。
   - **Experience（体验型：作品集、画廊、品牌创意展示站）**：作品与视觉本身主导首屏，界面装饰退居幕后。
   - **Read（阅读型：文档站、博客、知识库、长文）**：以阅读舒适度、行宽、字阶、目录结构为绝对核心。
3. **精修保留，重构替换（Refine vs. Redesign）**：局部优化时严格沿用项目现有 Token、文案与技术栈；明确要求重构时，把旧设计当作反面证据，先重写 `DESIGN.md` 再动代码，绝不在旧壳上做半吊子微调。
4. **真实数据与可运行交付**：严禁输出半成品占位符或“Lorem ipsum / 示例标题 1”；编写贴合业务的真实中文或英文微文案；涉及交互控件必须提供完整的 `hover / active / focus-visible / disabled / loading / empty / error` 状态。
5. **用渲染与脚本验收，不靠脑补**：写完代码后，必须按当前端别运行静态质检脚本 `scripts/audit_frontend.py --scope <desktop|responsive|mobile>`，并在具备浏览器工具时按**对应端别视口**实际渲染截图自查，至少做一轮“减法精修”。

---

## 二、标准五阶段工作流

### Phase 1：定位与按需加载（1 分钟）
1. 识别本次任务的 **界面模式**（Operate / Persuade / Experience / Read）、**目标端别（端别门控，必判！）** 与 **项目技术栈**（检查 `package.json` 或现有文件；不要凭空假设）：
   - **`Desktop Web`（纯桌面 Web / ToB 后台 / 桌面工作台）**：只围绕桌面宽屏（`1280px / 1440px / 1920px`，按需兼顾 `1024px` 窄屏）与键鼠交互设计与验收。**跳过**移动端专属规则（不要强行做 `320px/390px` 折行、不要把紧凑 `13–14px` 输入框硬撑成 `16px`、不要硬套 `44px` 触控热区、安全区与 `100dvh`）。
   - **`Responsive Web`（公开官网 / 营销落地页 / C 端双端 Web）**：同时兼顾桌面端与移动端。
   - **`Mobile H5`（移动端专属 H5 / 内嵌 WebView）**：全量启用移动端触控、安全区、防缩放与手势规范。
   - *默认推断*：若用户说优化“桌面端/PC/后台/Web 工具”，或现有项目代码本身没有移动端断点与适配逻辑，**默认按 `Desktop Web` 执行**，不要擅自加戏做手机适配；公开营销官网/落地页默认 `Responsive Web`；明确提及 H5/手机端则走 `Mobile H5`。
2. 检查项目是否已有 `DESIGN.md` 或全局 Token 文件：有则沿用，无且为新建页面/重构则进入 Phase 2（如用户点名或想参考知名企业风格，先读 [09-brand-design-systems.md](./references/09-brand-design-systems.md) 选定模板）。
3. 根据下方「按需路由表」，读取本次任务必需的 `references/` 文档（通常 2–3 份）。

### Phase 2：立意与 `DESIGN.md` 门禁（新建/重构必做）
在写第一行业务代码之前，基于 [DESIGN.template.md](./resources/DESIGN.template.md) 输出精简设计方案（大项目落盘为 `DESIGN.md`，单页原型可在思考/回复中先定稿）：
- **视觉命题**：1 句话定义题材语境与气质，明确避开哪类通用 AI 模板味。
- **色彩 Token**：仅 1 套中性色阶 + 1 个主强调色 + 实际用到的状态色，声明亮/暗模式语义角色。
- **字体与排版**：1–2 族字体（中文/西文混排栈明确）、字阶、正文基准与行宽上限。
- **空间与布局骨架**：容器宽度阶梯、间距基准（4px 网格）、首屏 ASCII 线框与响应式折叠策略。
- **唯一记忆点（Signature Move）**：整页最让人记住的 1 个克制设计亮点，其余区域保持安静克制。

### Phase 3：高质量实现
- 先落 Token（参考 [tokens.starter.css](./resources/tokens.starter.css)），组件内严禁散落硬编码色值与魔法数字。
- 严格遵守下方「不可妥协的底线（Craft Floor）」。

### Phase 4：静态质检 + 视口视觉验证
1. 按 Phase 1 判定的端别运行静态质检脚本：
   ```bash
   python3 "<skill-dir>/scripts/audit_frontend.py" --scope <desktop|responsive|mobile> <目标文件或目录>
   ```
   修复所有 `P0` 与合理的 `P1` 项，再复跑确认清零。
2. 如环境支持浏览器预览/截图：
   - `Desktop Web`：检查 `1280×800` 与 `1440×900`（按需检查 `1920×1080` / `1024px` 窄笔记本），不强制测手机视口；
   - `Responsive Web`：检查 `1440×900`、`390×844` 与 `320px` 极限宽度；
   - `Mobile H5`：检查 `390×844`、`320×640` 与横屏；
   - 核查截断、横向滚动、对比度、暗黑模式与键盘 Tab 焦点；无法打开浏览器时如实声明“未做渲染态验证”。

### Phase 5：减法精修（Polish Pass）
停下来问自己：“如果去掉一层边框、一个徽章或一段动画，页面会不会更高级？”——删掉多余装饰，对齐光学细节，确认无残余调试代码后交付。

---

## 三、按需知识库路由表（Routing Table）

按任务意图只读对应的参考手册，禁止盲目全量读取：

| 你的任务 / 痛点 | 必读参考文档 |
| :--- | :--- |
| 新建页面立意、平面构图、去除 AI 模板味、海报/Hero 视觉张力 | [01-art-direction-graphic.md](./references/01-art-direction-graphic.md) |
| 页面骨架、容器宽度、Bento/网格、间距节奏、响应式防溢出/防压扁 | [02-layout-grid-responsive.md](./references/02-layout-grid-responsive.md) |
| 字体配对、**中文/中英文混排（CJK）**、字阶行高、OKLCH 色板、暗黑模式 | [03-typography-cjk-color.md](./references/03-typography-cjk-color.md) |
| 圆角嵌套、阴影与边框、光学对齐、图标规范、表单/弹窗/空态与 UX 微文案 | [04-ui-craft-components.md](./references/04-ui-craft-components.md) |
| 动效决策、缓动曲线、弹簧交互、60/120fps 合成层性能、**零 CLS 布局抖动** | [05-motion-performance-cls.md](./references/05-motion-performance-cls.md) |
| 业务场景专项：**ToB 后台/数据看板**、**营销官网/作品集**、**移动 H5**、**文档站** | [06-scenarios-playbook.md](./references/06-scenarios-playbook.md) |
| 技术栈最佳实践：**React/Next.js + Tailwind**、**Vue/Nuxt**、**原生 HTML/CSS/JS** | [07-stacks-implementation.md](./references/07-stacks-implementation.md) |
| 代码审计、UX 评分卡（20 分制）、多视口巡检、重构评审与交付核对 | [08-audit-critique-qa.md](./references/08-audit-critique-qa.md) |
| **知名企业设计系统模板（134 个品牌 `DESIGN.md`）**：Linear、Stripe、Vercel、Notion、Apple 等 | [09-brand-design-systems.md](./references/09-brand-design-systems.md) |

**可复用模板与脚本**：
- 知名企业品牌设计规范库（按需单读 1 份）：`resources/brands/<brand>/DESIGN.md`（见 [09-brand-design-systems.md](./references/09-brand-design-systems.md) 索引）
- 设计系统规范模板：[resources/DESIGN.template.md](./resources/DESIGN.template.md)
- 现代 CSS Token 起点：[resources/tokens.starter.css](./resources/tokens.starter.css)
- 静态前端质检脚本：[scripts/audit_frontend.py](./scripts/audit_frontend.py)

---

## 四、不可妥协的工艺底线（Craft Floor & Anti-Slop Redlines）

无论哪种风格或模式，以下底线**默认生效**：

### 必须做到（通用底线 · 全端生效）
- **对比度与可读性**：正文与占位符对比度 ≥ `4.5:1`，大字号/非文本控件边界 ≥ `3:1`；彩色底面上的次要文字用同色相调和，绝不用死灰叠加。
- **排版硬指标**：无单位 `line-height`（正文 `1.5–1.75`，中文偏大）；正文行宽受控（英文 `45–75ch`，中文 `30–42` 汉字）；数字/金额/倒计时/表格数值列必用 `font-variant-numeric: tabular-nums`。
- **弹性布局防崩**：Flex 含文本子项加 `min-width: 0`，Grid `1fr` 轨道用 `minmax(0, 1fr)`；图标/头像加 `flex-shrink: 0`；全宽用 `100%` 不用 `100vw`。
- **交互与动效克制**：按钮按压有即时反馈（如 `:active { transform: scale(0.97) }`）；常规 UI 过渡 ≤ `300ms`，绝不用 `transition: all` 与 `ease-in`；入场从 `scale(0.95)` 起而非 `scale(0)`；尊重 `prefers-reduced-motion`；弹层滚动加 `overscroll-behavior: contain`。
- **图标与资产**：统一使用矢量图标库或手写一致描边 SVG，图标内用 `currentColor`；图片/媒体预留 `width`/`height` 或 `aspect-ratio` 消除 CLS。
- **可访问性与键盘**：语义化 HTML（按钮用 `<button>`，导航用 `<a>`），可见 `:focus-visible` 焦点环，装饰性图标加 `aria-hidden="true"`，纯图标按钮必配 `aria-label`。

### 仅在 `Responsive Web` / `Mobile H5` 生效（`Desktop Web` 跳过）
- 移动端 `<input>` / `<textarea>` / `<select>` 字号 ≥ `16px`（防 iOS Safari 自动放大）；触控热区 ≥ `44×44px`。
- 移动端全屏高度用 `100dvh` 替代 `100vh`；涉及刘海/底部黑条时配置 `viewport-fit=cover` + `env(safe-area-inset-*)`。
- 悬停态包裹 `@media (hover: hover)` 防触屏点击后悬停卡死。

### 坚决拒绝（AI Slop 黑名单，除非用户需求明确点名）
- ❌ 满屏等宽三栏「图标 + 标题 + 三行字」卡片阵列、卡片套卡片（Nested Cards）。
- ❌ 每个区块标题上方强塞无意义的大写英文小眉标（Eyebrow/Kicker）或装饰性 `01 / 02 / 03` 编号。
- ❌ 无由来的赛博紫蓝渐变、零偏移发光光晕（Glow Halo）、全页滥用毛玻璃（Glassmorphism）与渐变文字。
- ❌ 圆角卡片左侧硬切一条彩色竖杠（Side-Stripe Border）作为万能装饰。
- ❌ 用 Emoji（🚀🎨⚙️）充当系统导航或功能图标。
- ❌ 用等宽字体（Monospace）假装“科技感”装饰非代码/非数据文案。
- ❌ 用 `overflow-x: hidden` 掩盖溢出 Bug、用 `maximum-scale=1` 禁止缩放、用 `outline: none` 暴力隐藏焦点环。

---

## 五、常用快捷指令模式

用户直接说以下意图时，自动切入对应动作：
- **「设计 / 新建 / 从零做一个…」**：走完整 Phase 1 → 5，先定 `DESIGN.md` 再编码与验收。
- **「评审 / Critique / 体检 / Audit」**：先跑 `scripts/audit_frontend.py` 并按 [08-audit-critique-qa.md](./references/08-audit-critique-qa.md) 输出 20 分制健康报告与 `Before → After → Why` 修复清单（默认只报不改，待确认后修）。
- **「精修 / Polish / 去 AI 味」**：不推翻原产品结构和真实文案，重点清理黑名单模式、调准间距/字阶/同心圆角/微交互与暗黑对比度。
- **「更大胆 / Bolder」或「更克制 / Quieter」**：在现有 `DESIGN.md` 世界观内调整视觉对比度、留白比例与记忆点强度。
- **「参考 `<品牌>` 风格 / 套用 `<品牌>` 模板」**：从 `resources/brands/<brand>/DESIGN.md` 按需加载对应大厂规范（先查 [09-brand-design-systems.md](./references/09-brand-design-systems.md) 索引），融合本 Skill 的 CJK 排版、端别门控与质检底线进行开发或生成项目 `DESIGN.md`。
- **「重构 / Redesign」**：把现页面当作反面教材，重新选定视觉方向并生成新 `DESIGN.md` 后彻底重写。
