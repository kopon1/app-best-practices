# Universal rules

Applies to every screen and every feature. Skim before any UI work.

## The four states rule

Every view that fetches or holds data has four states, not one. If you only
built the third, the feature is unfinished.

1. **Empty** — no data yet, and that's normal (first run, cleared filters).
2. **Loading** — data is coming.
3. **Ideal** — data is here.
4. **Error** — it didn't work.

Plus two often-forgotten: **partial** (some of it loaded, some failed) and
**too much** (10,000 rows — see `lists-and-tables.md`).

## Every action needs three things

For any button, menu item, or interaction:

1. **Affordance** — it looks clickable before you click. Cursor, hover, focus ring.
2. **Acknowledgement** — something changes within ~100ms of the click, even if
   the work takes 3s. Pressed state, spinner in the button, optimistic row.
3. **Outcome** — success or failure is visible without the user hunting for it.

Missing #2 is the single most common reason an app "feels broken." Users
double-click, and now you have duplicate records.

## Never silently fail

If a write fails, the user must know. A `catch` that only does `console.error` is
a bug, not error handling. If you cannot surface an error in a given code path,
that's a design problem to raise, not to swallow.

## Never silently succeed either

A save with no confirmation makes users re-save. Persist, then confirm.

## Preserve user input above all else

Typed text is the most expensive thing on the screen — the user made it, you
can't regenerate it. Never lose it to a navigation, a failed request, a validation
error, a re-render, or a crash. Everything else can be re-fetched.

## Copy rules

- **Name the thing.** "Delete project" beats "Delete." "3 members added" beats
  "Success."
- **Errors say what happened and what to do next.** "Couldn't save — you're
  offline. We'll retry when you reconnect." Not "Error 500."
- **Never blame the user.** "That email is already registered" not "Invalid input."
- **No dev-speak in the UI.** No "null", "undefined", "Exception", stack traces,
  or raw API error strings. Log those; show human text.
- **Consistent verbs.** If it's "Remove" in the menu it's "Remove" in the confirm
  dialog and "Removed" in the toast. Don't drift between delete/remove/archive.
- **Sentence case, no trailing periods on buttons/labels.** Match the codebase if
  it does otherwise.
- **Numbers are formatted.** Thousands separators, relative time ("2 hours ago")
  with absolute on hover, sensible units, currency with the symbol.

## Timing thresholds

- **<100ms** — feels instant. No feedback needed.
- **100ms–1s** — show a pressed/busy state on the trigger.
- **1s–5s** — spinner or skeleton in the target area.
- **>5s** — progress indication, and let the user do something else if possible.
- **>10s** — background it, notify on completion. Don't hold the UI hostage.

## Consistency checks

Before finishing a feature, verify against the rest of the app:

- Same words for the same concepts.
- Same button hierarchy (one primary per view).
- Same date/number formatting.
- Same toast/dialog/modal components.
- Same loading treatment (skeletons *or* spinners, not both randomly).
- Same empty-state layout.

## Don't ship

- `alert()`, `confirm()`, `prompt()` in production UI.
- Placeholder text as the only label.
- Icon-only buttons with no accessible name and no tooltip.
- Fixed pixel heights that clip real content.
- Lorem ipsum, `TODO`, or test data in a shipped path.
- Console logs on user actions.
- Layout that shifts after data loads (reserve the space).

## Quick check

Three things to try before calling it done:

1. Go through the feature with the network off. Does anything fail without a word?
2. Do the main action twice in a row, fast. Is the result still right?
3. Hand it to someone who hasn't seen it and stay quiet. Where do they stop?
