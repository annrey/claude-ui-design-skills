---
name: ui-style-prompts
description: Generates ready-to-use style prompts for AI agents from DESIGN.md files, reference websites, or manual style parameters. Three input modes: (1) read existing DESIGN.md and extract design tokens, (2) visit a reference URL or analyze reference images to infer visual style, (3) accept manually specified style parameters (colors, fonts, spacing, rounded, shadows). Outputs structured style-prompts.md that other AI agents can use to generate consistent UI. Use when you need to create style guidance for a project based on an existing brand, reference site, or design vision.
---

# UI Style Prompts

Bridges the gap between a brand's visual identity and AI-generated UI. Produces concise, agent-readable style prompts that ensure visual consistency.

## Capabilities

- **Mode 1 — DESIGN.md**: Parse existing DESIGN.md, extract color/typography/component tokens, generate prompts
- **Mode 2 — URL/Image**: Visit a reference website or analyze reference screenshots, infer design tokens
- **Mode 3 — Manual**: Guide designer through structured style parameter input
- Generate component-level and page-level style prompts
- Output prompts ready to paste into AI agents or use with other skills

## How to Use

### Mode Detection

Check project for DESIGN.md first, then ask user for reference:

```
1. Found DESIGN.md → Mode 1
2. User provides URL or screenshot → Mode 2
3. User describes style verbally → Mode 3
```

### Mode 1: DESIGN.md

```bash
python scripts/extract_design_tokens.py --design design/DESIGN.md --output tokens.json
python scripts/generate_style_prompts.py --tokens tokens.json --output style-prompts.md
```

### Mode 2: URL / Image

```bash
python scripts/extract_from_url.py --url "https://example.com" --output tokens.json
# or analyze a provided screenshot / design image
python scripts/generate_style_prompts.py --tokens tokens.json --output style-prompts.md
```

### Mode 3: Manual Input

Ask structured questions in order:

1. **Primary brand color** + 1-3 accent colors (role: primary CTA / secondary / danger)
2. **Surface colors** (background, card, modal overlay)
3. **Text colors** (heading, body, muted, inverse)
4. **Font stack** (heading font, body font, monospace)
5. **Font scale** (display, h1-h4, body, caption sizes)
6. **Spacing scale** (base unit, gap sizes, section padding)
7. **Border radius** (none, sm, md, lg, full)
8. **Shadow scale** (none, sm, md, lg)
9. **Dark mode** (same palette with dark surfaces)

### Mode 2 Detail: Style Extraction from URL

When extracting from a URL:
1. Visit the page with `extract_from_url.py`
2. Extract: dominant colors (via computed styles), font families, font sizes, spacing patterns, border radius patterns, shadow usage
3. Present extracted tokens to the user for confirmation/adjustment
4. Generate prompts from confirmed tokens

## Output Format

File: `style-prompts.md`

```markdown
# [Project Name] — Style Prompts

## Style Summary
- **Vibe**: [modern/minimal/playful/premium/technical]
- **Key colors**: [hex list]

## Color Palette
| Token | Hex | Usage |
|-------|-----|-------|
| primary | #... | Primary buttons, links, active states |
| surface-default | #... | Page background |
| ... | | |

## Typography
- Headings: [font], sizes
- Body: [font], size
- Monospace: [font], size

## Component Prompts

### Buttons
"Use {colors.primary} background, {colors.text-inverse} text, {rounded.md} border-radius..."

### Cards
"Use {colors.surface-card} background, {rounded.lg}, {shadows.sm} shadow..."

## Page Prompt
"A [project name] page should feel [description]. Use generous whitespace..."
```

## Scripts

- `extract_design_tokens.py`: Parses DESIGN.md YAML frontmatter → structured JSON tokens
- `extract_from_url.py`: Visits URL, extracts visual tokens via CSS introspection
- `generate_style_prompts.py`: Converts token JSON → formatted style-prompts.md

## Reference

- `reference/prompt_templates.md`: Pre-written prompt templates for common component types
- `reference/style_extraction_guide.md`: Detailed guide for extracting style from webpage screenshots

## Example Usage

> "Generate style prompts for this project that uses the Vercel design."
>
> Reads DESIGN.md from design-md/vercel/ → extracts tokens → generates style-prompts.md.

> "I want a style like Stripe's website."
>
> Asks for URL → visits stripe.com → extracts tokens → confirms with user → generates prompts.

> "My brand color is #6366F1, use Inter font, clean and modern."
>
> Guides through remaining parameters → generates prompts.

## Do's and Don'ts

- ✅ Always confirm extracted tokens with the user before generating prompts
- ✅ Preserve the full token context so AI agents understand *why* a value is chosen
- ✅ Support partial OVERRIDE — user can pass DESIGN.md + tweak one color
- ❌ Don't include raw CSS values without semantic role annotations
- ❌ Don't skip dark mode — always ask if dark mode is needed
- ❌ Don't generate prompts for elements the project doesn't need