---
name: ui-interaction-preview
description: Creates interactive HTML previews and detailed interaction logic specifications from requirements.md. Generates state machine diagrams, micro-interaction documentation, and clickable prototypes that visualize all component states (default/hover/active/disabled/loading/empty/error/success). Use when you need to visualize interaction behavior or document detailed interaction logic before implementation. Can read requirements.md from ui-interaction-requirements or accept direct input.
---

# UI Interaction Preview

Transforms interaction requirements into concrete, inspectable artifacts: a detailed interaction specification document and an interactive HTML preview.

## Capabilities

- Read `requirements.md` and generate `interaction-spec.md` with state machines
- Generate self-contained interactive `preview.html` with all component states
- Document state transition tables with triggers and timing
- Annotate micro-interactions (hover effects, loading spinners, error shake)
- Support multiple interaction patterns: click, hover, drag, type, focus

## How to Use

### Step 1: Load Requirements

Read input from one of:
- Auto-detect `requirements.md` in project root (from ui-interaction-requirements skill)
- User provides requirements directly in natural language

### Step 2: Generate Interaction Spec

Run the interaction spec generator:

```bash
python scripts/generate_interaction_spec.py --input requirements.md --output interaction-spec.md
```

The spec documents:

```
## 1. State Machines
For each component, define:
- States: enum of all possible states
- Initial state
- Transitions: [event → condition → next state]
- Actions on enter/exit

## 2. State Transition Table
| Current State | Trigger Event | Condition | Next State | Animation | Duration |
|---------------|--------------|-----------|------------|-----------|----------|

## 3. Micro-interaction Library
| Element | Interaction | CSS Property | Duration | Easing | Description |
|---------|-------------|-------------|----------|--------|-------------|

## 4. Timing & Sequencing
- Entrance animations (stagger, delay, duration)
- Exit animations
- Concurrent vs sequential animations
- Loading skeletons and transition states
```

### Step 3: Generate Interactive Preview

Generate the HTML preview:

```bash
python scripts/generate_preview.py --spec interaction-spec.md --output preview.html
```

The preview is a self-contained HTML file that shows:
- All interaction elements with all states togglable
- State transition visualizer
- Animation timing controls
- Responsive breakpoint toggles
- Accessibility focus order overlay

### Step 4: Review & Iterate

Open `preview.html` in browser, click through states, adjust thresholds, regenerate.

## Input Format

- `requirements.md` (from ui-interaction-requirements) or direct natural language
- Key interaction elements and behaviors

## Output Format

Two files:

- `interaction-spec.md` — comprehensive interaction logic document
- `preview.html` — interactive HTML prototype (self-contained, no dependencies)

## Scripts

- `generate_interaction_spec.py`: Generates state machines and interaction specs from requirements
- `generate_preview.py`: Generates interactive HTML preview from interaction spec

## Reference

- `reference/interaction_patterns.md`: Catalog of common interaction patterns with state machines
- `reference/preview_template.html`: Base HTML template for the preview generator

## Example Usage

> "Generate a preview for the file upload component requirements."
>
> Reads requirements.md, generates interaction-spec.md with all states, then creates a clickable preview.html.

> "Show me the interaction logic for a multi-step form with these 3 steps..."
>
> Accepts direct description, generates state machine and preview on the fly.

## Design Principles

- **State-first**: Every interactive element must have defined states before visual design
- **Separation of concerns**: Interaction spec describes behavior; visual styling comes from style-prompts
- **Testability**: State machines should be directly verifiable in the preview
- **Progressive enhancement**: Start with functional states, then layer animations