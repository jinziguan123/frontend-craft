# 09 · 知名企业设计系统模板库（Brand DESIGN.md Library）

本库收录了来自 `VoltAgent/awesome-design-md` 的 **134 套知名企业/产品真实设计系统规范**，统一存放于：

```text
../resources/brands/<brand>/DESIGN.md
```

采用**渐进式按需加载（Progressive Disclosure）**：**切忌一次性读取多个品牌文件**，仅在用户点名某品牌或选定推荐模板后，读取对应的 **1 份** `DESIGN.md`。

---

## 一、标准使用工作流

1. **用户已指定品牌**（如“参考 Linear 风格做个后台”、“套用 Stripe 模板做落地页”）：
   - 直接读取 `resources/brands/<brand>/DESIGN.md`（若名称不完全匹配，按下方索引映射，例如 `linear` → `linear.app`、`mistral` → `mistral.ai`、`opencode` → `opencode.ai`、`together` → `together.ai`、`xai` → `x.ai`）。
2. **用户未指定品牌但希望挑参考**：
   - 根据本次任务的界面模式（Operate / Persuade / Experience / Read），从下方索引中挑选 **2–3 个最契合的候选品牌**，简述各自视觉特征（明/暗模式、主色调、信息密度），请用户拍板或给出默认推荐后再读取。
3. **落盘与改编（与 Frontend Craft 规则融合）**：
   - 大项目建议将该品牌的 `DESIGN.md` 复制到**项目根目录作为 `DESIGN.md` 起点**，并按实际业务微调品牌主色与名称。
   - **冲突裁决原则**：
     - **品牌 `DESIGN.md` 负责**：色板比例、表面层级、圆角、细边框/阴影语言、组件风格、视觉气质与排版节奏。
     - **`frontend-craft` 仍强制生效**：中文/中英文混排字体栈适配（参考 [03-typography-cjk-color.md](./03-typography-cjk-color.md)）、端别门控（`Desktop Web` vs `Responsive Web` vs `Mobile H5`）、对比度 ≥ `4.5:1`、真实业务文案、`tabular-nums` 数值对齐与 `scripts/audit_frontend.py` 静态质检。
   - **与 Mobbin 协同**：品牌 `DESIGN.md` 解决的是“设计系统与视觉质感”；若同时需要真实上线产品的**页面布局与交互流程截图参考**，可配合 Mobbin 的 `search` / `redesign-screen` 一起使用。

---

## 二、134 个品牌模板分类索引

### 1. 开发者工具、云服务与前端生态（最适合 Operate / Persuade / Read）
- **极简现代 / 工具标杆**：`linear.app`（暗色精细工具感）、`vercel`（极简黑白网格）、`raycast`（暗色快捷键启动器）、`warp`（现代终端）、`cursor`（AI IDE）、`opencode.ai`（开源编码工具）、`v0`（AI UI 生成）、`replit`、`lovable`、`expo`、`vitejs`→`vite`、`nuxt`、`svelte`、`tailwindcss`、`storybook`
- **代码托管 / 协作 / 调试**：`github`、`gitlab`、`bitbucket`、`circleci`、`jenkins`、`docker`、`sentry`、`posthog`、`algolia`、`resend`、`composio`
- **后端 / 数据库 / 基础设施**：`supabase`、`planetscale`、`mongodb`、`clickhouse`、`databricks`、`snowflake`、`prisma`、`netlify`、`hashicorp`、`sanity`、`gitbook`、`mintlify`（高质量文档站）、`voltagent`

### 2. AI 与大模型产品
- `anthropic`、`claude`、`openai`、`gemini`、`deepseek`、`x.ai`、`mistral.ai`、`cohere`、`huggingface`、`ollama`、`together.ai`、`replicate`、`langchain`、`minimax`、`perplexity`、`midjourney`、`runwayml`、`elevenlabs`、`suno`、`character`

### 3. 金融科技、支付与 Web3（高信任感、数据清晰）
- **支付与企服金融**：`stripe`、`ramp`、`mercury`、`wise`、`revolut`、`paypal`、`squareup`、`chase`、`mastercard`、`nerdwallet`
- **加密与交易**：`coinbase`、`kraken`、`binance`、`1win`

### 4. 效率工具、协同办公与 B2B SaaS
- `notion`（温暖极简内容风）、`airtable`、`figma`、`miro`、`slack`、`loom`、`intercom`、`cal`、`basecamp`、`monday`、`todoist`、`superhuman`、`zapier`、`mixpanel`、`clay`、`retool`、`jobright`、`arc`

### 5. 设计、创意、内容与社媒
- `framer`、`webflow`、`sketch`、`dribbble`、`pinterest`、`gamma`、`ghost`、`spotify`、`threads`、`meta`、`theverge`、`wired`、`aljazeera`、`mydealz`

### 6. 消费品牌、硬件、汽车与企业官网
- **科技与硬件**：`apple`、`dji`、`nvidia`、`hp`、`dell-1996`（复古怀旧）、`nintendo-2001`（复古游戏）、`playstation`、`oura`、`vodafone`
- **出行与汽车**：`tesla`、`spacex`、`uber`、`bmw`、`bmw-m`、`ferrari`、`lamborghini`、`bugatti`、`renault`
- **商业与咨询**：`ibm`、`oracle`、`sap`、`palantir`、`mckinsey`、`deloitte`、`shopify`、`airbnb`、`nike`、`starbucks`、`ysl`

---

## 三、常见场景快速推荐表

| 业务场景 | 推荐优先尝试的模板 | 风格关键词 |
| :--- | :--- | :--- |
| **ToB 后台 / 开发者工作台（暗色）** | `linear.app`、`raycast`、`supabase` | 极细边框、低饱和高对比、高密度 |
| **ToB 后台 / 企服管理系统（亮色）** | `stripe`、`ramp`、`mercury`、`vercel` | 干净中性底色、秩序感、克制主色 |
| **AI 工具 / 对话与 Agent 界面** | `claude`、`openai`、`cursor`、`deepseek` | 低干扰阅读感、柔和表面分层 |
| **技术文档 / 知识库 / 博客** | `mintlify`、`gitbook`、`notion`、`anthropic` | 长文舒适、清晰目录与排版层级 |
| **产品官网 / 营销落地页** | `stripe`、`vercel`、`framer`、`apple` | 强首屏张力、大片留白、高质感对比 |
| **数据分析 / BI 监控看板** | `clickhouse`、`posthog`、`databricks`、`mixpanel` | 数据可读性、清晰的图表与表格层次 |
| **消费品 / 电商 / 生活方式** | `airbnb`、`shopify`、`nike`、`starbucks` | 温暖亲和、图片主导、明确转化路径 |

---

## 四、给用户的常用指令示例

- 「参考 `linear.app` 的 `DESIGN.md`，帮我设计一个任务管理后台」
- 「把 `stripe` 的设计规范复制到我项目根目录作为 `DESIGN.md`，并按中文场景微调」
- 「帮我从 `frontend-craft` 品牌库里挑 3 个适合数据监控平台的模板」
