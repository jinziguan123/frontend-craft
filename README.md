# Frontend Craft — 旗舰全能前端设计与工程 Agent Skill

一套融合了开源社区顶尖前端/UI/平面设计方法论的**“大而全但不臃肿”** Agent Skill，采用 **「精简主入口 `SKILL.md` + 8 份按需加载 `references/` 知识库 + `DESIGN.md` / OKLCH CSS Token 蓝图 + 零依赖静态质检脚本」** 架构。

## 设计灵感与吸收的开源标杆

本 Skill 深度提炼并重组去重了以下一线开源项目的核心机制，同时补齐了海外 Skill 普遍缺失的 **中文 & 中英文混排（CJK）排版规范**：

- **全周期模式与质检体系**：借鉴 `pbakaus/impeccable`（Operate / Persuade / Experience / Read 四大表面模式、Craft Floor、20 分制 5 维度审计）
- **艺术指导与反 AI 塑料感**：借鉴 `Leonxlnx/taste-skill`、`anthropics/skills`（`frontend-design` + `canvas-design` 平面视觉哲学）
- **原子级布局/排版/色彩/表面精度**：借鉴 `jakubkrehel/skills`（同心圆角、逻辑属性、光学对齐、Flex/Grid 防崩对照、多视口巡检）
- **动效决策、合成层性能与零 CLS**：借鉴 `emilkowalski/skills`（频率决策表、自定义缓动曲线、60/120fps 合成层、加载/交互零抖动治理）
- **渐进式路由防上下文膨胀**：借鉴 `ibelick/ui-skills` 与 `ui-ux-pro-max`
- **`DESIGN.md` 规范沉淀与无障碍底线**：借鉴 `VoltAgent/awesome-design-md`、`vercel-labs/agent-skills`、`addyosmani/agent-skills`

---

## 目录结构

```text
frontend-craft-skill/
├── README.md
└── skills/
    └── frontend-craft/
        ├── SKILL.md                             # 精简主路由 + 五阶段工作流 + 不可妥协底线
        ├── references/
        │   ├── 01-art-direction-graphic.md      # 平面设计、视觉命题、构图公式与反 AI 套路
        │   ├── 02-layout-grid-responsive.md     # 容器体系、Bento/网格、容器查询与防溢出对照
        │   ├── 03-typography-cjk-color.md       # 中文/CJK 混排专项、字阶、OKLCH 语义色与暗黑模式
        │   ├── 04-ui-craft-components.md        # 同心圆角、阴影边框、光学对齐、图标、7大交互态与微文案
        │   ├── 05-motion-performance-cls.md     # 动效频率决策、缓动曲线、合成层性能与零 CLS 治理
        │   ├── 06-scenarios-playbook.md         # 四大场景：ToB后台看板 / 营销官网展示 / 移动H5 / 文档站
        │   ├── 07-stacks-implementation.md      # 三大技术栈：React+Next+Tailwind / Vue+Nuxt / 原生HTML+CSS+JS
        │   └── 08-audit-critique-qa.md          # 20分制审计评分卡、Before→After评审与多视口验收闭环
        ├── resources/
        │   ├── DESIGN.template.md               # 标准 DESIGN.md 模板
        │   └── tokens.starter.css               # 现代 OKLCH + CJK + 动效 CSS Token 蓝图
        └── scripts/
            └── audit_frontend.py                # 零依赖 Python 3 静态质检脚本（Markdown / JSON）
```

---

## 安装与多工具一键同步

### 方式一：通过 `skills` CLI 安装（推荐，兼容主流 Agent）
```bash
npx skills add jinziguan123/frontend-craft
```

### 方式二：本地一键同步到全部工具
运行根目录的同步脚本即可一次性同步到 **Antigravity、Claude Code、Codex 与 DeepSeek Harness (`dsh`)**：

```bash
./sync-all.sh
```

对应安装位置：
- **Antigravity**：`~/.gemini/config/skills/frontend-craft/`
- **Claude Code**：`~/.claude/skills/frontend-craft/`
- **Codex**：`~/.codex/skills/frontend-craft/`
- **DeepSeek Harness (`dsh`)**：`~/.dsh/skills/frontend-craft/`

---

## 静态质检脚本独立使用

```bash
# 自动根据代码特征推断桌面/响应式端别，输出 20 分制 Markdown 报告
python3 skills/frontend-craft/scripts/audit_frontend.py ./src

# 纯桌面 Web / ToB 后台项目显式跳过移动端专属规则
python3 skills/frontend-craft/scripts/audit_frontend.py --scope desktop ./src

# 输出 JSON（便于接入 CI 或 Hook），并在发现 P0 时返回非零退出码
python3 skills/frontend-craft/scripts/audit_frontend.py --scope responsive ./src --json --fail-on-p0
```

## 对话触发示例
- 「用 `frontend-craft` 帮我从零设计并实现一个 ToB 财务数据看板（React + Tailwind），先出 `DESIGN.md`」
- 「用 `frontend-craft` 对 `src/pages/Home.vue` 做一次 20 分制审计体检，列出 P0/P1 问题」
- 「用 `frontend-craft` 帮我把这个官网落地页去 AI 味、优化中英文混排和移动端 H5 适配」
