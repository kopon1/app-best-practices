# Routing and rerouting

The routing layer itself: URL shape, redirects, guards, route data. URL-as-state
and back-button behavior live in `navigation-and-state.md`.

## URL design

- [ ] Plural nouns, hierarchical, lowercase, hyphenated. Verbs belong in the
      HTTP method, never in `/getProject`.
- [ ] **Path expresses identity and hierarchy; query expresses a view of it.**
      `/projects/42` is a thing, `?status=open` is a view of many. Backwards,
      and nothing caches or shares.
- [ ] The fragment never reaches the server — in-page anchors only, nothing the
      backend must read.
- [ ] Nothing sensitive in a URL — it lands in server logs, `Referer` headers,
      analytics, and screenshots.

## IDs, slugs, and renames

- [ ] Prefer `/{id}/{slug}`: the ID resolves, the slug is decoration and may
      rot.
- [ ] **A stale slug 301s to the canonical one, it does not 404.** Resolve by
      ID, compare, redirect on mismatch. Bare slugs need a slug-history table or
      renaming is link rot.

## Nested layouts and code splitting

- [ ] Layout hierarchy mirrors URL hierarchy: sibling navigation re-renders the
      leaf only, and the shell must not remount.
- [ ] **State that must survive sibling navigation — scroll offset, open panels,
      in-flight uploads — lives in a layout that does not unmount.**
- [ ] Split at route boundaries first; keep shared dependencies in a common
      chunk so routes don't re-ship the same library.
- [ ] Prefetch the next route's chunk on hover or focus, capped at a handful,
      never on save-data or slow connections.
- [ ] A chunk that 404s because a deploy rotated its hashed filename mid-session
      must offer a reload, not a blank screen.

## Guards, auth races, and redirect-after-login

- [ ] **Never render a protected route in an unknown auth state.** Loading,
      authenticated and anonymous are three states: collapsing loading into
      anonymous causes the login-flash, into authenticated it leaks content.
      Hold a neutral shell until auth resolves.
- [ ] Capture the attempted URL, send to login, return there. Dropping it and
      landing users on a dashboard is the most common auth-flow bug.
- [ ] **Validate that return URL: same-origin, relative, no protocol-relative
      `//evil.com`, no nested encoded redirect.** An unchecked `?next=` is an
      open redirect and a phishing primitive.
- [ ] Guards run server-side too; a client guard is UI convenience, not access
      control (`auth-and-permissions.md`).
- [ ] Permission denied renders an explanatory 403, not a silent bounce home
      that leaves the user clicking the same link forever.

## Redirects

| Code | Meaning            | Method kept | Use for                      |
|------|--------------------|-------------|------------------------------|
| 301  | Moved permanently  | No (→GET)   | Legacy permanent GET moves   |
| 302  | Found, temporary   | No (→GET)   | Legacy temporary; avoid new  |
| 303  | See other          | Forced GET  | POST → result page (PRG)     |
| 307  | Temporary          | **Yes**     | Temp moves, POST-safe        |
| 308  | Permanent          | **Yes**     | Permanent moves, POST-safe   |

- [ ] **Browsers cache permanent redirects, sometimes indefinitely. Never
      301/308 anything reversible** — experiments, maintenance, flags, locale
      guesses, `/login` bounces.
- [ ] Post/Redirect/Get after every form submission: 303 to a result URL so back
      and refresh cannot resubmit.
- [ ] **Zero-hop rule: every redirect entry points at the final destination.** A
      rule whose target is already someone's source silently builds a chain;
      flatten transitively on each edit.
- [ ] Assert source ≠ target after normalization — the classic infinite loop is
      a trailing-slash rule fighting a case rule.
- [ ] Pick one trailing-slash convention and enforce it in links, sitemap,
      canonical, and a 308. Root `/` is exempt — it cannot be stripped.
- [ ] Normalize once at the edge in a fixed order — scheme, host, case, trailing
      slash, query. Normalizing at several layers is how loops get born.

## Not-found and error routes

- [ ] **404** — doesn't exist, or you won't say. **410** — existed, deliberately
      gone, not coming back. **403** — exists, not yours.
- [ ] Never return 200 with not-found content. Soft 404s break crawlers, uptime
      monitoring, and link checkers alike.
- [ ] 404-vs-403 is a leak-versus-clarity call: 404 for private multi-tenant
      data, 403 where requesting access is plausible.
- [ ] Catch-all routes match last and never swallow real ones. A fetching
      catch-all must separate "not found" from "backend down".

## Migration and canonical URLs

- [ ] A restructure ships an enumerated old→new map, not a regex and optimism.
      Unmapped URLs go to a relevant parent, never the homepage.
- [ ] Keep permanent redirects **indefinitely** — they are the contract with
      every external link that ever pointed at you.
- [ ] One absolute `rel="canonical"` per page, self-referencing and agreeing
      with your redirects; link internally to canonical URLs only, and ignore
      `?utm_*` when canonicalizing.

## i18n and multi-tenant routing

- [ ] Locale in the path (`/en-gb/pricing`) is the default. Cookie- or
      header-only locale is invisible to caches and crawlers.
- [ ] **Never hard-redirect on `Accept-Language` or IP.** Detect, offer,
      remember the choice; a permanent auto-redirect traps people in the wrong
      language. Switching locale stays on the current page; emit `hreflang` plus
      `x-default`.
- [ ] Subdomain tenancy buys isolation and per-tenant cookies at the cost of
      wildcard DNS and TLS; path tenancy is simpler but shares an origin. Never
      both.
- [ ] **Every route resolves the tenant server-side and re-authorizes against
      it.** A client-held "current workspace" disagreeing with the URL is a
      cross-tenant leak.

## Route-level data and errors

- [ ] Data loading starts when the route matches, not when the component mounts
      — mount-triggered fetching serializes render and fetch into a waterfall
      (`performance.md`).
- [ ] Every route defines four outcomes: loading, empty, error-with-retry,
      not-found (`states.md`).
- [ ] Error boundaries are per-segment so one failed panel doesn't blank the
      shell, and reset on navigation — a sticky error is a dead app.
- [ ] Cancel in-flight route loads on navigation; a late response must not paint
      over the new route (`resilience.md`).
- [ ] Scroll: new route to top, back/forward restores the prior offset once
      content is measurable, same-route param changes preserve it.
- [ ] Route changes move focus to the new main heading and announce it — an SPA
      navigation is otherwise silent (`accessibility.md`).

## Quick check

Three things to try before calling it done:

1. Type a wrong address. Does the page help, and does it return a real 404 status?
2. Open a protected link while signed out, then sign in. Do you end up at that
   link?
3. Rename something that has its name in the address. Does the old link still
   work?
