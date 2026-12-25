# Payments and billing

The money flows: checkout, plan changes, dunning, cancellation, webhooks. The
billing *settings screen* is `settings.md`. Regulations vary by
jurisdiction; this is engineering guidance, not legal or tax advice.

## The one architectural rule

- [ ] **Raw card numbers never touch your servers, your logs, or your DOM.** Use
      your provider's hosted page, iframe, or tokenizing element: that is what
      keeps you in PCI DSS v4.0.1 SAQ-A scope rather than audited SAQ-D.
- [ ] You still own script integrity there: SAQ-A eligibility (PCI SSC FAQ 1588)
      assumes you protect the page from malicious scripts, or hold the
      provider's confirmation. Audit every third-party tag on checkout.
- [ ] Never log or send to analytics: PAN, CVV, full expiry. Store the provider
      token, brand, last four, expiry. **CVV is never stored, by anyone, ever.**
- [ ] Assume 3D Secure will trigger. Card payments to EEA and UK issuers fall
      under Strong Customer Authentication, so checkout must handle a challenge
      **mid-payment**: an async "requires action" state, a redirect or modal,
      a resumable flow. Exemptions are the issuer's call, not yours.
- [ ] Off-session charges need a mandate captured during an on-session payment.

## Checkout flow

- [ ] Price, currency, billing period, and the amount charged **today** are all
      visible before the pay button. "Today you pay $0" for a trial, in words.
- [ ] Say whether prices include or exclude VAT/GST/sales tax and recompute once
      country is known — no tax surprises at the last step. State the currency
      code ("$" is ambiguous) and charge in what you displayed.
- [ ] Minimal fields; billing address only where tax or fraud rules need it.
      Wallet methods convert better than card forms — offer them first.
- [ ] Pay button disabled while in flight with a busy state. **Double-charge
      must be impossible** — send an idempotency key.
- [ ] Decline errors are specific — "Your bank declined this card" vs "The card
      number is incorrect" vs "Insufficient funds", never a raw provider code —
      and **keep every other field filled**; retyping a form over one bad digit
      is a top abandonment cause.
- [ ] Trust signals near the button: what happens next, cancellation policy, "no
      charge until X", support contact. Network failure mid-payment resolves to
      the provider's real state, never a guess.

## Plans, upgrades, downgrades

- [ ] Comparison shows what each plan includes *and* what the current one lacks;
      highlight the current plan so nobody buys it twice. Show annual vs monthly
      with the real saving.
- [ ] **Upgrades apply immediately** with a prorated charge; show the exact
      prorated amount before confirming, not "you'll be charged the difference".
- [ ] **Downgrades apply at period end** by default and the UI states the date.
      Immediate downgrade with credit is a deliberate choice, not a bug.
- [ ] A downgrade that breaks limits names what is lost or locked and lets the
      user fix it first. **Never silently delete data** — lock it read-only.
- [ ] Seats: adding prorates now, removing applies at renewal; show the next
      invoice figure. Currency and interval switches need a new subscription.

## Trials

- [ ] Pick card-required or card-free and stick to it; card-free converts worse
      but churns less angrily. The end date is visible wherever the plan is.
- [ ] **Email before the trial converts**, not after — ~7 days and 1 day out,
      with amount, date, and a cancel link. Silent conversion breeds
      chargebacks.
- [ ] At trial end: downgrade to free, lock read-only, or suspend, with a stated
      retention window. One trial per org, enforced server-side.

## Failed payments and dunning

- [ ] Renewal failures are **normal** — expired cards, limits, issuer declines.
      Build the retry ladder before launch, not after the first churn spike.
- [ ] Retry on a decaying schedule over ~2-3 weeks; hammering a hard decline
      burns card-network reputation. Soft declines retry, hard ones ask now.
- [ ] Notify on every attempt, in-app plus email, with a direct
      update-payment-method link — and email before a stored card expires.
- [ ] Define a **grace period and what degrades during it**: read outlives
      write, export outlives all. State the deadline and the terminal state.

## Cancellation and refunds

- [ ] **Cancellation is self-serve, in-app, and takes about as many clicks as
      subscribing did.** No phone calls, no tickets, no "email us to cancel".
      California's ARL (as amended by AB 2863) requires same-medium
      cancellation, and the EU withdrawal button under Directive (EU) 2023/2673
      applies from 19 June 2026 alongside Germany's cancellation button. The US
      FTC click-to-cancel rule was **vacated by the Eighth Circuit in July
      2025**. The FTC asked for comments on a replacement in March 2026, which is
      an early step and not a rule. ROSCA, state ARLs, and deceptive-practice
      enforcement still bite.
- [ ] A retention offer is fine — but the cancel button stays visible and
      working on the same screen. One offer, one screen, no maze.
- [ ] Confirm what cancelling means (access until <date>, no further charges,
      retention), email it, and show cancelled-but-active with a Reactivate.
- [ ] Refunds go back through the provider to the original method with a credit
      note emailed, attached to the original invoice. State the policy up front.

## Invoices, receipts, usage

- [ ] Every charge emails a receipt immediately. Invoice history is
      downloadable and carries your legal entity, address, tax IDs, the
      customer's VAT/tax ID, and per-line tax. A dashboard link is not an
      invoice.
- [ ] Usage-based billing shows **current-period usage and a running estimate at
      all times**, reconciling exactly with the invoice lines — if dashboard
      and bill disagree, users trust neither.
- [ ] **Warn before the overage, not after**: threshold notifications plus an
      optional hard cap. A surprise four-figure invoice is a refund.

## Webhooks are the source of truth

- [ ] **Never grant access, provision a seat, or mark an order paid off a
      client-side success redirect** — it is a UI hint, forgeable and often
      earlier than settlement. Fulfil only on a verified webhook.
- [ ] Verify the signature, reject on failure, timestamp-check to block replays.
- [ ] Handlers are **idempotent, keyed on the provider's event ID**, processed
      IDs persisted — delivery is at-least-once (`resilience.md`).
- [ ] Events arrive **out of order**. Don't apply deltas; compare the object
      version/timestamp and ignore anything older than current state.
- [ ] Return 2xx fast, work async — slow handlers get retried then disabled.
      Log every event, expose a replay tool, reconcile nightly: dropped
      webhooks are the classic silent revenue bug.
- [ ] The success page polls for webhook-confirmed state and says "confirming
      your payment…" rather than asserting a state it cannot see.

## Testing

- [ ] Exercise the provider's test cards on every path: success, decline,
      insufficient funds, expired, 3DS challenge, 3DS failure. Test and live
      keys are environment-scoped and unmixable, with a test-mode banner.
- [ ] Simulate the lifecycle with the provider's test clock — renewal, failed
      renewal, dunning, cancel at period end — and replay bad webhooks in CI.
- [ ] Prices, plan IDs, and tax rates come from config and the server recomputes
      the total. **Never trust an amount sent by the client.**
