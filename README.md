<div align="center">
  <h1>🎨 UI Interaction Design Skills</h1>
  <p><em>Claude Skills 工具集 — 从需求到预览的 UI 交互相应式设计工作流</em></p>
  <p><em>A Claude Skills toolkit — from requirements to preview, a complete UI interaction design workflow</em></p>
  <br>
  <p>
    <img src="https://img.shields.io/badge/skills-4-10b981?style=flat-square" alt="Skills">
    <img src="https://img.shields.io/badge/scripts-8-3b82f6?style=flat-square" alt="Scripts">
    <img src="https://img.shields.io/badge/license-MIT-f5f5f5?style=flat-square" alt="License">
  </p>
  <br>
</div>

## 📖 简介 / Introduction

一组专为 UI/UX 设计师和前端开发者设计的 **Claude Skills**，覆盖从交互需求确认到风格化预览的完整工作流。基于 [DESIGN.md](https://stitch.withgoogle.com/docs/design-md/overview/) 格式规范，确保 AI 生成的 UI 风格一致。

A set of **Claude Skills** designed for UI/UX designers and frontend developers, covering the complete workflow from interaction requirements gathering to styled composite previews. Built on the [DESIGN.md](https://stitch.withgoogle.com/docs/design-md/overview/) format, ensuring consistent AI-generated UI.

### 工作流概览 / Workflow Overview

```
Requirements            Interaction             Style                   Composite
   📋                      🖥️                      🎨                      🖼️
   Skill 1                 Skill 2                 Skill 3                 Skill 4
   ┌─────────────┐   ┌──────────────┐   ┌───────────────┐   ┌──────────────────┐
   │ 交互需求确认  │ → │ 预览+交互逻辑  │ → │ 风格化提示词   │ → │ 复合项目风格预览  │
   │ Requirements │   │ Preview+Spec │   │ Style Prompts │   │ Composite View   │
   └─────────────┘   └──────────────┘   └───────────────┘   └──────────────────┘
         ↓                   ↓                   ↓                   ↓
   requirements.md    interaction-spec.md   style-prompts.md    preview-composite.html
                        preview.html
```

每个技能可独立使用，也可串联形成完整工作流。/ Each skill works standalone or as part of the full pipeline.

---

## 🧩 技能清单 / Skill Inventory

### Skill 1: `ui-interaction-requirements`

**交互需求确认 / Interaction Requirements Gathering**

通过结构化提问引导设计师梳理 UI 交互需求。一次一问，覆盖用户角色、交互流程、状态矩阵、边缘情况、无障碍等 8 个维度。

Guides designers through structured interviews to capture complete interaction requirements. One question at a time across 8 dimensions: user roles, flows, state matrix, edge cases, accessibility, etc.

```
📂 ui-interaction-requirements/
├── SKILL.md
├── scripts/generate_requirements.py     # 需求文档生成器
└── reference/
    ├── question_bank.md                 # 分场景提问库
    └── output_template.md               # 输出模板
```

---

### Skill 2: `ui-interaction-preview`

**预览 + 交互逻辑设计 / Preview & Interaction Spec**

生成状态机文档和可交互的 HTML 预览，支持所有 UI 状态切换（默认/悬停/激活/禁用/加载/错误/成功）。

Generates state machine documentation and interactive HTML previews with toggleable states (default/hover/active/disabled/loading/error/success).

```
📂 ui-interaction-preview/
├── SKILL.md
├── scripts/
│   ├── generate_interaction_spec.py     # 交互逻辑文档生成器
│   └── generate_preview.py              # 交互预览生成器
└── reference/
    ├── interaction_patterns.md          # 交互模式库(含状态机)
    └── preview_template.html            # 预览模板
```

---

### Skill 3: `ui-style-prompts`

**风格化提示词 / Style Prompts Generation**

三种模式生成风格提示词：解析已有 DESIGN.md、访问参考网页提取风格、或手动指定风格参数。

Three modes to generate style prompts: parse existing DESIGN.md, extract from reference websites, or specify style parameters manually.

```
📂 ui-style-prompts/
├── SKILL.md
├── scripts/
│   ├── extract_design_tokens.py         # DESIGN.md token 提取
│   ├── extract_from_url.py              # 网页风格提取
│   └── generate_style_prompts.py        # 提示词生成器
└── reference/
    ├── prompt_templates.md              # 提示词模板库
    └── style_extraction_guide.md        # 风格提取指南
```

---

### Skill 4: `ui-composite-style-preview`

**复合项目风格预览 / Composite Style Preview**

将多个组件统一渲染到同一页面，检测并解决跨组件风格冲突，支持亮/暗主题切换和响应式断点预览。

Renders all components together on one page, detects and resolves cross-component style conflicts, supports light/dark theme toggle and responsive breakpoint preview.

```
📂 ui-composite-style-preview/
├── SKILL.md
├── scripts/
│   ├── resolve_style_conflicts.py       # 风格冲突检测
│   └── generate_composite_preview.py    # 复合预览生成器
└── reference/
    ├── composition_patterns.md          # 复合布局模式库
    └── composite_preview_template.html  # 预览模板
```

---

## 🚀 快速开始 / Quick Start

### 安装 / Installation

```bash
# 克隆仓库
git clone <your-repo-url>

# 复制到 Claude Skills 目录（可选）
cp -r skills/ui-interaction-requirements ~/.claude/skills/
cp -r skills/ui-interaction-preview ~/.claude/skills/
cp -r skills/ui-style-prompts ~/.claude/skills/
cp -r skills/ui-composite-style-preview ~/.claude/skills/
```

### 使用 / Usage

在 Claude Code 中直接引用：

```bash
# 加载单个技能
claude --skill skills/ui-interaction-requirements

# 串联工作流
claude --skill skills/ui-interaction-requirements --skill skills/ui-style-prompts
```

或者在对话中通过描述触发：

> "I need to design a file upload component. Load the interaction requirements skill."
>
> "Generate style prompts for my project using the Stripe design."
>
> "Create a composite preview with dark mode support."

### 依赖 / Dependencies

Python 脚本依赖（可选，用于完整功能）：

```bash
pip install requests beautifulsoup4 pyyaml
```

---

## 🔄 技能关系 / Skill Relationships

```
                    ┌──────────────────────────────────────────┐
                    │            Designer Input                 │
                    └────────────────┬─────────────────────────┘
                                     │
                    ┌────────────────▼─────────────────────────┐
                    │    Skill 1: ui-interaction-requirements   │
                    │    Output: requirements.md                │
                    └────────────────┬─────────────────────────┘
                                     │
                    ┌────────────────▼─────────────────────────┐
                    │    Skill 2: ui-interaction-preview        │
                    │    Output: interaction-spec.md            │
                    │            preview.html                   │
                    └────────────────┬─────────────────────────┘
                                     │
         ┌───────────────────────────┼───────────────────────────┐
         │                           │                           │
         ▼                           ▼                           ▼
  ┌───────────────┐     ┌─────────────────────┐     ┌──────────────────┐
  │  Skill 3:     │     │  DESIGN.md (外部)    │     │  手动/URL 指定    │
  │  Style Prompts │     │  Existing DESIGN.md │     │  Manual/URL      │
  └───────┬───────┘     └──────────┬──────────┘     └────────┬─────────┘
          │                        │                          │
          └────────────────────────┼──────────────────────────┘
                                   ▼
                    ┌──────────────────────────────────────────┐
                    │    style-prompts.md                       │
                    └────────────────┬─────────────────────────┘
                                     │
                    ┌────────────────▼─────────────────────────┐
                    │    Skill 4: ui-composite-style-preview    │
                    │    Output: resolved-tokens.json           │
                    │            preview-composite.html         │
                    └──────────────────────────────────────────┘
```

---

## 🛠️ 技术栈 / Tech Stack

| 层 / Layer | 技术 / Technology |
|-----------|------------------|
| Skill 格式 | Markdown + YAML Frontmatter |
| 脚本语言 | Python 3.8+ |
| 预览生成 | 自包含 HTML (零外部依赖) |
| 风格来源 | DESIGN.md / URL / 手动参数 |
| 状态机 | Mermaid 语法 + State Transition Tables |

---

## 🤝 贡献指南 / Contributing

欢迎提交 PR 改进现有技能或添加新技能。请参考 [CONTRIBUTING.md](CONTRIBUTING.md)。

Pull requests welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### 开发新技能 / Creating New Skills

参考 [Claude Skills 开发完全指南](https://github.com/sanshao85/claude-skills-guide/blob/main/Claude_Skills_开发完全指南.md) 了解技能格式规范。

---

## 📄 许可 / License

MIT License

---

## 🙏 致谢 / Credits

- [awesome-design-md](https://github.com/VoltAgent/awesome-design-md) — DESIGN.md 合集灵感来源
- [Google Stitch DESIGN.md](https://stitch.withgoogle.com/docs/design-md/overview/) — 设计系统格式规范
- [Claude Skills Guide](https://github.com/sanshao85/claude-skills-guide) — Skills 开发指南