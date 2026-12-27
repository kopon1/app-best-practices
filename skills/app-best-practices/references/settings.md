# Settings pages

## What belongs there

Use this as the menu when building or auditing a settings area. Include what
applies; the ordering below is a reasonable default (most-used first).

**Account / Profile**
- Display name, avatar (with crop + remove), username/handle
- Email — change requires verification of the new address; old address is
  notified
- Password change — requires current password; invalidates other sessions (ask)
- 2FA / MFA setup, recovery codes (downloadable, shown once)
- Connected identities (Google/GitHub/SSO); can't disconnect the last one
- Timezone, locale, language, date/number format, week start
- Delete account (type-to-confirm, export first, say what happens to shared work)

**Workspace / Organization** (if multi-tenant)
- Name, slug/URL, logo
- Default settings for new members
- Transfer ownership
- Delete workspace (type-to-confirm, cascades listed)

**Members & Access**
- Invite (by email, by link with expiry), pending invites list with resend/revoke
- Role changes, with a guard against removing the last admin
- Remove member — what happens to their content
- Seat count vs. plan limit
- Domain-based auto-join, SSO enforcement

**Notifications**
- Per-channel (in-app / email / push / Slack) × per-event grid
- Digest frequency (instant / daily / weekly / off)
- Quiet hours, timezone-aware
- Unsubscribe-all, and honoring it
- A "test notification" button is cheap and appreciated

**Appearance**
- Theme: light / dark / **system** (system must be the default)
- Density (comfortable/compact), font size
- Accent color, sidebar layout
- Reduce motion (respect OS setting as the default)

**Integrations / Connections**
- Connect + disconnect, with disconnect warning about what stops working
- Connection status and last sync time; reconnect on expiry
- Per-integration scopes shown honestly

**API / Developers**
- Create key: shown **once**, copy button, name + scopes + expiry
- List keys with last-used, created-by, prefix only
- Revoke (immediate, confirm)
- Webhooks: URL, secret, event selection, delivery log, retry, test-send
- Rate limits and current usage

**Billing**
- Current plan, seats, renewal date, what's included
- Usage vs. limits with a visual
- Payment method, billing email, tax/VAT ID, billing address
- Invoice history, downloadable
- Upgrade / downgrade — downgrade states what is lost, and when it takes effect
- Cancel — effective date, data retention policy, reactivate path

**Data**
- Export (see `import-export.md`) — all my data, machine-readable
- Import
- Trash / archive with restore and purge policy
- Storage used

**Privacy & Security**
- Active sessions/devices with revoke, and revoke-all
- Login history
- Analytics/telemetry opt-out if you collect any
- Audit log (org plans)

**Advanced / Labs**
- Feature flags, beta opt-in
- Reset to defaults (confirm)
- Version/build info + a copy-diagnostics button (huge for support)

## Behavior rules

- [ ] **Decide save semantics and apply them consistently**: instant-apply for
      toggles/preferences (with a "Saved" indicator), explicit Save for forms
      with multiple related fields. Never mix within one section.
- [ ] Every setting change gets confirmation feedback. Silent toggles feel broken.
- [ ] Failed change reverts the control visibly and shows an error.
- [ ] Each section is deep-linkable (`/settings/notifications`), so support and
      docs can link to it.
- [ ] Search across settings once there are more than ~3 sections.
- [ ] Settings that require elevated permission are visible-but-disabled with an
      explanation, or hidden — decide per item; disabled+explained is usually
      kinder.
- [ ] Dangerous settings live in a visually separated "Danger zone" at the bottom.
- [ ] Defaults are sensible enough that a user never has to open settings.
- [ ] Changes apply to open tabs/sessions, or the UI says a reload is needed.
- [ ] Sensitive changes (email, password, 2FA, billing) trigger a notification to
      the account owner.
- [ ] Mobile: sections list → detail, not a cramped desktop layout.
- [ ] Setting labels describe the effect, not the mechanism, and say what the
      default is where non-obvious.

## Quick check

Three things to try before calling it done:

1. Change one setting, leave, and come back. Did it stick, and was it clear when
   it saved?
2. Look for one setting without knowing its name. Can you find it in ten seconds?
3. Change something risky, such as the email address. Is the user asked to prove
   it's them?
