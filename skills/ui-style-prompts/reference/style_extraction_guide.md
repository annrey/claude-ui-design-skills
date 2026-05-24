# Style Extraction Guide

How to extract visual style from reference websites, screenshots, and images.

## From a Website URL

### Step 1: Access the page
Use `extract_from_url.py` to visit the URL and extract:
- CSS custom properties (--color-* variables)
- Computed styles from key elements (body, headings, buttons, links, inputs)
- Font stacks in use
- Common border-radius patterns

### Step 2: Manual inspection guidance
If automated extraction is insufficient, guide the user:

1. **Colors**: Open DevTools → Computed → Inspect body bg, primary buttons, links, headings
2. **Typography**: Check font-family on h1, h2, h3, body, small text
3. **Spacing**: Measure gaps between sections, padding inside cards
4. **Rounded**: Check button border-radius, card corners, input shapes
5. **Shadows**: Inspect cards, modals, dropdowns for box-shadow values

### Step 3: Present to user
Show extracted tokens and ask:
- "Are these colors correct?"
- "What should the primary action color be?"
- "Is there a secondary accent color?"

## From a Screenshot / Design Image

When a user provides a screenshot instead of a URL:

1. **Describe what you see**: "I see a dark-themed interface with blue accent..."
2. **Ask clarifying questions**: "The text appears to use Inter or SF Pro — can you confirm?"
3. **Use visual approximation**: Estimate key hex values by describing them:
   - "The primary blue looks like ~#3B82F6"
   - "The background is near-black ~#0A0A0A"
4. **Build token set from description**: Ask one dimension at a time

## From Manual Style Parameters

When user describes style verbally:

| Question | Purpose |
|----------|---------|
| "What is the primary brand color?" | Main CTA, links, active states |
| "Any accent/secondary colors?" | Supporting brand elements |
| "What fonts are used?" | Heading and body fonts |
| "Light or dark background?" | Surface color direction |
| "Rounded or sharp corners?" | Border-radius philosophy |
| "What feeling should the UI convey?" | Design tone: modern, playful, premium, technical, warm |

### Extraction Priority

```
DESIGN.md (structured) > URL (automated) > Screenshot (visual approx) > Manual (guided)
```

Always prefer structured sources first. Always confirm extracted values with the user before generating prompts.