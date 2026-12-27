# Legal & compliance surfaces

The legal obligations that show up as product work: consent UI, rights requests,
retention, disclosures, footers. Rules diverge — the EU/UK model is
consent-before-processing, the US model is notice-and-opt-out — so build for the
stricter one or geo-vary deliberately.

## Baseline — cookies and consent

- [ ] **No non-essential cookie, pixel, SDK or local-storage write fires before
      consent** in the EU/UK. A banner that appears while analytics already ran
      is theatre; check what the tag manager loads on first paint.
- [ ] **Reject is as easy as Accept — same layer, same visual weight.** A big
      coloured "Accept all" beside a grey text link invalidates consent; CNIL
      fined Google €325M and Shein €150M in September 2025 over banner design.
- [ ] Granular categories (necessary / functional / analytics / advertising),
      everything but strictly necessary **off by default**, nothing pre-ticked.
- [ ] Withdrawing is as easy as giving: a persistent link that reopens
      preferences and actually clears the cookies it dropped.
- [ ] **Log every consent decision**: timestamp, categories, version, source.
- [ ] Re-prompt when purposes or vendors materially change, and expire consent
      (6–13 months is the common supervisory-authority expectation).
- [ ] Consent-or-pay needs an equivalent free alternative (EDPB 08/2024).
- [ ] UK divergence: the Data (Use and Access) Act 2025 added PECR consent
      exceptions from 5 February 2026, including analytics used purely for
      aggregate statistics — but anything shared for advertising still needs
      consent, and PECR fines now reach UK GDPR levels (£17.5M / 4%).
- [ ] US divergence: opt-out, not opt-in. Surface "Do Not Sell or Share My
      Personal Information" and **honour the Global Privacy Control** signal,
      now required in California, Colorado, Connecticut, Delaware, Maryland,
      Minnesota, Montana, New Jersey, New Hampshire, Oregon and Texas —
      California's 2026 rules also require confirming the opt-out was processed.
      Twenty-odd state laws are live; don't hard-code "California only" logic.

## Baseline — policies, terms, and the footer

- [ ] Privacy policy, terms and cookie policy reachable from **every page footer
      without logging in**, each at a stable URL, and linked again at the point
      of collection — signup, checkout, newsletter.
- [ ] Terms acceptance is an affirmative act — pre-ticked boxes and "by
      continuing you agree" are weak-to-invalid in the EU. Record **who accepted
      which version, when**.
- [ ] Material changes are notified in advance, in-product and by email, with an
      effective date and a summary. New purposes need fresh consent.
- [ ] Footer also carries: legal entity name, registered address and company
      number where required (EU imprint rules), cookie preferences, the US
      opt-out link, an accessibility statement, a security contact, and an
      Article 27 representative if you target the EU/UK from outside it.
- [ ] Publish a subprocessor list with change notifications, and a signable DPA.

## Baseline — data subject rights as product features

| Right | Product surface | Clock |
|---|---|---|
| Access / portability | Self-serve export, machine-readable | GDPR 1 month (+2), CCPA 45 days (+45) |
| Deletion | Account-close flow + request form | Same |
| Correction | Editable profile and records | Same |
| Opt out of sale/share | Footer link + GPC | 15 business days (CA) |
| Opt out of ADMT / profiling | Setting on the AI feature | Varies |

- [ ] **Deletion must propagate**, not just flip a flag: primary store, search
      index, caches, analytics, email/CRM vendors, logs, backups. Document the
      backup story ("purged on restore, expires in N days"), don't dodge it.
- [ ] Verify identity proportionately, without collecting more data than you
      already hold, and support authorised-agent requests where required.
- [ ] Log every rights request, decision and completion date; regulators ask.
- [ ] Retention is documented per data class with an actual period. "Keep
      forever" is not a policy; minimisation is a legal duty in the EU.
- [ ] Account deletion has a stated grace window and an undo path; the flow and
      export-before-delete live in `destructive-actions.md`.

## Baseline — marketing, email, and age

- [ ] Consent basis varies: **CASL (Canada) requires express opt-in** before
      commercial messages; **CAN-SPAM (US) is opt-out** but demands a working
      unsubscribe honoured within **10 business days**; EU ePrivacy is opt-in
      with a narrow existing-customer soft opt-in.
- [ ] Unsubscribe is one click, needs no login, and never routes to "email us to
      be removed". Suppression lists are permanent.
- [ ] Marketing consent is separate from account creation — no bundled tick —
      and transactional mail must not smuggle in promotion. Sender identity, a
      postal address and honest subject/from lines are required, and preferences
      are per-stream (`settings.md`).
- [ ] Under-13 US users trigger COPPA: verifiable parental consent, a **written
      retention policy with a stated period**, and the amended Rule's widened
      personal-information definition (biometrics, IDs, voice) — in force since
      22 April 2026.
- [ ] Where a service is likely to reach minors, self-declared age is not enough
      in the UK: the Online Safety Act has required "highly effective age
      assurance" since July 2025, with active Ofcom enforcement. US state and
      age-appropriate-design codes add overlapping duties.
- [ ] Age gates are neutral — ask, don't prompt the lie — and don't store a
      birth date when a boolean answers the question.

## Baseline — accessibility and AI disclosure

- [ ] **Accessibility is a legal obligation.** The European Accessibility Act
      has applied since 28 June 2025 to consumer e-commerce, banking, transport,
      ebooks and more. The standard behind it, EN 301 549, moved to WCAG 2.2 in
      v4.1.1 (September 2026). That version only gives a presumption of
      conformity once it is cited in the Official Journal, so check its status —
      but **build to WCAG 2.2 AA now**; it also covers the 2.1 AA that US ADA
      Title III claims lean on. Publish an accessibility statement with a working
      feedback channel. See `accessibility.md`.
- [ ] **Selling to US state or local government, public schools or universities?**
      ADA Title II requires their web content and mobile apps to meet WCAG 2.1
      AA, including what vendors provide. The dates moved back a year: 26 April
      2027 for populations of 50,000 or more, 26 April 2028 for smaller entities
      and special districts. Expect it in the contract before then.
- [ ] **EU AI Act Article 50 transparency has applied since 2 August 2026**: tell
      users when they are interacting with an AI system, mark AI-generated or
      manipulated content machine-readably, label deepfakes. The extra time to
      add marking to systems already on the market **ended on 2 December 2026**,
      so an older product is no longer exempt. Some US states require bot
      disclosure separately.
- [ ] Automated decisions with significant effects need notice, an explanation
      path and opt-out or human review — GDPR Article 22, and California's ADMT
      regulations effective 1 January 2026.
- [ ] Say plainly whether customer data trains models, and give an opt-out.
      Silence is the trust failure. See `ai-features.md`.

## Advanced

- [ ] Consent state is a first-class server-held record keyed to user or device
      and replicated downstream — not a cookie the browser can lose.
- [ ] A data map — every field, purpose, lawful basis, retention, processor —
      plus retention jobs that provably run. Everything above depends on it.
- [ ] Records of processing and DPIAs for high-risk processing; larger
      California businesses also face CCPA risk assessments and annual
      cybersecurity audits phasing in from 1 January 2026.
- [ ] Breach notification runbook with clocks pre-written — GDPR is 72 hours to
      the supervisory authority. See `security.md`.

---

This is engineering guidance, not legal advice. Obligations vary by
jurisdiction, sector, company size and how you process data, and the dates above
move. Have counsel review anything you ship that relies on it.

## Quick check

Three things to try before calling it done:

1. Refuse all optional cookies, then check the network tab. Did any tracker still
   load?
2. Find how to delete an account and download its data, starting from the home
   page. Can a user do it alone?
3. Unsubscribe from a marketing email. Does it work without signing in?
