# 07 · 三大技术栈工程落地规范（Stacks Implementation）

> 适用场景：把设计 Token、布局、无障碍和性能原则精准落到项目当前使用的技术栈代码中（开工前先检查 `package.json` 或现有目录，绝不瞎猜技术栈）。

---

## 一、React / Next.js + Tailwind CSS

### 1. Token 与 Tailwind 接轨
- **Tailwind CSS v4**：在全局 CSS 中用 `@theme` 将语义变量直接映射为原子类（`bg-surface`、`text-secondary`、`border-subtle`、`ease-out-expo`），保留两层 Token 架构，避免组件里满屏 `bg-[#121417]` 或直接耦合 `bg-slate-900`。
- **Tailwind CSS v3**：在 `tailwind.config` 的 `theme.extend` 中将颜色指向 `var(--color-...)`（配合 `oklch` 或 RGB 通道支持透明度），且对非自动包裹的 `hover:` 在触屏敏感控件上注意使用 `@media (hover: hover)` 或 `pointer-fine:`。
- **样式合并规范**：使用 `clsx` + `tailwind-merge` 封装 `cn()` 工具函数；多变体组件用 `cva`（class-variance-authority）集中管理，避免长串三元拼接地狱。

### 2. 组件组合与状态边界
- **组合式 API（Compound Components）**：复杂组件优先导出 `<Dialog>`, `<DialogTrigger>`, `<DialogContent>`, `<DialogTitle>`，把布局与内容控制权留给调用方。
- **优先采用无头无障碍基元（Headless Primitives）**：弹窗、下拉菜单、Combobox、Tooltip、Tabs 优先选用 **Radix UI / Base UI / React Aria**（自动搞定焦点陷阱、Escape 关闭、键盘方向键、Popover `transform-origin` 与 ARIA 关联），再套上自己的视觉皮肤。
- **Next.js App Router 渲染边界**：
  - 默认 Server Component，仅把真正需要 `useState` / 事件监听 / 动效的最小叶子节点抽为 `'use client'`。
  - 使用 `next/font` 加载字体（自动内联度量回退，零字体 CLS）；使用 `next/image` 并明确 `width`/`height` 或 `fill` + 父容器 `aspect-ratio`。
- **性能防雷**：
  - 绝不在 `requestAnimationFrame`、`scroll`、`pointermove` 里调 `useState`；改用 `useRef` 直接更新样式或 Motion 的 `useMotionValue` + `useSpring`。
  - 昂贵列表/图表使用稳定 `key`（禁止数组下标作为可增删列表 `key`），按需用虚拟滚动（`@tanstack/react-virtual`）。

---

## 二、Vue 3 / Nuxt

### 1. 代码风格与样式隔离
- **统一 `<script setup lang="ts">`**，Props 与 Emits 使用 TypeScript 类型声明；双向绑定优先使用 Vue 3.4+ 的 `defineModel()`。
- **Scoped CSS + 全局语义 Token**：所有颜色、圆角、间距、阴影、缓动曲线均从全局 `:root` CSS Variables 读取；避免在 `<style scoped>` 中硬编码色值，慎用 `:deep()` 跨层穿透（优先通过 CSS 变量接口定制子组件外观）。
- **插槽优先（Slots over Props）**：遵循组合原则，给卡片、表格、空态、弹窗提供具名插槽（`#header`、`#actions`、`#empty`）和作用域插槽，而不是塞满布尔开关 Props。

### 2. 无障碍基元、动效与 Nuxt 优化
- **无头组件优先**：复杂交互控件优先用 **Reka UI（原 Radix Vue）** 或 **Headless UI Vue**，避免手搓半残的键盘导航与下拉定位。
- **Vue `<Transition>` 规范**：
  - 使用明确的类名与自定义 `--ease-out` 曲线，入场用 `transform: scale(0.96); opacity: 0`，禁止 `transition: all`。
  - 路由/Tab 切换防跳动时配合 `mode="out-in"` 或固定容器高度。
- **大列表/高频渲染性能**：大型静态配置对象/只读图表数据用 `shallowRef` / `markRaw` 避免深度响应式代理开销；长列表项按需使用 `v-memo`。
- **Nuxt 专项**：图片使用 `<NuxtImg>` 声明尺寸防 CLS；字体使用 `@nuxt/fonts`；亮暗模式推荐 `@nuxtjs/color-mode`（统一走单一 `.dark` 类，防止 SSR 水合闪烁 Hydration Mismatch）。

---

## 三、原生 HTML / CSS / JS（零依赖单页、原型、演示与嵌入式页面）

### 1. 现代原生 HTML5 语义与原生控件
不必为了简单弹窗和提示引入几十 KB 框架，善用现代浏览器原生能力：
- **语义地标完整**：`<header>`、`<nav aria-label="...">`、`<main>`、`<section>`、`<article>`、`<footer>`，全局只有 1 个 `<h1>`，标题层级逐级递减不跳级。
- **原生 `<dialog>` + `showModal()`**：自带 `::backdrop` 遮罩、Escape 关闭与顶层堆叠（Top Layer），再补齐打开/关闭平滑过渡（`@starting-style`）和焦点还原。
- **原生 `<details>` / `<summary>`** 实现零 JS 手风琴与折叠说明；**原生 Popover API（`popover`）** 实现轻量气泡菜单。

### 2. 现代原生 CSS 架构（防特异性打架）
在样式表最顶部声明级联层（Cascade Layers），彻底根治选择器权重互相覆盖的问题：
```css
@layer reset, tokens, base, layout, components, utilities;
```
- `reset`：`box-sizing: border-box;`、图片 `display: block; max-width: 100%;`、表单控件继承字体 `font: inherit;`。
- `tokens`：放入 [tokens.starter.css](../resources/tokens.starter.css) 的全套语义变量（含亮/暗模式）。
- `base`：根节点字体平滑、中文/西文行高基准、`scroll-padding-block-start`、`:focus-visible`、`::selection`、`@media (prefers-reduced-motion: reduce)`。
- **善用现代原生特性**：CSS Nesting、`:has()`（如根据内部 checkbox 选中态高亮整行卡片）、`clamp()` 流式字号与间距、`@container` 容器查询、`color-mix(in oklch, ...)` 动态衍生悬停/浅底色。

### 3. 轻量稳健的原生 JS 纪律
- **事件委托**：列表项点击/筛选统一绑在父容器，动态增删节点无需反复解绑。
- **主题切换防首屏白闪（FOUC）**：在 `<head>` 放一段极简内联同步脚本，在首次绘制前读取 `localStorage` 与 `matchMedia('(prefers-color-scheme: dark)')` 并立即挂上 `data-theme="dark"`。
- **所有异步交互管理状态**：切换 `aria-busy="true"` / `disabled`，用 `try / catch / finally` 确保异常时按钮恢复可点击并给出明确错误提示。
- **防御性数据渲染**：动态插值用户文本一律使用 `textContent` 而非 `innerHTML`，杜绝 XSS。
