# Forms, validation, and input

## Structure

- [ ] Every input has a real, persistent `<label>`. Placeholder is not a label —
      it disappears exactly when the user needs it.
- [ ] Logical tab order; `autofocus` on the first field of a dedicated form page
      (not inside a page with other content).
- [ ] Enter submits single-input forms; `Cmd/Ctrl+Enter` submits textareas.
- [ ] Correct input types and `autocomplete` tokens (`email`, `tel`, `url`,
      `new-password`, `one-time-code`, address tokens). This drives mobile
      keyboards and password managers.
- [ ] Required vs. optional marked — mark whichever is rarer, consistently.
- [ ] Helper text for anything non-obvious *before* the user gets it wrong
      (password rules, format, what it's used for).
- [ ] Group related fields; long forms get sections or steps.
- [ ] Ask for as little as possible. Every field is a chance to abandon.

## Validation

- [ ] **Validate on blur, not on every keystroke** for the first pass. Once a
      field is invalid, re-validate on change so the error clears as they fix it.
- [ ] Never show an error for a field the user hasn't touched yet.
- [ ] Errors are specific and actionable: "Password needs at least 8 characters"
      not "Invalid password".
- [ ] Error text sits adjacent to the field, is `aria-describedby`-linked, and
      the field gets `aria-invalid`.
- [ ] Never use color alone — icon or text too.
- [ ] On failed submit: focus the first invalid field and scroll it into view.
- [ ] Summarize at the top for long forms ("3 fields need attention", each a link).
- [ ] Server-side validation is authoritative and its errors map back to fields.
      Client validation is UX only.
- [ ] Trim whitespace; normalize emails; be permissive on input formats (phone
      numbers, card numbers with spaces) and normalize server-side.
- [ ] Positive confirmation for slow/async checks (username availability) with a
      loading indicator, debounced.

## Submission

- [ ] Submit disabled while in flight, with a busy label ("Saving…").
- [ ] Double-submit impossible.
- [ ] Success: clear feedback, and the form either resets, closes, or navigates —
      deliberately, not accidentally.
- [ ] **Failure keeps every value the user entered.** Non-negotiable. This
      includes after a 500, a network drop, and a session expiry.
- [ ] Slow submits (>2s) show progress; very slow ones let the user leave.
- [ ] Passwords aren't cleared on unrelated validation errors.

## Unsaved changes

- [ ] Dirty state tracked (compare to initial values; a field typed and untyped
      back is *not* dirty).
- [ ] Guard on: in-app navigation, modal close, backdrop click, Escape, tab
      switch within the app, and browser unload (`beforeunload`).
- [ ] Dialog offers three paths where it makes sense: **Save**, **Discard**,
      **Cancel**. Not just OK/Cancel.
- [ ] Don't prompt when nothing changed.
- [ ] Consider draft persistence (localStorage/server) for long forms — recover
      on return and tell the user you did.

## Autosave

- [ ] Debounce (~500ms–2s) and also save on blur.
- [ ] Visible status: "Saving…" → "Saved" with a timestamp. Never invisible.
- [ ] Failure keeps the local value, shows a warning, retries with backoff, and
      warns before unload if unsaved.
- [ ] Don't mix autosave and an explicit Save button — pick one per form.
- [ ] Autosave + validation: save valid partial state, don't block on
      incompleteness, but mark the record incomplete if that matters.

## Multi-step / wizards

- [ ] Step indicator with total ("Step 2 of 4") and which are done.
- [ ] Back preserves everything; forward re-validates.
- [ ] Each step is its own URL where possible so refresh/back works.
- [ ] Validate per step, not all at the end.
- [ ] Review step before an irreversible finish.
- [ ] Progress survives refresh for anything longer than 2 steps.

## Specific inputs

- [ ] **Password** — show/hide toggle, strength only if you enforce it, no
      paste-blocking, no arbitrary max length, `new-password` autocomplete.
- [ ] **Email** — don't over-validate with a strict regex; check for obvious
      typos in common domains if you like, but never block.
- [ ] **Search** — debounced, clear (×) button, Escape clears, results count.
- [ ] **Select** — searchable past ~8 options; supports keyboard; has a clear
      option if optional; shows the current value clearly.
- [ ] **Date** — accepts typed input as well as a picker; timezone-explicit;
      relative shortcuts (Today, Tomorrow) where useful.
- [ ] **File** — see `import-export.md`.
- [ ] **Numbers** — no spinner-only entry; allow typing; validate range with a
      helpful message; formatted on blur.
- [ ] **Textarea** — auto-grow or resizable; character counter only if there's a
      hard limit, and it warns before it blocks.
- [ ] **Toggles** apply immediately (with feedback) or are part of a form with
      Save — decide and be consistent; never ambiguous.

## Quick check

Three things to try before calling it done:

1. Fill the form with mistakes and submit. Does focus go to the first problem,
   with the rest of the input kept?
2. Fill it using only autofill and the Enter key. Does it work?
3. Start typing, then press Back. Is there a warning, or is the draft saved?
