---
version: "1.0"
project: "<项目名称>"
surface_mode: "Operate | Persuade | Experience | Read"
target_scope: "Desktop Web | Responsive Web | Mobile H5"
target_viewports: ["Desktop 1280px", "Desktop 1440px"] # Responsive/Mobile 再补充 390px / 320px
language: "zh-CN | en | zh-CN + en 混排"
stack: "<React+Next+Tailwind | Vue+Nuxt | Vanilla HTML/CSS/JS>"
---

# DESIGN.md — 视觉与界面规范

## 1. 视觉命题与题材语境（Visual Thesis）
- **视觉世界命名**（2–4 词）：如「精密冷调工作台」「编辑感纸墨秩序」
- **核心题材与用户场景**：谁在什么环境下使用？首屏 3 秒内必须完成什么任务？
- **唯一视觉记忆点（Signature Move）**：整页最令人记住的 1 个克制设计亮点（其余区域保持安静克制）。
- **明确规避的反面模板**：声明本次刻意避开的 AI 套路（如：拒绝赛博紫渐变、拒绝等宽三栏卡片阵列、拒绝无意义眉标与 `01/02/03` 编号）。

## 2. 语义色彩系统（Semantic Color Tokens）
> 原则：1 套中性色阶 + 1 个主强调色 + 仅声明真实用到的状态色；组件只引用语义 Token。

| 语义角色 | 亮色模式（Light） | 暗色模式（Dark） | 使用规范 |
| :--- | :--- | :--- | :--- |
| `--bg-canvas` | `#FFFFFF` / `oklch(...)` | `#0B0C0E` | 页面主画布 |
| `--bg-surface` | `#F8F9FA` | `#121417` | 卡片、侧边栏、表单面板 |
| `--bg-surface-elevated` | `#FFFFFF` | `#1A1D22` | 弹窗、下拉菜单、浮层 |
| `--text-primary` | `#111318` | `#F1F3F5` | 主标题、正文（对比度 ≥ 4.5:1） |
| `--text-secondary` | `#4E5562` | `#A0A7B4` | 说明、次要标签（对比度 ≥ 4.5:1） |
| `--text-tertiary` | `#6E7685` | `#747C8B` | 占位符、辅助时间（复核对比度） |
| `--border-subtle` | `oklch(0 0 0 / 0.08)` | `oklch(1 0 0 / 0.08)` | 轻量分割线 |
| `--border-default` | `oklch(0 0 0 / 0.14)` | `oklch(1 0 0 / 0.14)` | 卡片、输入框默认边（≥ 3:1） |
| `--accent-solid` | `<主强调色>` | `<降色度调亮后的强调色>` | 仅用于主行动按钮与关键激活态 |
| `--text-on-accent` | `#FFFFFF` | `#FFFFFF` | 主按钮文字（对比度 ≥ 4.5:1） |
| `--status-success` | `#16A34A` | `#4ADE80` | 仅在真实业务状态时使用 |
| `--status-warning` | `#D97706` | `#FBBF24` | 警告态 |
| `--status-danger` | `#DC2626` | `#F87171` | 危险操作、校验错误 |

## 3. 字体与排版（Typography & CJK）
- **展示 / 标题体**：`<Display Font + 中文回退>`
- **正文 / UI 体**：`<Sans Font + PingFang SC / Noto Sans SC>`
- **等宽 / 数据体**：`<Mono Font>`（仅用于代码、ID、日志；所有金额/计数列启用 `tabular-nums`）
- **基准与行宽**：正文 `1rem (16px)`，中文行高 `1.7`（英文 `1.55`），长文行宽上限 `680px`（约 36–40 汉字 / 65ch）；中文禁用 `italic`。

## 4. 空间骨架与首屏线框（Layout & Wireframe）
- **容器宽**：正文 `680px` / 主体 `1240px` / 宽视图 `1440px`；水平安全内边距 `clamp(1rem, 4vw, 3rem)`。
- **间距步长**：4px 基准（`4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 / 96`）；组间间距 ≥ `2×` 组内间距。
- **圆角与层级**：小控件 `8px` / 卡片 `12–16px`（嵌套严格遵循 `外圆角 = 内圆角 + padding`）；层级语言二选一（`细边框` 或 `多层柔影`）。

```text
+-------------------------------------------------------------------+
| [Brand]           Nav1   Nav2   Nav3                 [Primary CTA]|
+-------------------------------------------------------------------+
|                                                                   |
|  [在此手绘首屏与核心视图的简洁 ASCII 线框，确认阅读动线与重心]          |
|                                                                   |
+-------------------------------------------------------------------+
```

## 5. 动效、交互与验收红线
- **缓动与时长**：`--ease-out: cubic-bezier(0.23, 1, 0.32, 1)`，常规 UI `≤ 250ms`，按钮 `:active` 微缩放 `0.97`，零 `transition: all`。
- **完整状态覆盖**：`default / hover(@media hover) / active / focus-visible / disabled / loading(定宽防抖) / empty / error`。
- **验收视口**：按 `target_scope` 验收（`Desktop Web`：`1280px / 1440px / 1920px`；`Responsive / Mobile`：含 `390px / 320px`）、亮暗双主题、键盘纯 Tab 走通。
