# Lists, tables, search, filter, sort

## Baseline

- [ ] All four states (empty / loading / ideal / error) — see `states.md`.
- [ ] Total count shown ("1,240 members"), and the filtered count when filtered
      ("12 of 1,240").
- [ ] Row hover state; row click target is obvious and consistent (whole row vs.
      a link — pick one).
- [ ] Row actions reachable by keyboard, not hover-only.
- [ ] Stable keys, not array indices.
- [ ] Column widths handle long content — truncate with tooltip, don't wrap into
      chaos or overflow the container.
- [ ] Horizontal overflow scrolls inside the table, never the page body.
- [ ] Sensible default sort, and it's indicated.

## Search

- [ ] Debounced (~250–300ms), not on every keystroke.
- [ ] Loading indicator inside the input during the query.
- [ ] Clear button; Escape clears; focus stays in the field.
- [ ] Says what it searches ("Search by name or email").
- [ ] Highlights matches in results where feasible.
- [ ] Handles no-results as its own empty state, echoing the query.
- [ ] Case-insensitive, whitespace-trimmed, tolerant of partial words.
- [ ] Race-safe: a slow earlier request must not overwrite a faster later one.
- [ ] In the URL (`?q=`) so results are shareable and survive refresh.

## Filters

- [ ] Active filters visible as chips with individual removal.
- [ ] "Clear all" when more than one is active.
- [ ] Result count updates live.
- [ ] Persisted in the URL; ideally remembered per-user for the next visit.
- [ ] Filters that would return zero results are indicated where cheap to compute.
- [ ] Changing a filter resets to page 1 (and says so implicitly by showing page 1).
- [ ] Selection behavior on filter change is explicit — clear it or keep it, but
      don't silently act on invisible rows later.

## Sort

- [ ] Sortable columns look sortable; direction is indicated with an arrow.
- [ ] Click cycles asc → desc → (optionally) default.
- [ ] Nulls/blanks sort predictably (usually last, both directions).
- [ ] Sorting is server-side once the dataset exceeds a page.
- [ ] In the URL.

## Pagination vs. infinite scroll

- **Pagination** — the user needs position, counts, or to return to a spot.
  Better for tables and admin tools.
- **Infinite scroll** — browsing feeds. Requires: a visible loader at the
  boundary, an end-of-list marker, scroll-position restore on back, and an
  accessible "Load more" fallback. Never put a footer under an infinite list.
- **Load more button** — the safe middle ground.

Either way:
- [ ] Page/cursor in the URL.
- [ ] Page size choice for tables (25/50/100), remembered.
- [ ] Back from a detail view returns to the same page and scroll position.
- [ ] Deleting the last item on page N doesn't strand you on an empty page.

## Append-at-the-bottom lists (feeds, logs, chats)

Any list where new content arrives at the bottom needs sticky-scroll handling and
a **jump-to-latest** button — auto-scroll must yield the moment the user scrolls
up, and offer a way back with a new-item count. The full rules are in
`ai-features.md` → *Scroll & jump-to-latest*; they are not
AI-specific.

## Selection

- [ ] Checkbox column with a header select-all for the current page.
- [ ] If more match than are loaded, offer "Select all N matching" explicitly.
- [ ] Persistent count + a bulk action bar that doesn't cover content.
- [ ] Shift-click range selection on desktop.
- [ ] Escape clears selection.
- [ ] Bulk actions: see `crud.md`.

## Scale

- [ ] Virtualize beyond ~200 rows.
- [ ] Never fetch unbounded — always a limit, always server-side filtering for
      large sets.
- [ ] Sticky header for long tables; sticky first column for wide ones.
- [ ] Keep a max render cap and tell the user when results are truncated.

## Density and responsiveness

- [ ] Tables become cards or a scrollable region on narrow screens — never a
      squashed grid.
- [ ] Column priority: decide what drops first on small screens.
- [ ] Column visibility toggles / reordering for dense admin tables, persisted.
- [ ] Numeric columns right-aligned, text left, consistent decimal places.
- [ ] Dates in one format app-wide, relative with absolute on hover.

## Row-level extras

- [ ] Status shown with icon + text, not color alone.
- [ ] Inline edit, if present, looks editable and has explicit save/cancel or
      autosave with status.
- [ ] Drag-to-reorder: keyboard alternative, `grab/grabbing` cursor, persisted
      order, optimistic with rollback.
- [ ] Expandable rows keep their expanded state on re-render, not on refetch
      necessarily — but don't collapse everything on a poll.

## Quick check

Three things to try before calling it done:

1. Load it with zero rows, one row and ten thousand rows. Is each one usable?
2. Filter, sort, open an item and press Back. Is the list exactly as you left it?
3. Search for something that isn't there. Does it say so and offer a way out?
