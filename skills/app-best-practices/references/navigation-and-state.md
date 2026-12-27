# Navigation, URL state, and app state

## The URL is state

If a user might want to share it, bookmark it, refresh into it, or reach it with
the back button, it belongs in the URL.

Put in the URL:
- [ ] Which record is open (detail views, not just modals-over-a-list)
- [ ] Search query, filters, sort, page/cursor
- [ ] Active tab
- [ ] Selected date range / view mode (month/week, list/board)
- [ ] Modal or panel that represents a distinct place (settings section, an
      item's detail sheet)

Keep out of the URL: transient hover/drag state, ephemeral toasts, unsaved form
values, anything sensitive.

Rules:
- [ ] Refreshing any page restores what you were looking at.
- [ ] Back goes back one *meaningful* step. Filter changes should mostly
      `replace`, not `push` — otherwise back becomes a filter-undo maze.
- [ ] Copying the URL and sending it to a colleague shows them the same thing
      (permissions allowing).
- [ ] Clean, readable, stable paths. Slugs over opaque IDs where you can.
- [ ] Old URLs redirect after a rename or a restructure.

## Back button and history

- [ ] Escape and back both close a modal, and back doesn't blow past the whole
      page.
- [ ] Returning to a list restores scroll position and page.
- [ ] Browser back after a form submit doesn't resubmit or show a stale form.
- [ ] Deep-linking into a nested view renders the correct breadcrumb/parent
      context, not an orphan.

## Navigation structure

- [ ] Current location indicated in the nav — always.
- [ ] Breadcrumbs for anything more than two levels deep, each level clickable.
- [ ] Page title (`<title>`) reflects the view — it's what tab-switchers and
      history search use.
- [ ] Logo/home link goes somewhere sensible.
- [ ] Nothing is more than ~3 clicks from home.
- [ ] Nav collapses sensibly on mobile without hiding primary actions.
- [ ] External links marked and opened deliberately (`rel="noopener"`).
- [ ] 404 page is helpful: search, home link, popular destinations.

## Modals, drawers, sheets

- [ ] Focus trapped inside; focus returns to the trigger on close.
- [ ] Escape closes (unless there are unsaved changes — then confirm).
- [ ] Backdrop click closes, with the same unsaved-changes guard.
- [ ] Body scroll locked while open; the modal itself scrolls if tall.
- [ ] Never stack modals. If you need a second step, use a step inside the same
      modal.
- [ ] A modal that's really a page (long form, its own URL-worthy content)
      should be a page.
- [ ] Mobile: bottom sheet or full screen, not a shrunken desktop dialog.

## Client state hygiene

- [ ] Cache invalidation after mutations — the list reflects the edit you just
      made, everywhere it appears.
- [ ] Refetch on window focus for shared/collaborative data.
- [ ] Loading a new record clears the previous one's data — no flash of the wrong
      content.
- [ ] Race conditions on rapid navigation: a late response for a view you left
      must not render.
- [ ] Abort in-flight requests on unmount.
- [ ] Cleanup on unmount: subscriptions, timers, listeners, object URLs.
- [ ] Derived state is derived, not duplicated and drifting.
- [ ] Multi-tab consistency for anything shared (auth, theme, workspace).

## Persistence across sessions

Remember, per user, without being asked:
- [ ] Sidebar collapsed/expanded, panel sizes
- [ ] Table column visibility, widths, page size, density
- [ ] Last-used workspace/project
- [ ] View mode preferences
- [ ] Dismissed banners/tips (permanently)

Never remember: destructive-action confirmations ("don't ask again" on a delete
is a trap), or anything that changes what data is shown without an obvious
indicator.

## Quick check

Three things to try before calling it done:

1. Copy the address, open it in a private window and sign in. Do you land on the
   same view?
2. Press Back from a modal, a filter and a detail page. Does each go where you
   expect?
3. Reload in the middle of a task. What was lost?
