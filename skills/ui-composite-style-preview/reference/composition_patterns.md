# Composition Patterns Reference

Common multi-component page patterns and their unified styling strategies.

## Dashboard Layout

```
+---------------------------+
|  Nav (64px)               |
+------+--------------------+
|      |                    |
| Side | Content Area       |
| bar  | +----+ +----+     |
|      | |Card| |Card|     |
|      | +----+ +----+     |
|      | +----------------+ |
|      | | Table         | |
|      | +----------------+ |
+------+--------------------+

Style strategy:
- Sidebar: fixed 240px, border-right, dark surface
- Cards: equal width in grid, same border-radius
- Table: horizontal dividers, sticky header
- Gap: consistent 24px between all cards
```

## Landing Page

```
+---------------------------+
| Hero (full-width)         |
|  Heading                   |
|  Subtitle                  |
|  [CTA] [Secondary]        |
+---------------------------+
| Feature Grid               |
| +---+ +---+ +---+         |
| | 1 | | 2 | | 3 |         |
| +---+ +---+ +---+         |
+---------------------------+
| Testimonials               |
| Quote cards in carousel   |
+---------------------------+
| Footer                     |
+---------------------------+

Style strategy:
- Max-width container: 1200px
- Section spacing: 80-120px
- CTA buttons: largest, highest contrast
- Feature cards: icon + title + description
- Testimonial cards: subtle shadow, quote styling
```

## Settings Page

```
+---------------------------+
| Nav                       |
+------+--------------------+
|      | Settings Content   |
| Menu | +----------------+ |
|      | | Section        | |
|      | | [input]        | |
|      | | [toggle]       | |
|      | | [Save]         | |
|      | +----------------+ |
|      | +----------------+ |
|      | | Danger Zone    | |
|      | | [Delete]       | |
|      | +----------------+ |
+------+--------------------+

Style strategy:
- Settings menu: secondary nav, vertical
- Inputs: consistent width, same border-radius
- Toggles: custom switch, same size/color
- Danger zone: red border, separate section
- Save button: primary, aligns right
```

## Multi-step Form

```
+---------------------------+
| Step indicator            |
| [1] → [2] → [3]          |
+---------------------------+
|                           |
| Current step content      |
| +-----------------------+ |
| | Form fields...        | |
| +-----------------------+ |
|                           |
| [Back]           [Next]   |
+---------------------------+

Style strategy:
- Step indicator: horizontal dots/numbers, active color
- Form sections: card container, same padding
- Buttons: Back is secondary, Next is primary
- Transitions: slide between steps, 200ms
- Errors: inline below fields, same error styling
```

## Data Table Page

```
+---------------------------+
| Search + Filters          |
+---------------------------+
| Table                     |
| +--+----+-----+----+    |
| |# |Name|Status|Act.|    |
| +--+----+-----+----+    |
| |1 |... | ...  |... |    |
| +--+----+-----+----+    |
+---------------------------+
| Pagination                 |
+---------------------------+

Style strategy:
- Search input: icon prefix, matches input style
- Filters: dropdown/chips, consistent with form
- Table header: sticky, bold, same bg
- Status badges: consistent color mapping
- Pagination: centered, prev/next + page numbers
```

## Common Conflict Patterns

| Pattern | Issue | Resolution |
|---------|-------|------------|
| Button height drift | Primary = 40px, Secondary = 36px | Normalize to same height (40px) |
| Spacing inconsistency | Card padding = 20px, Section gap = 32px | Create spacing scale (4/8/12/16/24/32/48/64) |
| Radius mismatch | Cards = 12px, Inputs = 4px, Buttons = 8px | Define 3-tier radius: sm(6px)/md(8px)/lg(12px) |
| Font size drift | Body text: 14px in cards, 16px in modals | Define single body font-size (14px or 16px) |
| Shadow inconsistency | Card shadow varies across components | Define 3 elevation levels: low/medium/high |
| Color token duplication | #0066ff vs #0070f0 for primary | Map all usages to single --primary token |