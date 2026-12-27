# Auth, sessions, roles, sharing

## Sign up / sign in

- [ ] Clear switch between sign-in and sign-up; don't make users guess which
      they need.
- [ ] `autocomplete` tokens set so password managers work (`username`,
      `current-password`, `new-password`, `one-time-code`).
- [ ] Show/hide password toggle. No paste-blocking. No low max length.
- [ ] Generic failure message for wrong credentials ("Email or password is
      incorrect") — don't reveal which was wrong.
- [ ] But *do* handle "this email signed up with Google" helpfully — point them
      to the right method rather than failing opaquely.
- [ ] Rate limit and lock out after repeated failures, with a clear unlock path.
- [ ] Post-auth redirect returns to where they were trying to go, not the
      dashboard. Validate the redirect target (open-redirect risk).
- [ ] Email verification: resend button with a cooldown, clear state for
      "unverified", and a defined set of what unverified users can do.
- [ ] Password reset: same-message-whether-or-not-the-email-exists, expiring
      single-use token, sign-in after reset, notify the account.
- [ ] OAuth: handle the user cancelling, the popup being blocked, and an email
      that already exists locally (account linking).

## Sessions

- [ ] Session expiry is graceful: a modal offering re-auth in place, preserving
      unsaved work. Never dump a user to the login screen mid-form.
- [ ] "Remember me" or long-lived refresh; don't log people out daily without
      reason.
- [ ] Sign out clears client state completely — no stale cached data from the
      previous account.
- [ ] Multi-tab: signing out in one tab signs out the others.
- [ ] Session list in settings with device/location/last-active and revoke.
- [ ] Sensitive actions re-prompt for password even in an active session.

## Permissions

- [ ] **Authorization is enforced server-side on every request.** Hiding a button
      is UI, not security. Audit for endpoints that trust a client-supplied role
      or object ID (IDOR).
- [ ] The UI reflects permissions: hide what's irrelevant, disable-with-reason
      what's aspirational ("Only admins can invite members").
- [ ] Roles are documented in-product — a table of what each role can do.
- [ ] 403 has a real page: what you'd need, and who to ask.
- [ ] Decide 403 vs. 404 for private resources deliberately (404 avoids leaking
      existence).
- [ ] Guard against the last-admin problem: can't remove, demote, or delete the
      only owner.
- [ ] Role changes take effect immediately in open sessions, or the UI says a
      refresh is needed.
- [ ] Permission checks are centralized, not scattered `if (user.role === …)`
      throughout components.

## Multi-tenant / workspace switching

- [ ] Current workspace always visible; switching is fast and obvious.
- [ ] The workspace is in the URL — links must be unambiguous across workspaces.
- [ ] Data never leaks across tenants: every query is scoped by tenant, enforced
      at the data layer rather than per-endpoint.
- [ ] Switching workspaces clears cached data from the previous one.
- [ ] A user with one workspace shouldn't see switcher UI at all.

## Invites and sharing

- [ ] Invite by email and by link; link invites have expiry and can be revoked.
- [ ] Pending invites are listed with resend/revoke and who invited them.
- [ ] Inviting an existing user just adds them, no duplicate account.
- [ ] Accepting an invite while logged into a different account is handled, not a
      dead end.
- [ ] Share dialog states the access level plainly ("Anyone with the link can
      view").
- [ ] Public/unlisted links: clear indicator that a resource is shared, and
      one-click unshare.
- [ ] Removing access is immediate — including for anyone currently viewing.
- [ ] Notify people when they're given or lose access to something.

## Onboarding

- [ ] The first screen after signup does something useful, not an empty dashboard.
- [ ] Progressive: ask for setup info when it's needed, not all at signup.
- [ ] Skippable, resumable, and not shown again once done.
- [ ] Sample/demo data or a template so the product isn't blank on day one.

## Quick check

Three things to try before calling it done:

1. Copy a link from one account and open it signed in as another. Is it refused by
   the server, not just hidden?
2. Let the session expire with a half-filled form open. Does signing in bring the
   user back to it?
3. Reset a password with an email that has no account. Does the message avoid
   saying so?
