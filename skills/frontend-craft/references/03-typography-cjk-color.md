# 03 · 排版、中文/CJK 混排与语义色彩系统（Typography, CJK & Color）

> 适用场景：确立字体配对、中英文混排精细排版、构建字阶体系、生成 OKLCH 语义色板、暗黑模式适配与对比度校验。

---

## 一、字体选型与层级纪律

1. **克制字体数量**：常规应用 **1–2 族字体**足矣（1 个展示/标题体 + 1 个高可读正文字体，外加代码/数据场景的等宽体）。不要混用两款长得几乎一样的无衬线体——配对要有明确对比（如：几何展示体 + 人文无衬线、或衬线大标题 + 干练无衬线正文）。
2. **禁止「假加载」导致浏览器伪粗体/伪斜体**：如果 CSS 用了 `font-weight: 500` 或 `600`，必须加载对应字重文件或可变字体（Variable Font），否则浏览器强制合成的粗体边缘发虚。
3. **字重底线**：小于 `18px` 的文字**严禁使用 `100–300` 极细字重**（`font-thin` / `font-light`），小字至少从 `400` 起步；极细字重仅可用于 `28px+` 大标题且须复核对比度。
4. **优先标准 CSS 属性而非底层 OpenType 标签**：
   - 用 `font-weight: 600`，不用 `font-variation-settings: "wght" 600`。
   - 用 `font-variant-numeric: tabular-nums`，不用 `font-feature-settings: "tnum" 1`。
   - 保持 `font-optical-sizing: auto`。
5. **抗锯齿只设在根节点一次**：在 `html` / `body` 上统一设置 `-webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale;`，不要散落在各个组件中。

---

## 二、中文 & 中英文混排（CJK Typography）专项规范

> 绝大多数海外开源 Skill（`impeccable` / `jakubkrehel` / `taste-skill`）均基于纯拉丁字母设计，直接套用到中文界面会出现**行距过挤、字号偏小、标点撞边、中英基线错位**等问题。中文界面必须执行以下专项校准：

### 1. 推荐中文字体回退栈（西文优先，中文承接）
把高质量西文字体写在中文前面，让数字与英文走拉丁字形，汉字自动回退到优质中文字体：
```css
/* 现代 UI 无衬线（通用首选） */
--font-sans: "Inter", "Plus Jakarta Sans", "PingFang SC", "Hiragino Sans GB",
  "HarmonyOS Sans SC", "MiSans", "Microsoft YaHei", "Noto Sans SC", system-ui, sans-serif;

/* 编辑/文艺/品牌展示衬线 */
--font-serif: "Newsreader", "Playfair Display", "Songti SC", "Noto Serif SC",
  "Source Han Serif SC", "STSong", Georgia, serif;

/* 代码、日志与数据表格 */
--font-mono: "JetBrains Mono", "Geist Mono", ui-monospace, SFMono-Regular,
  "PingFang SC", "Noto Sans SC", monospace;
```
- **不要为了纯中文字体全量加载十几 MB 的完整 TTF**：Web 中文字体务必使用分片子集（如 Google Fonts 的 `Noto Sans SC` / `Noto Serif SC` 动态分片、或中文网字计划 `cn-font-split`），并在 `@font-face` 设置 `font-display: swap;`。

### 2. 中文与英文参数校准表（关键差异）
汉字是满格方块字，重心高于拉丁字母，视觉密度远高于英文，不能照搬英文行高与字距：

| 排版维度 | 纯英文界面标准 | 中文 / 中英混排界面标准 | 说明 |
| :--- | :--- | :--- | :--- |
| **正文基准字号** | `16px` (`1rem`) | `15px`–`16px`（后台密集型最低 `14px`，辅助标签 ≥ `12px`） | 中文笔画复杂，小于 `12px` 在非 Retina 屏极难辨认 |
| **正文行高（无单位）** | `1.5`–`1.6` | **`1.65`–`1.8`**（密集后台 UI 最低 `1.5`） | 方块字上下无升降部留白，行高太紧会糊成一团 |
| **标题行高（无单位）** | `1.1`–`1.25` | **`1.25`–`1.4`** | 中文多行标题若用 `1.05` 上下行笔画会打架 |
| **大标题字距（Tracking）** | `-0.02em` ~ `-0.03em` | **`-0.01em` ~ `0em`**（谨慎缩窄） | 负字距过猛（如 `-0.04em`）会导致汉字贴死 |
| **正文舒适行宽** | `60–75ch` | **`30–42` 个汉字**（约 `560px–680px`） | 汉字信息密度高，一行超过 45 字眼球扫视极易串行 |
| **斜体（Italic）** | 常用于强调/引用 | **中文严禁使用 `font-style: italic`** | 中文没有真斜体，浏览器强行倾斜的伪斜体极丑；改用加粗、着重色、背景高亮或换衬线/楷体 |
| **全大写（Uppercase）** | 常用于小标签 | 中文无大小写；混排标签勿过度堆砌全大写英文装饰 | 保持自然语境 |

### 3. 中英文混排微细节
- **盘古之白（中英/数字间距）**：中文与阿拉伯数字、英文单词之间保留 1 个半角空格（如「共 128 个组件」「支持 Tailwind CSS 4」），或对现代浏览器渐进启用 `text-autospace: normal;`；**中文与中文全角标点之间不加空格**。
- **标点与断行**：
  - 全角标点用于中文语境（`：`，`、`，《》`、`——`、`……`），半角标点用于代码与纯英文；绝不混用中英文括号如 `（React)`。
  - 给容器设置 `lang="zh-CN"`，让浏览器正确匹配中文引号、换行避头尾（禁则处理）和断词规则。
  - 避免给中文段落强行套 `word-break: break-all`（会把英文单词拦腰截断）；应使用 `overflow-wrap: break-word` + `line-break: strict`。
- **数字对齐**：任何金额（`¥12,480.00`）、百分比（`+18.4%`）、表格数字列、倒计时都必须加 `font-variant-numeric: tabular-nums`。

---

## 三、通用字阶与换行规则

### 1. 语义化字阶起点（使用 `rem` 以尊重用户缩放）
| 角色 Token | 字号 | 字重 | 行高（中/英） | 字距 | 用途 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `display` | `clamp(2.25rem, 4.5vw, 4rem)` | `600–700` | `1.2 / 1.08` | `-0.02em` | 官网/海报主标题 |
| `h1` | `clamp(1.75rem, 2.5vw, 2.5rem)` | `600–700` | `1.3 / 1.15` | `-0.015em` | 页面主标题 |
| `h2` | `1.5rem` (`24px`) | `600` | `1.35 / 1.25` | `-0.01em` | 一级区块标题 |
| `h3` | `1.125rem` (`18px`) | `600` | `1.4 / 1.3` | `0` | 卡片/子模块标题 |
| `body` | `1rem` (`16px`) | `400` | `1.7 / 1.55` | `0` | 正文 |
| `ui` | `0.875rem` (`14px`) | `400–500` | `1.5 / 1.45` | `0` | 按钮、菜单、表单、表格 |
| `caption` | `0.75rem–0.8125rem` (`12–13px`) | `400–500` | `1.45 / 1.4` | `0` | 辅助说明、时间戳 |

### 2. 精确换行与防失控
- 标题与短居中块：`text-wrap: balance;`（绝不用于长段落）。
- 正文段落：`text-wrap: pretty;`（减少末行孤字）。
- 徽章与按钮短标签：`white-space: nowrap;`。
- 界面文本默认 `text-align: start;`；**应用界面禁止 `text-align: justify`**（会产生难看的河道留白）。
- **移动端表单防缩放（仅 `Responsive Web` / `Mobile H5`）**：若目标包含手机端，所有 `<input>` / `<textarea>` / `<select>` 在移动端保持 `font-size: 16px`（如 Tailwind `text-base sm:text-sm`），防 iOS Safari 聚焦自动放大；**纯桌面 Web（`Desktop Web`）可放心使用 `13px–14px` 紧凑输入框**。
- **保留文本可选性**：不要在页面根容器或文章区域写 `user-select: none`，只用于真正拖拽/手势控件。

---

## 四、语义化色彩系统与暗黑模式（OKLCH & Semantic Tokens）

### 1. 两层 Token 架构（严禁组件直连原色）
- **第一层 · 原始色阶（Primitives）**：按色相与阶梯命名（如 `--slate-900`、`--indigo-600`），仅存在于 `tokens.css`，**组件代码禁止直接引用**。
- **第二层 · 语义角色（Semantic Tokens）**：按用途命名，组件**只引用语义 Token**：
  - 画布与层级表面：`--bg-canvas`、`--bg-surface`、`--bg-surface-elevated`、`--bg-muted`
  - 文本层级：`--text-primary`、`--text-secondary`、`--text-tertiary`、`--text-on-accent`
  - 边框与分割线：`--border-subtle`、`--border-default`、`--border-strong`
  - 品牌强调：`--accent-solid`、`--accent-hover`、`--accent-subtle`、`--accent-text`
  - 语义状态（仅生成产品实际用到的）：`--status-success`、`--status-warning`、`--status-danger`、`--status-info`

### 2. 配色铁律（少即是多，色相有分工）
- **1 套中性色阶 + 1 个主强调色 + 必要状态色**。中性色可以带极微弱的冷暖倾向（如 OKLCH `C = 0.005–0.015` 偏向品牌色相），比纯灰 `#808080` 高级得多。
- **一色一义（15° 色相隔离）**：在 OKLCH 色轮上，不同语义色相至少相隔 `15°` 以上（例如主强调色是红色系时，危险操作需用显著不同的处理或色相隔离，避免混淆）。
- **永远不要仅靠颜色传递信息**：红绿状态必须同时配图标、文字或符号（如 `↑ +12.4%` / 绿点 +「运行中」）。
- **渐变插值空间**：双色渐变默认用 `linear-gradient(in oklab, ...)` 或 `in oklch`，避免 sRGB 插值在中间发灰变脏。
- **严禁角色混用**：不要拿 `--border-default` 去当次要文字颜色——一旦改浅边框，文字就会失去可读性。

### 3. 暗黑模式（Dark Mode）不是简单的亮色反转！
直接把亮色色阶倒序套用到暗黑模式必翻车。暗黑模式必须遵守以下校准：
1. **层级靠亮度抬升，而非靠阴影**：在深色画布上（如 `#0B0C0E`），越靠前的卡片/弹窗背景越浅（`surface-1: #121417` → `surface-2: #1A1D22` → `popover: #22262D`），配合极细微的半透明白边（`oklch(1 0 0 / 0.08)`）勾勒轮廓。
2. **降低强调色饱和度/色度（Chroma）**：高饱和亮色在纯黑底上会产生刺眼眩光（Halation），暗黑模式下调低强调色 Chroma 并适当调高明度，保证按钮与文字对比度达标。
3. **深底浅字的三轴排版补偿**：在暗色背景上渲染浅色正文时，人眼感知字形会轻微发胖或发虚——适度微调**稍增行高**、**微增字距（`+0.01em`）**，避免使用纯白 `#FFFFFF` 大面积刺眼正文（改用柔白 `#F1F3F5` / `oklch(0.95 0.005 260)`）。
4. **独立复核两套主题对比度**：正文与次要文本在亮、暗模式下均须 ≥ `4.5:1`，输入边框与图标边界 ≥ `3:1`。
5. **只选一种主题切换机制**：要么全站用 `.dark` / `[data-theme="dark"]` 类控制，要么纯用 `prefers-color-scheme`，不要混写两套造成状态打架。
