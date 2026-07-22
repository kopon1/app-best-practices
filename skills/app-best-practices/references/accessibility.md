# Accessibility, keyboard, and inclusive defaults

Most of this is also just good UX — keyboard support and clear focus make an app
faster for everyone.

## Semantics first

- [ ] Use the real element: `<button>` for actions, `<a href>` for navigation,
      `<input>` + `<label>`, `<table>` for tabular data, headings in order.
      A `<div onClick>` is a bug — it has no focus, no Enter/Space, no role.
- [ ] One `<h1>` per page; heading levels don't skip.
- [ ] Landmarks: `<nav>`, `<main>`, `<aside>`, `<header>`, `<footer>`.
- [ ] Lists are `<ul>/<ol>`.
- [ ] ARIA only when semantics can't express it — and then correctly. Wrong ARIA
      is worse than none.

## Keyboard

- [ ] Everything interactive is reachable by Tab and operable by Enter/Space.
- [ ] Focus order matches visual order.
- [ ] **Visible focus indicator** on every focusable element. Never
      `outline: none` without a replacement.
- [ ] No keyboard traps — you can always Tab out (except intentional modal traps,
      which Escape releases).
- [ ] Escape closes overlays, cancels inline edits, clears search.
- [ ] Arrow keys within composite widgets (menus, tabs, listboxes, grids); the
      widget is a single tab stop.
- [ ] Skip-to-content link on pages with long nav.
- [ ] Shortcuts don't collide with browser/OS ones, are discoverable (a `?`
      shortcut sheet), and never fire while typing in an input.
- [ ] Common expectations: `Cmd/Ctrl+K` command palette, `/` search, `Esc` close,
      `Cmd/Ctrl+Enter` submit, `Cmd/Ctrl+S` save where a save concept exists.

## Screen readers

- [ ] Every image has `alt` — descriptive, or `alt=""` if decorative.
- [ ] Icon-only buttons have `aria-label`.
- [ ] Form fields are label-associated; errors linked via `aria-describedby`;
      invalid fields marked `aria-invalid`.
- [ ] Dynamic content announced: `aria-live="polite"` for status, `assertive`
      for errors. Toasts and inline save states need this.
- [ ] Loading states announced ("Loading results"), not just visual.
- [ ] Modals: `role="dialog"`, `aria-modal="true"`, labelled by their title.
- [ ] Expandable things expose `aria-expanded`; toggles expose `aria-pressed` or
      use a real checkbox.
- [ ] Sortable table headers expose `aria-sort`.
- [ ] Link text makes sense alone — "Read the pricing guide", not "click here".

## Visual

- [ ] Contrast: 4.5:1 for body text, 3:1 for large text and UI boundaries. Check
      placeholder text, disabled text, and light-gray-on-white — the usual
      offenders.
- [ ] **Never color alone** to convey meaning. Status needs an icon or a word.
      Roughly 1 in 12 men can't distinguish your red from your green.
- [ ] Text zoom to 200% doesn't break the layout. Use relative units.
- [ ] Works at 320px width without horizontal page scroll.
- [ ] Respect `prefers-reduced-motion`.
- [ ] Respect `prefers-color-scheme` for the default theme.
- [ ] No content that flashes more than 3×/second.
- [ ] Don't disable zoom on mobile (`user-scalable=no` is an accessibility bug).

## Touch and pointer

- [ ] Targets ≥ 44×44px with ≥ 8px spacing.
- [ ] No hover-only functionality — touch devices have no hover.
- [ ] Gestures have a button alternative (swipe-to-delete also needs a menu item).
- [ ] Don't place destructive actions adjacent to common ones.
- [ ] Safe-area insets respected on notched devices.

## Quick check

Do these three before calling a feature done — they catch most of the above:

1. Unplug the mouse. Complete the flow with the keyboard only.
2. Zoom to 200%. Does anything overlap or clip?
3. Tab through. Can you always see where you are?
