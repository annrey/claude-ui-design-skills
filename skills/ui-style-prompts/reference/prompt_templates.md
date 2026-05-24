# Prompt Templates Reference

Pre-written prompt templates for common component types. These can be used as-is or combined with extracted tokens.

## Button Prompt Template

```
Buttons use {colors.primary} background with white text.
Border-radius: {rounded.md}. Padding: 12px 24px.
Hover: darken background by 10%.
Active: darken by 15%, slight scale down.
Disabled: opacity 0.5, no pointer events.
Loading: show spinner icon, hide text.
Font: {typography.button.fontSize} {typography.button.fontWeight}.
```

## Card Prompt Template

```
Cards use {colors.surface-card} background.
Border-radius: {rounded.lg}.
Box-shadow: {shadows.card}.
Padding: {spacing.lg}.
Internal spacing: {spacing.md} between elements.
Border: {borders.card} (if applicable).
```

## Input Prompt Template

```
Input fields:
- Border: 1px solid {colors.border-default}
- Border-radius: {rounded.sm}
- Padding: 12px 16px
- Font: {typography.body.fontSize} {typography.body.fontFamily}
- Focus: {colors.primary} border, ring shadow
- Error: {colors.error} border, red background tint
- Disabled: {colors.surface-disabled} background, opacity 0.6
- Placeholder: {colors.text-muted}
```

## Navigation Prompt Template

```
Navigation bar:
- Background: {colors.surface-nav} (or transparent)
- Height: 64px
- Items: {typography.nav.fontSize}, {typography.nav.fontWeight}
- Active indicator: {colors.primary} underline/bottom bar
- Hover: background color change
- Mobile: hamburger icon, slide-out drawer
```

## Modal Prompt Template

```
Modal dialog:
- Overlay: rgba(0,0,0,0.5), backdrop-filter blur
- Content: {colors.surface-overlay} background
- Border-radius: {rounded.lg}
- Max-width: 480px
- Padding: {spacing.xl}
- Close button: top-right, {colors.text-muted}
- Entrance: fade in + scale up, 200ms ease-out
- Exit: fade out + scale down, 150ms ease-in
```

## Badge/Tag Prompt Template

```
Badge:
- Font-size: 12px
- Padding: 2px 8px
- Border-radius: 999px (pill)
- Background: {colors.primary} at 10% opacity
- Text: {colors.primary} at 100% opacity
- Optional: icon before text, 4px gap
```

## Table Prompt Template

```
Table:
- Header: {colors.surface-header} background, bold text
- Row hover: light gray background
- Border: horizontal dividers only, 1px {colors.border-subtle}
- Padding: 12px 16px per cell
- Responsive: horizontal scroll on mobile, or card layout
```

## Empty State Prompt Template

```
Empty state:
- Centered layout with illustration/icon
- Title: {typography.h3} size
- Description: {typography.body} size, {colors.text-muted}
- CTA button: primary style
- Spacing: 64px top/bottom padding
```

## Loading Skeleton Prompt Template

```
Loading skeleton:
- Background: linear-gradient(90deg, {colors.skeleton} 25%, {colors.skeleton-shine} 50%, {colors.skeleton} 75%)
- Border-radius: {rounded.sm}
- Animation: shimmer, 1.5s infinite
- Height matches content type (text line: 16px, image: 200px)
```