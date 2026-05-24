# Output Template for requirements.md

This is the markdown template used by generate_requirements.py.
The script fills in placeholders with structured interview responses.

```markdown
# [Component Name] — Interaction Requirements

## 1. Overview
[2-3 sentences describing what this feature does and why it exists.]

## 2. User Roles
- **Primary**: [Who uses this most often? What is their context/goal?]
- **Secondary**: [Other user types, if any]

## 3. Interaction Flow

### Happy Path
1. [Step 1]: [Description]
2. [Step 2]: [Description]
3. [Step 3]: [Description]

### Alternative Paths
- [Path name]: [Description of when and how this path diverges]

## 4. State Matrix

| Element | Default | Hover | Active | Disabled | Loading | Error | Success |
|---------|---------|-------|--------|----------|---------|-------|---------|
| [Button] | bg-blue text-white | bg-blue-600 | bg-blue-700 | opacity-50 | spinner | border-red | checkmark |

## 5. Transitions & Animations

| Element | Trigger | Property | Duration | Easing |
|---------|---------|----------|----------|--------|
| Card entrance | On mount | opacity, translateY | 300ms | ease-out |

## 6. Responsive Strategy
- **Desktop (≥1024px)**: [Layout description]
- **Tablet (768-1023px)**: [Changes]
- **Mobile (<768px)**: [Changes]
- **Touch targets**: All interactive elements ≥ 44×44px

## 7. Edge Cases
| Scenario | Expected Behavior |
|----------|------------------|
| Empty data | [What user sees] |
| Network error | [Error message and retry] |
| Rate limited | [Throttle feedback] |

## 8. Accessibility Requirements
- [ ] Keyboard navigable in logical order
- [ ] Focus indicator visible (≥ 2px outline, 3:1 contrast)
- [ ] Screen reader announces state changes
- [ ] Color not sole conveyer of meaning
- [ ] Text contrast ≥ 4.5:1

## 9. Acceptance Criteria
- [ ] All states defined above are implemented
- [ ] All edge cases handled
- [ ] Works at all breakpoints
- [ ] Passes accessibility checks
```