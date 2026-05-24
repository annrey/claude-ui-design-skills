---
name: ui-composite-style-preview
description: Applies unified design language across multi-component projects. Reads style-prompts.md (from ui-style-prompts) and interaction-spec.md (from ui-interaction-preview), resolves cross-component style conflicts, and generates a composite preview showing all components rendered together with consistent styling. Supports light/dark theme toggle and responsive breakpoint preview. Use when you need to verify visual consistency across a multi-component page or project before implementation.
---

# UI Composite Style Preview

Assembles individual components into a unified visual preview, ensuring design consistency across the entire project surface.

## Capabilities

- Load style tokens from `style-prompts.md` and component specs from `interaction-spec.md`
- Detect and resolve cross-component style conflicts (e.g., inconsistent button heights, mismatched spacing)
- Generate a full-page composite `preview.html` with all components rendered together
- Support light/dark theme toggle in preview
- Support responsive breakpoint simulation (mobile/tablet/desktop)
- Annotate style tokens on hover for inspection

## How to Use

### Step 1: Load Inputs

Auto-detect these files (allowing manual paths as fallback):
- `style-prompts.md` (from ui-style-prompts skill)
- `interaction-spec.md` (from ui-interaction-preview skill)

If either is missing, prompt the user to provide the missing information or run the prerequisite skill first.

### Step 2: Style Conflict Resolution

Run the conflict resolver:

```bash
python scripts/resolve_style_conflicts.py \
  --style style-prompts.md \
  --spec interaction-spec.md \
  --output resolved-tokens.json
```

The resolver checks:

| Check | What it detects | Resolution Strategy |
|-------|----------------|---------------------|
| Spacing consistency | Components using different spacing units | Normalize to spacing scale |
| Button height drift | Primary vs secondary button heights differ | Align to standard height |
| Border radius mismatch | Cards vs inputs vs buttons use different radii | Suggest unified radius scale |
| Color token usage | Inline colors instead of semantic tokens | Map to nearest semantic token |
| Font stack variance | Different fonts for same text role | Consolidate to defined stacks |
| Shadow elevation drift | Inconsistent shadow depths | Map to elevation scale |

Present detected conflicts to the user with suggested resolutions. Apply accepted changes.

### Step 3: Generate Composite Preview

```bash
python scripts/generate_composite_preview.py \
  --tokens resolved-tokens.json \
  --spec interaction-spec.md \
  --output preview-composite.html
```

The preview is a self-contained HTML file with:

- **Full-page layout** — all components arranged in a realistic page context
- **Theme toggle** — switch between light and dark mode
- **Breakpoint controls** — view at 375px / 768px / 1024px / 1440px
- **Token inspector** — hover any element to see which design tokens apply
- **Consistency score** — visual summary of detected and resolved conflicts

### Step 4: Review & Iterate

Open `preview-composite.html` and review:
- Do colors feel cohesive when all components sit together?
- Are spacing relationships consistent?
- Do interactive states feel unified?
- Does dark mode maintain proper contrast everywhere?

Make adjustments, regenerate.

## Input Format

- `style-prompts.md` — design tokens and component prompts
- `interaction-spec.md` — component state machines and behaviors

## Output Format

- `resolved-tokens.json` — conflict-free merged design tokens
- `preview-composite.html` — full-page interactive composite preview

## Scripts

- `resolve_style_conflicts.py`: Analyzes cross-component style consistency, detects and resolves conflicts
- `generate_composite_preview.py`: Generates full-page composite HTML preview with theme and breakpoint controls

## Reference

- `reference/composition_patterns.md`: Common multi-component layout patterns and their styling strategies
- `reference/composite_preview_template.html`: Base template for composite preview

## Example Usage

> "Generate a composite preview for my project."
>
> Loads style-prompts.md and interaction-spec.md → resolves conflicts → generates full preview.

> "Check visual consistency across all my components."
>
> Highlights spacing and color token mismatches, presents resolution suggestions.

> "Show me how this looks in dark mode on mobile."
>
> Opens preview-composite.html with dark theme and 375px breakpoint active.

## Do's and Don'ts

- ✅ Always present conflicts to the user before auto-resolving
- ✅ Support iterative refinement — update, regenerate, recheck
- ✅ Include a consistency score to track improvement over time
- ❌ Don't modify original style-prompts.md or interaction-spec.md — create resolved copies
- ❌ Don't skip responsive checks — inconsistency often appears at breakpoints
- ❌ Don't generate more components than the project needs