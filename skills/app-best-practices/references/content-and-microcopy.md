# Content and microcopy

Deepens the copy rules in `universal.md`. That file says what the rules
are; this one shows what good and bad look like, word by word.

## Voice and tone

- [ ] One voice: pick three adjectives, write them down, hold every string to
      them. Never mix "Your projects" and "My projects" in one navigation.
- [ ] **Tone flattens as stakes rise.** Onboarding can have personality; errors,
      money, security, permissions and data loss are plain and calm. A joke next
      to a failed payment reads as contempt. No humour, exclamation marks or
      mascots in error states, delete confirmations, billing, account recovery
      or anything about a user's own lost work.

## Buttons, actions, headings

- [ ] **Every button names its outcome** as a verb phrase: the label answers
      "what happens when I press this?" Max ~3 words, sentence case, no trailing
      punctuation, never "Click here". One primary button per view.
- [ ] The confirm button repeats the verb from the trigger. If the menu said
      "Archive", the dialog button says "Archive", not "OK".
- [ ] Cancel means "nothing happens" — never put a destructive "Cancel
      subscription" next to a dismissive "Cancel".
- [ ] Headings describe content, not mechanism: "Billing history", not "Data
      table". Someone scanning only headings understands the page.
- [ ] Dialog titles state the action as a question ("Delete project?") with the
      detail in the body. Page title, tab title and breadcrumb agree, and the
      tab carries the record name so open tabs are distinguishable.

| Bad | Better |
| --- | --- |
| OK | Delete 3 files |
| Submit | Send invitation |
| Yes / No | Discard draft / Keep editing |

## Error messages

Three parts, in order: **what happened**, **why** (only if it helps), **what to
do next**. Cut any part that isn't load-bearing, but never cut the third.

- [ ] **Never show a raw error, a bare code or a stack trace.** If support needs
      a reference, put it last and make it copyable: "…(ref: 4f2a)".
- [ ] Never blame the user; the input is wrong, never the person. Passive voice
      is fine here if it avoids "you".
- [ ] The next step is a real action available from where the user is standing —
      a retry button, a link to the setting, a support path. Distinguish "you
      can fix this" from "we broke it, we're on it". Field errors name the field
      and the rule; validation timing lives in `forms.md`.

| Bad | Better |
| --- | --- |
| Error 500 | Couldn't save. We've logged it — try again in a moment. |
| Invalid input | Passwords need at least 12 characters. |
| Something went wrong | Couldn't load invoices. Check your connection. |
| Permission denied | Only admins can delete projects. Ask an admin. |

## Empty states and confirmations

Structure lives in `states.md`; these are the words. **Copy differs by
why it's empty.**

- [ ] **First use**: what it's for, plus one action. "No projects yet. A project
      holds your files, tasks and notes." + "New project".
- [ ] **Filtered to nothing**: name the filter and offer to clear it. "No
      results for 'invoice' in Archived." + "Clear filters".
- [ ] **Cleared by the user**: acknowledge, don't scold — "Inbox zero." **Not
      yet populated**: say when it fills — "Usage appears after your first API
      call." **No permission**: say who can grant it.
- [ ] **Confirmations name the object and the consequence**: "Delete *Q3
      Roadmap* and its 14 tasks? This can't be undone." Never "Are you sure?"
- [ ] Success copy names what happened and how many: "3 members invited", not
      "Success". Prefer undo over a dialog (`undo-redo.md`).

## Labels, helper text, placeholders

- [ ] **A visible label, always.** Placeholder-as-label vanishes on focus and
      fails screen readers (`accessibility.md`).
- [ ] Label = what it is (1–3 words). Helper text = the rule or format, shown
      *before* typing, not after failure. Placeholder = an example value only,
      and the field must work if it's ignored.
- [ ] Bad: label `Name *`, placeholder "Enter your name". Better: label "Full
      name", helper "As it appears on your ID". Say inline why you need
      anything sensitive; mark optional fields when most are required.

## Notifications, toasts, tooltips, onboarding

- [ ] A toast is readable in two seconds: subject plus outcome, no preamble —
      "Invoice sent to acme@example.com". Failures never auto-dismiss.
- [ ] Notifications say who did what to which thing — "Ana commented on *Q3
      Roadmap*" — never "You have a new notification". Email subjects carry the
      whole message: "Your export is ready", not "Update from Acme".
- [ ] Tooltips add information, never restating the visible label. Icon-only
      buttons get a tooltip **and** an accessible name.
- [ ] Explain the benefit, not the mechanism: "Get notified when someone
      replies", not "Enable webhook subscriptions". Tours stay skippable.

## Terminology and style mechanics

- [ ] **Keep a glossary checked in with the code** — one term per concept.
      Decide once: workspace vs. team, delete vs. remove, member vs. user. Use
      the user's word, not the schema's — if the table is `orgs` and users say
      "workspace", the UI says workspace everywhere.
- [ ] Sentence case; no trailing periods on labels, buttons or one-line toasts;
      periods in multi-sentence copy. Serial comma. No ALL CAPS, no `&`.
- [ ] Numerals for all numbers (`3 files`, not `three files`), formatted
      (`1,284`), non-breaking space before units ("10 MB"). Dates as text where
      space allows ("14 Mar 2026") — see `internationalization.md`.

## Writing for scanning, and for everyone

- [ ] Front-load the meaningful word: "Payment failed — card expired", not
      "There was a problem processing your payment because…".
- [ ] One idea per sentence, active voice, present tense. If the paragraph runs
      four lines, it's a list. Expand an abbreviation on first use per screen.
- [ ] Cut every "please", "simply", "just", "easily", "in order to". "Simply" is
      an accusation when the user is stuck.
- [ ] Gender-neutral by default ("they", not "he/she"; not "guys"). No ability
      metaphors ("sanity check", "dummy", "blind to"). Avoid idioms and sports
      metaphors; don't assume the user's country, currency, name or family.

## Never ships

- [ ] Lorem ipsum, `TODO`, `test test`, placeholder names, seeded demo data.
- [ ] Dev-speak: "null", "undefined", "NaN", "Exception", "payload", "endpoint",
      entity IDs, or a raw API error string.
- [ ] "Oops!", "Uh oh!", "Whoops — something went wrong." It says nothing and
      trivialises the user's problem. Same for "An unknown error occurred" as a
      final answer — if it's truly unknown, still say what the user can do.
- [ ] Unformatted counts (`1 items`) or a raw enum (`IN_PROGRESS`) in the UI.

## Quick check

Three things to try before calling it done:

1. Read only the buttons on the page. Can you tell what each one will do?
2. Read every error aloud. Does it say what happened and what to do next?
3. Search the code for "Something went wrong", "Submit" and "TODO". Replace what
   you find.
