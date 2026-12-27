# Visual design: spacing, type, color, elevation

How it should actually look. Contrast, focus rings and touch targets live in
`accessibility.md`; hover and loading in `feedback.md`.

## Spacing scale and rhythm

- [ ] **One spacing scale, and nothing off it.** 4 / 8 / 12 / 16 / 24 / 32 / 48
      / 64 / 96, built on 8 with 4 as the half-step for tight interior gaps. An
      arbitrary `padding: 13px` is the commonest source of "it looks off."
- [ ] **Inner padding ≤ outer spacing.** A card with 24px padding inside a 16px
      gap reads as one blob; invert it and the grouping snaps into place.
- [ ] Space between related things < space between groups, at an obvious ratio —
      8 vs 24, not 12 vs 16. Proximity is the cheapest grouping tool you have;
      a border around everything is the most expensive.
- [ ] A heading takes more space above than below, so it binds to the content
      it labels instead of floating between sections.

## Typography

- [ ] **A scale, not ad-hoc sizes.** 6–8 steps at ratio 1.125–1.25: 12, 14, 16,
      18, 20, 24, 30, 36. Body 16px (14px acceptable in dense dashboards; 12px
      is metadata only). Mobile inputs must be ≥16px or iOS zooms on focus.
- [ ] Line length **45–75 characters, ~66 ideal** — `max-width: 65ch` on prose.
      Full-width paragraphs on a 1440px screen are unreadable.
- [ ] Line height 1.5 body, 1.2–1.3 headings, 1.4 UI labels; unitless values.
- [ ] Weight carries hierarchy more cheaply than size — two or three weights
      total, and **never synthesize bold or italic** from a single weight.
- [ ] Numbers in tables or anything that ticks use **tabular figures**, or the
      column jitters (`lists-and-tables.md`).

## Color token architecture

Three layers. Components reference only the middle one.

| Layer | Example | Used by |
|---|---|---|
| Primitive | `blue-600`, `neutral-100` | Only the semantic layer |
| Semantic | `surface`, `text-muted`, `danger` | Components |
| Component | `button-bg-primary` | One component, optional |

- [ ] **No raw hex in components.** A hardcoded `#3B82F6` is why dark mode and
      rebrands cost a week.
- [ ] Name roles, not colors: background / surface / surface-raised /
      surface-sunken, border-subtle / border-strong / border-focus, text-primary
      / text-secondary / text-muted / text-inverse / text-on-accent.
- [ ] State colors ship as **pre-paired sets** — success, warning, danger, info
      each with bg, border and text that already pass contrast together.
- [ ] Interactive states are tokens too (hover, active, selected, disabled), not
      `opacity: 0.7` — that muddies a colored button on any non-white surface.
- [ ] **Color is decorative unless it alone carries meaning** — then it needs
      an icon or word too; red-only "failed" fails ~1 in 12 men. See
      `states.md`.
- [ ] Accent color is reserved for actions and state. If everything is brand
      colored, nothing is primary. One primary button per view.

## Elevation and depth

- [ ] **Elevation is a scale of 3–4 levels, not a shadow per component**: 0
      flat, 1 card, 2 dropdown/popover, 3 modal. Everything floating maps to it.
- [ ] Shadows are two layers — a tight contact shadow plus a wide ambient one —
      at alpha 0.04–0.12. One blurry 50%-black shadow reads as amateur at once.
- [ ] Light comes from one direction: positive Y-offset, never negative, never
      per-component random. Higher levels grow blur *and* offset together.
- [ ] `z-index` follows the same ladder, named (dropdown 1000, sticky 1100,
      modal 1200, toast 1300). A `z-index: 9999` is a future bug report.

## Shape, sizing, density

- [ ] **Radius comes from a scale** (0 / 4 / 8 / 12 / full), consistent by role:
      the same radius on every input, card and button; 1px borders everywhere,
      2px only for focus. Nested radius: inner = outer − padding, or it pinches.
- [ ] Control heights come from a scale too — 28 / 32 / 40 / 48. **An input and
      the button beside it must be the same height.** Mismatched heights in a
      search-plus-button row are the most visible amateur tell there is. One
      density per surface: don't mix a 32px button with a 48px select.

## Alignment and optical adjustment

- [ ] Everything aligns to a shared axis; ragged left edges read as broken.
      Numbers right- or decimal-align, text left-aligns. Never center body text
      or table columns.
- [ ] **Optical centering beats mathematical centering** for icons in circles,
      play triangles, and glyphs with uneven side bearings. Nudge by 1px.

## Icons and imagery

- [ ] One icon family, one stroke weight, one grid (20 or 24px). Mixing filled
      and outline sets in one toolbar is instantly visible. Don't scale a 24px
      icon to 48px and inherit a hairline stroke.
- [ ] Icon size pairs with text: 16px with 14px, 20px with 16px, aligned to the
      text's optical center, not its box.
- [ ] **Every image gets fixed dimensions or an aspect-ratio box**, or loading
      reflows the page.
- [ ] Avatars need a real fallback chain: image → initials on a color derived
      **deterministically from the user ID** → neutral glyph. Never a broken
      image icon, never a color that changes between renders.
- [ ] Shell layout, gutters and page templates: `page-anatomy.md`.

## Dark mode

- [ ] **A separate theme, not an inversion.** Re-map the semantic tokens; never
      `filter: invert()` and never flip lightness algorithmically.
- [ ] Base surface ~8–12% lightness, not `#000`, and body text ~87% white, not
      `#FFF`. Pure black with pure white causes halation — text appears to glow
      and edges vibrate.
- [ ] **Elevation becomes lighter surfaces, not stronger shadows** — roughly
      +4–8% lightness per level. Shadows barely register on dark, so a modal
      that relied on one disappears into the page.
- [ ] Desaturate accents 15–30%; saturated blues and cyans vibrate on dark. You
      usually need a lighter tint of the hue, not the same one.
- [ ] Borders get lighter, not darker, and need more contrast than in light.
- [ ] **Re-check every contrast pair in both themes.** Passing in light proves
      nothing about dark; muted and disabled text is where it always fails.
- [ ] Follow `prefers-color-scheme` by default, allow an override, persist it
      across tabs, and apply it **before first paint** or each load flashes.

## Signs it looks amateur

| Tell | Fix |
|---|---|
| Input and its button are different heights | One control-height scale |
| Gaps of 13, 17, 22px | Snap to the 4/8 scale |
| Everything has equal visual weight | Cut colors, commit to a hierarchy |
| Heavy `0 4px 8px rgba(0,0,0,.5)` shadows | Two layers, alpha ≤0.12 |
| Mixed icon styles or sizes | One family, one grid |
| Nested corners look pinched | Inner radius = outer − padding |
| Several different blues across components | Semantic tokens only |
| Layout jumps as data or images load | Reserve height, aspect-ratio boxes |
| Dark mode is grey-on-grey mush | Re-map tokens, lighten by elevation |

## Quick check

Three things to try before calling it done:

1. Blur the screen or squint. Is the most important thing still the most
   noticeable?
2. List every font size, gray and gap on the page. Are they all from the scale?
3. Switch to dark mode. Can you still read everything and see where cards end?
