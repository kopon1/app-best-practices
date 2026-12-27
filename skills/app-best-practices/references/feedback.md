# Feedback: cursors, hover, loading, toasts, progress

## Cursor and pointer

- [ ] Clickable non-link elements: `cursor: pointer`. Non-obvious ones (rows,
      cards, icons) especially.
- [ ] Disabled: `cursor: not-allowed`, reduced opacity, **and** a tooltip/title
      saying *why* it's disabled. A disabled button with no explanation is a dead
      end.
- [ ] Busy/in-flight: `cursor: wait` or `cursor: progress` on the element, plus a
      spinner. Pointer-events off so it can't be re-clicked.
- [ ] Text content: default text cursor — don't set `pointer` on non-interactive
      text.
- [ ] Draggable: `cursor: grab`, → `grabbing` while dragging.
- [ ] Resizable edges: `col-resize` / `row-resize` / `ew-resize`.
- [ ] Never `cursor: pointer` on something that isn't interactive.

## Hover, focus, active

- [ ] Every interactive element has a visible hover state.
- [ ] Every interactive element has a visible **focus-visible** ring — keyboard
      users need it and it's the most-skipped item on this list.
- [ ] Active/pressed state so clicks feel physical.
- [ ] Row-level hover reveals row actions — but keep them keyboard-reachable and
      visible on touch (touch has no hover; don't hide critical actions behind it).
- [ ] Transitions ~120–200ms. Longer feels laggy on hover.
- [ ] Hit targets ≥ 44×44px on touch, ≥ 24px on desktop. Pad small icons.
- [ ] Tooltips on icon-only buttons — every one.

## Loading

Choose by shape, not by habit:

- **Skeleton** — you know the layout (list rows, cards, a profile). Prevents
  layout shift. Preferred default.
- **Spinner** — unknown or small region, or a button.
- **Progress bar** — you know the percentage. Use it whenever you actually do.
- **Indeterminate bar** — long, unknown duration, top-of-page.
- **Nothing** — under ~100ms. Add a small delay before showing a spinner (~150ms)
  so fast responses don't flash.

Rules:

- [ ] Loading state occupies the same space as the loaded content. No jump.
- [ ] Button loading keeps the button's width — swap label for spinner, don't
      collapse.
- [ ] Never replace a whole page with a spinner if part of it is already valid —
      load in place, keep the shell.
- [ ] Every loading state has a timeout that converts to an error state. An
      infinite spinner is a P1 bug.
- [ ] Refetching known data: keep showing the stale data with a subtle indicator,
      don't blank the screen.
- [ ] Skeletons don't animate forever — cap it.

## Optimistic updates

Use when the operation is likely to succeed, fast, and reversible (toggles,
likes, reorder, add-to-list, inline rename).

- [ ] Apply immediately, mark the item as pending if it's meaningfully "not real
      yet."
- [ ] On failure: revert **and** tell the user, with a retry. A silent revert
      makes users think they're going crazy.
- [ ] Don't allow dependent actions on a not-yet-confirmed item that would break
      on rollback.
- [ ] Don't use optimism for creates that return server-generated data the UI
      needs immediately, or for anything destructive without undo.

## Toasts / notifications

- [ ] Success toasts: short, specific, auto-dismiss 3–5s. "Project deleted."
- [ ] Error toasts: **do not auto-dismiss**. Include a retry or a next step.
- [ ] Toasts stack and collapse; don't spam one per item in a bulk op — summarize.
- [ ] Toast is not the only place an error appears if the error belongs to a
      specific field or region — put it there too.
- [ ] Position consistent app-wide, never covering the primary action.
- [ ] Screen-reader announced (`role="status"` / `aria-live="polite"`, `assertive`
      for errors).
- [ ] Dismissible manually.

Where feedback belongs:

| Situation | Put it |
|---|---|
| Field-level validation | Under the field |
| Form-level failure | Top of the form, near submit |
| Background/async result | Toast |
| Whole-view failure | Inline error state replacing the view |
| Result of an action on a row | On/near the row, or toast with undo |

## Progress for long operations

- [ ] Show what's happening, not just that something is ("Importing 340 of
      1,200 rows").
- [ ] Time estimate once you can compute one.
- [ ] Cancel button for anything >5s, and cancelling must actually stop the work.
- [ ] Survive navigation: long jobs continue in the background with a persistent
      indicator, and the user can leave the page.
- [ ] Notify on completion if they left (in-app badge; push/email only if the job
      is minutes-long).
- [ ] Multi-step operations show the steps and which failed.

## Sound, haptics, motion

- [ ] No sound by default.
- [ ] Haptics on mobile for confirm/destructive/success — subtle.
- [ ] Respect `prefers-reduced-motion`: no large transitions, no parallax, keep
      opacity fades.

## Quick check

Three things to try before calling it done:

1. Slow the network to 3G and click everything once. Does each click show a
   response right away?
2. Double-click the main button. Did the action run once?
3. Look away for five seconds after saving, then look back. Can you tell whether
   it worked?
