# Question Bank for Interaction Requirements Gathering

Questions organized by project type. Ask one at a time, adapting to user responses.

## Universal (ask for every project)

1. Who is the primary user of this feature? What is their main goal?
2. What triggers the user to enter this screen/flow?
3. What is the "happy path" from entry to completion? Walk me through step by step.
4. What are the alternative paths or variations of the flow?
5. What happens when the user makes a mistake?
6. What happens if data fails to load?
7. What happens if the network is slow or unavailable?
8. Does this screen need to work differently on mobile vs desktop?
9. Are there any keyboard shortcuts or power user features?
10. Who needs to be able to access this with assistive technology?

## Form

- How many steps/sections does the form have?
- Can the user save and resume later?
- What validation rules apply to each field?
- What happens on successful submission?
- What auto-save behavior is needed?
- Are there dependent fields (show/hide based on other values)?

## Dashboard

- What metrics/kpis are shown? How are they calculated?
- What is the default time range?
- How often does data refresh?
- Can users customize which widgets are visible?
- What drill-down behavior exists when clicking a widget?

## List/Table

- How is the data sorted by default?
- What filtering and search capabilities are needed?
- Is pagination, infinite scroll, or load-more used?
- Can users select multiple items? What actions apply to selections?
- What columns are sortable? What columns are hidden on mobile?

## Dialog/Modal

- What action opens this dialog?
- Can it be dismissed by clicking outside? By pressing Escape?
- What is the primary action? Is it risky (destructive)?
- Does the dialog have multiple steps?
- What happens if the user refreshes while the dialog is open?

## Navigation

- How many levels deep does the navigation go?
- Are there section indicators or breadcrumbs?
- Does the navigation collapse on scroll?
- Are there badge/notification counts on nav items?
- Is there a search entry point in the navigation?

## File Upload

- What file types and sizes are allowed?
- Should drag-and-drop be supported?
- What upload progress feedback is needed?
- What happens on duplicate filenames?
- What happens if upload fails midway?

## Detail/View

- Is the content static or fetched dynamically?
- Are there actions the user can take from the detail view?
- Is there a related items section?
- Does the page need a share/permalink feature?
- Are there different view modes (read-only vs edit)?