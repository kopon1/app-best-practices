# Notifications and email

Delivery and lifecycle: which channel fires, what lands in the inbox, and how
not to become noise. The preference grid lives in `../settings/SKILL.md`.

## Choosing the channel

Pick the cheapest channel that does the job; escalate only for the urgent.

| Channel | Cost to user | Use for | Never for |
| --- | --- | --- | --- |
| In-app | None | Activity, mentions, job results | Time-critical alerts |
| Email | Low | Receipts, digests, invites, security | Chat-speed updates |
| Push | High | Time-sensitive, user-addressed | Marketing, digests |
| SMS | Very high | OTP, outage, payment failure | Anything else |
| Webhook | Zero | Machine consumers | Humans |

- [ ] Default to in-app plus email; push and SMS are opt-in escalations.
- [ ] **Every notification answers "what happened, who did it, what do I do
      now"** and deep-links to the object, not a generic dashboard.
- [ ] Never notify users of their own foreground actions — the leading cause of
      "why am I getting this?"

## Transactional vs marketing

- [ ] **Separate templates, consent, sending subdomain, and suppression lists.**
      Mixing them lets one complaint spike torpedo your password resets.
- [ ] Transactional = the user's own action or account state; marketing =
      anything promotional, re-engagement and "we shipped a feature" included.
- [ ] Marketing needs consent (opt-in under GDPR/ePrivacy and CASL, opt-out
      under US CAN-SPAM) plus a **physical postal address, honest From and
      Subject, and a working unsubscribe** — 10 business days by law, 2 in
      practice under provider rules.
- [ ] Transactional mail is exempt from those unsubscribe rules, so **never slip
      a promotion into a receipt** — it reclassifies the whole message.
- [ ] Unsubscribe-all suppresses marketing permanently, in every tool you use.

## The transactional set you owe users

- [ ] Verification: immediate, expires in hours, resendable, says what's gated.
- [ ] Password reset — single-use, short-lived, and it must **not reveal whether
      the address exists** (`../auth-and-permissions/SKILL.md`).
- [ ] Security alerts: new-device sign-in, password change, email change (to
      **both** addresses), MFA changes, API keys. Never preference-gated.
- [ ] Billing: receipts and dunning (`../payments-and-billing/SKILL.md`).
- [ ] Collaboration: invites (who, to what), mentions, assignments, replies.
- [ ] Async job results put the **outcome in the subject**, not "completed".
- [ ] Digests for low-urgency events, plus welcome, dormancy, deletion mail.

## Deliverability

- [ ] **SPF, DKIM, and DMARC on the sending domain, all passing and aligned.**
      Now a hard requirement: mailbox providers enforce it for bulk senders
      (~5,000+ messages/day to their consumer domains), junking or rejecting.
- [ ] DMARC starts at `p=none` with reporting, then tightens once clean.
- [ ] **Send from subdomains**, separate for transactional and marketing, so
      reputation is compartmentalised and the root domain insulated. Warm new
      domains over weeks; a cold blast gets you blocklisted.
- [ ] **One-click unsubscribe (RFC 8058) on every marketing message**:
      `List-Unsubscribe` with an HTTPS URL plus `List-Unsubscribe-Post:
      List-Unsubscribe=One-Click`, acting on the POST alone — no login, no
      confirmation page. Keep a body link live 30+ days too.
- [ ] **Complaint rate is what kills you**: keep it under 0.1%, and at 0.3% you
      are already being filtered. Watch postmaster tools, not open rates.
- [ ] Process bounce webhooks: suppress hard bounces at once and permanently,
      retry soft ones a few times. Twice to a dead address is a hit you chose.
- [ ] Never buy or scrape lists; sunset unengaged addresses after 6-12 months.
- [ ] Reply-to is a monitored mailbox — someone will answer `noreply@` with an
      emergency. Log a message ID per send and show delivery status in support
      tooling, so "did they get it?" is answerable.

## Rendering realities

- [ ] **Ship a plain-text alternative with every HTML email** — filters punish
      HTML-only mail, and some clients render nothing else.
- [ ] Images are blocked by default: the email must work with none loaded.
      `alt` on every image, and **never put the CTA inside an image**.
- [ ] Single column ~600px, tables for layout, inline CSS, no JavaScript.
- [ ] Dark mode inverts colors unpredictably — test it, avoid logos that need a
      white background, and never let color alone carry meaning.
- [ ] **Set the preheader** — left empty, clients show "View in browser" or raw
      markup to everyone. Front-load subjects; mobile truncates them.
- [ ] Tap targets ≥44px, real links, semantic headings, contrast
      (`../accessibility/SKILL.md`). The footer says who you are and why.

## Volume, batching, and timing

- [ ] **Batch bursts** — ten comments in a minute is one notification, not ten.
- [ ] Digest low-urgency events, default daily; never send an empty digest.
- [ ] Rate-limit per user per channel **in the dispatcher**, so no one feature
      can flood anyone.
- [ ] **Respect quiet hours in the user's timezone** and queue to the next
      allowed window. Schedule digests and campaigns in local time, not UTC.
- [ ] **Deduplicate across channels**: one event, one decision, not four sends.
      Seen in-app recently means no email; a tapped push clears the badge and
      drops the email.
- [ ] Deduplicate across actors too — "Ana and 4 others commented", not five.
- [ ] Generation is idempotent on the event ID (`../resilience/SKILL.md`).

## In-app notification center

- [ ] Unread count is accurate, live, clears on read; a lying badge is worse.
- [ ] Explicit mark read, mark unread, **mark all read** — no confirm, but undo.
- [ ] Grouped by time, paginated, filterable by type, with a real empty state
      (`../states/SKILL.md`).
- [ ] **Deep links survive**: a link to a deleted or now-forbidden object lands
      on "this was deleted" or "you no longer have access", never a raw 404.
- [ ] Read state syncs across devices and tabs.

## Push permissions

- [ ] **Never prompt for push on first load.** A cold prompt gets denied, and
      denial is near-permanent — undoing it means a trip to OS settings.
- [ ] Ask in context, behind a soft pre-prompt; fire the OS dialog only on yes.
- [ ] Handle denial gracefully: fall back to email, show how to re-enable.
- [ ] Payloads carry nothing sensitive (they show on lock screens) and a tap
      lands on the exact object.
- [ ] Clear badges and delivered notifications when the item is read elsewhere.

## Testing

- [ ] Non-production environments **cannot send to real addresses.** Route to a
      catch-all or sandbox — a seeded prod dump plus a live sender is how you
      email 40,000 strangers.
- [ ] Preview every template across major clients (especially the worst HTML
      renderer) in light and dark mode, with a long or non-Latin name.
- [ ] Ship a send-me-a-test button per type (`../settings/SKILL.md`).
- [ ] Assert on links: absolute URLs per environment, tokens valid, safe params.
- [ ] Alert on delivery, bounce, and complaint regressions — deliverability
      decays silently, and otherwise you learn about it from a support ticket.
