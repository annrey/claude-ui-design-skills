---
name: ui-interaction-requirements
description: Guides designers through structured interviews to gather UI interaction design requirements. Covers user flows, interaction points, states, transitions, edge cases, and accessibility. Outputs a standardized requirements.md document. Use when starting a new UI feature, screen, or component that needs interaction design. Collaborative mode — asks one question at a time.
---

# UI Interaction Requirements

A structured interview process to capture complete interaction design requirements before any code is written.

## Capabilities

- Conduct structured requirements-gathering interviews (one question at a time)
- Cover all interaction dimensions: user roles, flows, states, transitions, edge cases
- Generate standardized `requirements.md` document
- Validate requirements completeness with checklists
- Detect ambiguous or missing interaction details

## How to Use

### Phase 1: Context Detection

Identify the project type to ask relevant questions:

| Type | Examples |
|------|----------|
| **Form** | Signup, checkout, survey, multi-step wizard |
| **Dashboard** | Analytics, monitoring, admin panel |
| **List/Table** | Data grid, feed, directory, search results |
| **Detail** | Profile, product detail, article reader |
| **Dialog/Modal** | Confirmation, settings, onboarding tour |
| **Navigation** | Menu, tabs, sidebar, breadcrumb trail |

### Phase 2: Structured Interview

Ask questions **one at a time**, covering these dimensions in order:

1. **User & Goal** — Who is the user? What is their primary goal on this screen?
2. **Core Flow** — What are the steps from entry to completion? (✏️ Draw the happy path)
3. **Interaction Points** — What can the user click, tap, drag, type, or hover on?
4. **State Matrix** — For each interactive element, define all states:

| State | Required? | Visual Cue | Timing |
|-------|-----------|------------|--------|
| Default | ✅ Always | | |
| Hover | ✅ Desktop | | |
| Active/Pressed | ✅ | | |
| Focus | ✅ Keyboard | | |
| Disabled | ⬜ Conditional | | |
| Loading | ⬜ Conditional | | |
| Empty | ⬜ Conditional | | |
| Error | ⬜ Conditional | | |
| Success | ⬜ Conditional | | |
| Transitioning | ⬜ Conditional | | |

5. **Transitions & Animations** — What moves, fades, slides, or transforms? Duration? Easing?
6. **Edge Cases** — What happens when: data is empty? network fails? user hits rate limit? user navigates away mid-flow?
7. **Responsive Behavior** — How does the layout collapse/adapt at breakpoints? Touch targets ≥ 44px?
8. **Accessibility** — Keyboard navigation order? Screen reader announcements? Focus management? Color contrast ≥ 4.5:1?

### Phase 3: Generate Document

After all questions are answered, run the validation script and output `requirements.md`:

```bash
python scripts/generate_requirements.py --input responses.json --output requirements.md
```

## Input Format

Natural language responses to interview questions. The skill collects answers progressively and assembles them into a structured JSON object.

## Output Format

File: `requirements.md`

```markdown
# [Project/Component Name] — Interaction Requirements

## 1. Overview
[Brief description of the feature and its purpose]

## 2. User Roles
[Primary and secondary user personas]

## 3. Interaction Flow
[Step-by-step happy path + alternative paths]

## 4. State Matrix
[Per-element state definitions with visual descriptions]

## 5. Transitions & Animations
[Animation specifications: property, duration, easing, delay]

## 6. Responsive Strategy
[Breakpoints, layout changes, touch adaptations]

## 7. Edge Cases
[Error states, empty states, boundary conditions, fallback behaviors]

## 8. Accessibility Requirements
[Keyboard navigation, screen reader, focus management, contrast]

## 9. Acceptance Criteria
[Checklist of verifiable requirements]
```

## Scripts

- `generate_requirements.py`: Validates responses and generates formatted `requirements.md`

## Reference

- `reference/question_bank.md`: Complete question library organized by project type
- `reference/output_template.md`: Markdown template for the output document

## Example Usage

> "I need to design a file upload component for a project management dashboard."
>
> Skill starts asking questions one at a time about user goal, flow, states, errors, etc., then outputs `requirements.md`.

> "Start a requirements interview for a modal dialog."
>
> Skill detects the type as "Dialog/Modal" and tailors the question sequence accordingly.

## Do's and Don'ts

- ✅ Ask one question at a time — wait for answer before next
- ✅ Probe edge cases the designer may not have considered
- ✅ Use the state matrix to uncover hidden states
- ❌ Don't jump ahead to visual design — this phase is about behavior only
- ❌ Don't assume technology stack — keep questions technology-agnostic
- ❌ Don't skip accessibility questions