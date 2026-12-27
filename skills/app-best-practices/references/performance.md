# Performance (user-perceived)

Perceived speed, not benchmark speed. Loading-state UX lives in
`feedback.md`, timeouts and retries in `resilience.md`.

## Core Web Vitals

Assessed on **real users at the 75th percentile**, mobile and desktop scored
separately. INP replaced FID as a Core Web Vital in March 2024.

| Metric | Measures          | Good    | Needs work  | Poor    |
|--------|-------------------|---------|-------------|---------|
| LCP    | Loading           | ≤2.5s   | 2.5–4.0s    | >4.0s   |
| INP    | Responsiveness    | ≤200ms  | 200–500ms   | >500ms  |
| CLS    | Visual stability  | ≤0.1    | 0.1–0.25    | >0.25   |

- [ ] **LCP punishes a late hero** — when the largest viewport image or text
      block paints. Gated by TTFB, blocking CSS, or a late-discovered image.
- [ ] **INP punishes every interaction, not the first** — the worst
      click-to-next-paint of the visit. Long tasks and re-render storms land
      here.
- [ ] **CLS punishes movement after the user has started reading.** Unsized
      media, late-injected banners, and font swaps are the usual causes.
- [ ] Diagnostics, not vitals: TTFB good ≤0.8s, FCP good ≤1.8s. A bad TTFB makes
      a good LCP arithmetically impossible.

## Perception thresholds

- [ ] **Under 100ms feels instant** — every click acknowledges inside that
      window, ready or not. Up to 1s still feels connected and needs no spinner.
- [ ] Past **1 second** attention drifts, so show progress. Past **10 seconds**
      people task-switch: give a determinate indicator and let them leave.
- [ ] Animation frames need to render in ~10ms to hold 60fps; the other ~6ms of
      the 16ms budget belongs to the browser.

## Layout stability

- [ ] **Every image, video, iframe, and ad slot has explicit dimensions or an
      aspect-ratio box.** Reserving the space is the whole fix.
- [ ] Never insert content above existing content after paint. Banners and "3
      new items" bars push the page out from under a tapping finger.
- [ ] Reserve space for anything async: skeletons match the final layout's
      dimensions, and error text occupies the row it will appear in.

## Images

- [ ] Serve AVIF with WebP and JPEG fallbacks — AVIF is ~50% smaller than JPEG,
      WebP 25–35%.
- [ ] `srcset` + `sizes` so a phone never downloads a 2000px asset. Cap
      intrinsic width at ~2x the largest rendered size.
- [ ] **Never lazy-load the LCP image.** Mark exactly one above-fold image
      high-priority and leave the rest at default.
- [ ] Everything below the fold is `loading="lazy"` — roughly, eager for the
      first 3–6 images, lazy after.

## Fonts

- [ ] **Self-host WOFF2 and subset to the glyphs you actually use.** A full
      multi-script family is often 10x the bytes you need.
- [ ] `font-display: swap` for body text (FOUT — readable at once, shifts once),
      `optional` where a shift is worse. The `block` default is FOIT: invisible
      text for 3s, forever in Safari.
- [ ] Metric-match the fallback with `size-adjust`/`ascent-override` so the swap
      doesn't reflow and spike CLS.
- [ ] Declare `@font-face` in the document head so fonts are discovered before
      layout, and `preconnect` to any third-party font origin.

## Bundles and code splitting

- [ ] Budget the initial route at **≤170KB compressed JavaScript**. Parse and
      execute cost, not download time, is what hurts on a mid-tier phone.
- [ ] Split at route boundaries first, then at heavy interactive widgets —
      editors, charts, date pickers, map views — loaded on demand.
- [ ] Defer anything not needed for first interaction — analytics, chat, A/B
      frameworks. A third-party script blocking the main thread is your INP
      problem.

## Request patterns

- [ ] **A request that can't start until a component renders started too late.**
      Begin route data at match time (`routing.md`); preconnect to
      critical origins.
- [ ] One request per list, not one per row. N+1 on the client is the same bug
      as N+1 in SQL and more expensive.

## Caching

- [ ] Fingerprinted assets: `Cache-Control: max-age=31536000, immutable`. HTML:
      `no-cache`, so a deploy is visible immediately.
- [ ] `no-store` for anything user-specific or sensitive; a shared CDN cache
      holding one user's dashboard is a breach.
- [ ] `stale-while-revalidate` for data that can be seconds old — instant paint,
      silent refresh. Client caches declare staleness explicitly and invalidate
      on mutation (`navigation-and-state.md`).

## Rendering and the main thread

- [ ] Virtualize past ~200 rows, or ~50 with heavy cells — and paginate too,
      never virtualize an unbounded fetch (`lists-and-tables.md`).
- [ ] **No task over 50ms on the main thread.** Chunk long work, or move
      parsing, diffing, and crypto to a worker.
- [ ] Memoize expensive derived values and stabilize callback identities — a
      fresh object literal per render invalidates everything downstream.
- [ ] Animate only `transform` and `opacity`. Animating width, top, or
      box-shadow forces layout on every frame.
- [ ] Debounce text input 250–300ms before searching; throttle scroll and resize
      to one call per frame. Never both on one signal.

## Perceived speed

- [ ] **Optimistic UI for fast, reversible, likely-to-succeed actions** —
      toggles, reorder, add-to-list. Roll back visibly with an error, never
      silently.
- [ ] Skeletons for known layouts, spinners for unknown shapes, nothing under
      ~200ms (`feedback.md`). A skeleton sized unlike the real content
      is a shift you built on purpose.
- [ ] Render the shell and stream content in rather than holding everything for
      the slowest query.

## Measurement and budgets

- [ ] **Measure on a mid-tier Android over throttled 4G, not a laptop on office
      wifi.** Your dev machine has 5–10x the CPU of the median device.
- [ ] Field data at the 75th and 95th percentiles decides, lab data only
      explains why. A great lab score with bad field data means you tested the
      wrong conditions.
- [ ] Set explicit budgets — initial JS, total page weight, LCP, INP — and
      enforce them in CI so regressions fail the build.
- [ ] **Exceed a budget and there are three options: remove, defer, or raise it
      on the record.** Silently exceeding it is how every slow app got slow.

## Quick check

Three things to try before calling it done:

1. Load the page on a mid-range phone over 4G. When can you first read something
   useful, and when can you tap?
2. Watch the page load without touching it. Does anything jump?
3. Type quickly in the busiest input. Does the text keep up?
