# Empty, error, and edge states

## Empty states

There are four kinds and they need different copy. Using the same "No data" for
all of them is the tell of an unfinished app.

**1. First run / never had data**
- Explain what goes here and why it's useful.
- Primary CTA to create the first one.
- Optional: sample data, a template, or an import path.
- This is a marketing surface. It's the screen a new user sees most.

**2. Cleared by the user (all done)**
- Positive framing: "Inbox zero", "No open issues".
- Don't push a CTA to make more work.

**3. No results for a filter/search**
- Echo the query: `No results for "widgets"`.
- Offer: clear filters, broaden search, check spelling.
- **Never** show the first-run CTA here — it implies the data doesn't exist when
  it's just filtered out.

**4. Empty because of permissions**
- Say so: "You don't have access to any projects yet. Ask an admin for access."
- Don't show a create CTA the user can't use.

Checklist:
- [ ] Right variant for the right cause.
- [ ] An action, not just a sentence.
- [ ] Illustration/icon optional; copy is mandatory.
- [ ] Doesn't collapse the layout — keeps the page structure.

## Error states

- [ ] Human explanation of what failed, at the right scope (field / section /
      page).
- [ ] **Retry** action wherever a retry is possible.
- [ ] A way out that isn't the back button (link home, back to list).
- [ ] Distinguish the causes — they need different copy and different actions:
      - Offline / network
      - Timeout (retry usually works)
      - 401 → re-auth, and preserve what they were doing
      - 403 → "You don't have permission", who to ask
      - 404 → "This doesn't exist or was deleted"
      - 409 → conflict, someone else changed it, show a merge/reload path
      - 422 → validation, map to fields
      - 429 → rate limited, say when to retry
      - 5xx → our fault, retry + support path
- [ ] A support handle for unrecoverable errors: an error ID/correlation ID the
      user can copy, or a contact link. Log the real error.
- [ ] Don't leak stack traces, SQL, internal hostnames, or raw provider messages.
- [ ] Error boundaries around independent regions so one widget can't blank the
      page. The boundary has a retry.

## Offline / connectivity

- [ ] Detect and show a persistent, non-modal offline banner.
- [ ] Queue or block writes deliberately — decide which, and tell the user.
- [ ] Preserve in-progress input across the disconnection.
- [ ] Auto-retry on reconnect, and confirm what synced.
- [ ] Reads fall back to cache where sensible, labeled as possibly stale.

## Partial and degraded states

- [ ] One failed section renders its own error; the rest of the page works.
- [ ] Bulk operations report per-item outcomes.
- [ ] Optional/secondary data (avatars, analytics, previews) failing must never
      block primary content.
- [ ] Feature-flagged or unavailable subsystems degrade with an explanation, not
      a broken widget.

## Boundary and content edge cases

Test every list/detail view against these:

- [ ] Very long strings — names, emails, titles, URLs. Truncate with ellipsis +
      full value on hover/title. Never let one long word break the layout.
- [ ] Zero, one, and many (1 vs. 2 vs. 10,000). Pluralization is correct,
      including "1 item".
- [ ] Missing optional fields — no "undefined", no empty gaps; show "—" or hide
      the row.
- [ ] Null vs. zero are visually distinct where it matters.
- [ ] Non-Latin scripts, RTL text, emoji, and names with apostrophes/hyphens.
- [ ] Extreme numbers — huge, negative, decimal precision.
- [ ] Old and future dates; timezone correctness; "in 3 days" vs "3 days ago".
- [ ] Deleted/orphaned references ("Unknown user" not a crash).
- [ ] Very small viewport and very large viewport.
- [ ] Slow connection (throttle and look at it once).
- [ ] Content that arrives out of order.

## Quick check

Three things to try before calling it done:

1. Open the screen with a brand new account. Does it say what to do first?
2. Make the main request fail. Is there a message and a way to try again?
3. Put a 200-character name with no spaces in it. Does the layout hold?
