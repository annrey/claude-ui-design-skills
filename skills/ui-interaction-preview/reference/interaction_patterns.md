# Interaction Patterns Reference

Common interaction patterns with state machine definitions.

## Button

```
States: [default, hover, active, disabled, loading, success, error]
Transitions:
  default → hover (mouseenter)
  hover → default (mouseleave)
  hover → active (mousedown)
  active → hover (mouseup)
  default → disabled (disabled=true)
  disabled → default (disabled=false)
  default → loading (onSubmit)
  loading → success (onSuccess)
  loading → error (onError)
  error → default (onDismiss)
```

## Text Input

```
States: [default, focus, filled, error, disabled, readonly]
Transitions:
  default → focus (onFocus)
  focus → filled (value.length > 0)
  focus → default (onBlur, value.length === 0)
  filled → focus (onFocus)
  focus → error (validation failed)
  error → filled (value changed, valid)
  error → default (cleared)
```

## Dropdown Menu

```
States: [closed, open, open-hover, selected, disabled]
Transitions:
  closed → open (onClick / onFocus + Enter)
  open → open-hover (mouseenter on item)
  open → closed (onBlur / Escape / onSelect)
  open-hover → selected (onClick item)
  selected → closed (onBlur)
```

## Modal/Dialog

```
States: [closed, opening, open, closing]
Transitions:
  closed → opening (triggered)
  opening → open (animation end, ~200ms)
  open → closing (Escape / click outside / close btn)
  closing → closed (animation end, ~150ms)
```

## Toast/Notification

```
States: [idle, entering, visible, exiting, removed]
Transitions:
  idle → entering (triggered)
  entering → visible (animation end, ~300ms)
  visible → exiting (auto-dismiss / dismiss click)
  exiting → removed (animation end, ~200ms)
```

## Tabs

```
States: [active, inactive, hover, disabled]
Per tab:
  inactive → hover (mouseenter)
  hover → inactive (mouseleave)
  inactive → active (onClick / onKeydown Enter)
  active → inactive (cannot — stays active until other tab selected)
```

## Accordion

```
States per panel: [collapsed, expanding, expanded, collapsing]
Transitions:
  collapsed → expanding (onClick header)
  expanding → expanded (animation end)
  expanded → collapsing (onClick header)
  collapsing → collapsed (animation end)
```

## Drag & Drop

```
States (draggable): [idle, dragging, over-target, dropped]
Transitions:
  idle → dragging (onDragStart)
  dragging → over-target (onDragEnter target)
  over-target → dragging (onDragLeave target)
  dragging → idle (onDragEnd / onDrop)
  over-target → idle (onDrop)
```