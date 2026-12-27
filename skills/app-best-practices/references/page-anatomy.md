# Page anatomy: shell, header, nav, footer

The shell is the part users never mention and always rely on. This is per-page
structure; URL/back/modal behavior lives in `navigation-and-state.md`.

## Header

Left is product-local, right is global. Keep that gradient consistent.

- [ ] **Brand/home on the far left as a real `<a href>`** to the app root — not
      a logo `<div>` with an onClick. Users click logos.
- [ ] Primary nav with a **current-location indicator that isn't color alone**
      (weight + a 2–3px rail or underline). If you can't tell where you are from
      a screenshot, it's broken.
- [ ] Search: an input at ≥640px, an icon below that. Bind `/` and `Cmd/Ctrl+K`.
- [ ] **Exactly one primary action**, and only if it's app-global ("New
      project"). Page-scoped actions belong in the page header, not here.
- [ ] Notifications: count badge, capped ("9+"), cleared on read not on open.
- [ ] Account menu far right: avatar + name → profile, settings, theme, help,
      sign out. Sign out last and separated.
- [ ] Workspace/org switcher beside the brand, labelled with the **current**
      workspace. A switcher that doesn't say what's selected is just a menu.

Does **not** belong: a second primary action, page-specific filters, a second
search, marketing links inside an authenticated app, anything whose meaning
changes per route, or a promo banner that shoves the layout down on load.

## Sticky vs static

| Case | Choose |
|---|---|
| Long content, nav used often | Sticky |
| Short, focused, single task | Static |
| Mobile | Slim sticky (48–56px) or hide-on-down/show-on-up |

- [ ] Sticky height is **fixed and known**, and every `scroll-margin-top` and
      anchor jump offsets by it. Anchors landing under the header is the classic
      bug. Cap it at ~64px desktop / ~56px mobile; more is rented screen.
- [ ] Border/shadow appears **only once scrolled**, so a page at rest is flat.
- [ ] Never stack three sticky bars (header + breadcrumb + toolbar). Two max.

## Mobile header and nav

- [ ] Primary destinations go in a **bottom tab bar, 3–5 items, always
      visible**. Features buried in a hamburger get found 30–50% less often.
- [ ] Overflow past 5 goes to a "More" tab. A drawer is for *secondary* nav
      only: focus trapped, Escape and backdrop close, body scroll locked.
- [ ] Mobile top bar: back-or-menu, one-line truncated title, at most one
      action icon. Respect safe-area insets on any bottom bar.

## Sidebar

- [ ] Group and label once past ~7 items; a flat list of 15 links is unusable.
- [ ] Current item highlighted and its group **auto-expanded on deep link** —
      arriving at a nested route with collapsed nav is disorienting.
- [ ] Collapse to icons-only, never to nothing, and then every item needs a
      tooltip (`feedback.md`). Persist the state per user.
- [ ] ~240–280px expanded, ~56–64px collapsed; if resizable, persist and clamp.
      It scrolls independently, with pinned items (switcher, user) outside it.
- [ ] Below ~1024px it becomes an overlay drawer, not a squeezed column. Content
      never drops under ~320px usable width.

## Breadcrumbs

- [ ] Use at 3+ levels; two levels wants a back link, not a trail. Ancestors
      are links, the current page is plain text.
- [ ] Truncate the **middle** into an overflow menu, never the first or last
      crumb. Ellipsize long names ~24 chars with the full name on hover. On
      mobile, collapse the whole trail to a single "← Parent" link.

## Page header zone

- [ ] `<h1>` is the record's real name and matches `<title>` and the last
      crumb, plus one metadata line — status, owner, updated. Not a paragraph.
- [ ] **Primary action top-right, aligned to the `<h1>`.** Secondary actions to
      its left; rare or destructive ones in an overflow menu.
- [ ] It stays reachable as the list scrolls (sticky, or repeat in the empty
      state).
- [ ] Mobile: full-width button under the title or a FAB — never a 24px icon
      squeezed into a corner.

## Toolbars and filter bars

- [ ] Fixed order everywhere: search, filters, sort, view mode, bulk actions.
- [ ] Active filters are **visible removable chips with "Clear all"**. An
      invisible filter is why the user thinks their data vanished. Filter state
      belongs in the URL (`navigation-and-state.md`).
- [ ] Mobile: one "Filters (2)" button opening a sheet with Apply and Reset.
- [ ] It renders disabled — not absent — during loading and empty states,
      or the feature looks missing.

## Footers

Marketing footer: sitemap columns, contact, social, legal (privacy, terms),
copyright with the current year, language/region switcher. In-app footer:
usually **none** — at most one thin line with version/build, status, support,
legal. Never put navigation there — but legal links must stay reachable
in-app somewhere (account menu or settings) even with no footer at all.

- [ ] A fixed bottom bar is only for a real action (save, checkout), and sits
      above the mobile keyboard, never under it.

## Skip links and landmarks

- [ ] **Skip-to-content is the first focusable element**, hidden until focused,
      and must actually move focus (target needs `tabindex="-1"`).
- [ ] Correct landmarks: `header`, `nav`, exactly one `main`, `aside`, `footer`
      (`accessibility.md`). Second skip link to nav on sidebar apps.
- [ ] Route change moves focus to the page heading and announces the new
      title, or screen-reader users stay parked on the old page.

## Templates and states inside the shell

- [ ] Reuse a small set of templates (list, detail, form, settings). Two list
      pages with different gutters, header heights or action placement is the
      loudest tell of an unfinished app.
- [ ] Max-width ~1200–1440px for dashboards, ~65–75ch for prose, and center the
      excess. Gutters 16px mobile / 24px tablet / 32px+ desktop.
- [ ] **Loading, empty and error states replace the content region only** — the
      shell, nav, breadcrumb and title stay. A full-screen spinner that eats the
      nav destroys the sense of place, and skeletons must match the template's
      real geometry so nothing shifts on load.
- [ ] Full-page states (404, 403, offline) keep the header so users can leave.
      See `states.md`.

## Reachable at every breakpoint

From 320px to ultrawide, non-negotiable: home/brand, search, the current page's
primary action, account and sign-out, notifications, and every primary
destination. If any of those exist only above 1024px, mobile is a worse app.

## Quick check

Three things to try before calling it done:

1. Cover the content area. Can you still tell where you are and how to leave?
2. Shrink the window to 320px. Can you still reach every item in the navigation?
3. Open a page with almost no content and one with a lot. Does the footer sit
   right in both?
