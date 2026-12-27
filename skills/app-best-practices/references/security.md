# Application security

The security a product engineer owns. Anchored to OWASP Top 10:2025 — Broken
Access Control still #1, Security Misconfiguration #2, Software Supply Chain
Failures new at #3, SSRF folded into access control — and ASVS 5.0 (verify at
L2 for anything holding personal or business data).

## Baseline — authorization

- [ ] **Every request re-checks authorization server-side.** A hidden button is
      not a permission check. Nor is a disabled menu item or a route guard.
- [ ] Authorize the *object*, not the endpoint. `GET /invoices/8842` must verify
      that invoice belongs to the caller's tenant — the classic IDOR.
- [ ] Enforce at the data layer where you can: scoped queries that *cannot*
      return another tenant's row beat an `if` an engineer can forget to write.
- [ ] Object-, field- and function-level are three checks. Reading an order does
      not entitle you to its `internal_notes` or to `POST /orders/8842/refund`.
- [ ] Bind request bodies to an explicit field allowlist. Spreading untrusted
      JSON into a model is how `role: "admin"` gets set.
- [ ] Deny by default — a new endpoint with no policy attached should 403, not
      200. Test for it; this is the failure that ships silently.
- [ ] Sign-in, session UX, roles and invites: `auth-and-permissions.md`

## Baseline — injection and output encoding

- [ ] **Parameterized queries everywhere.** Concatenated SQL is a defect even
      when the input "can only be a number" — same for NoSQL operators, LDAP
      filters and ORM raw fragments.
- [ ] Contextual encoding: HTML body, attribute, URL, JS string and CSS escape
      differently. Frameworks do this by default; the bugs live in the escape
      hatches (`dangerouslySetInnerHTML`, `v-html`, `|safe`, raw `innerHTML`).
      Sanitize user-supplied HTML with an allowlist parser server-side — not by
      regex, not client-side only.
- [ ] Allowlist the scheme of user-supplied URLs — an `href` accepting
      `javascript:` or `data:` is XSS — and `rel="noopener noreferrer"` any
      `target="_blank"` you don't control.
- [ ] Treat LLM output as untrusted input: never render it as markup
      unsanitized, never let it reach a shell, query or privileged tool call
      unvalidated (`ai-features.md`).

## Baseline — headers and transport

- [ ] **HTTPS only**, with `Strict-Transport-Security`, `max-age` of a year or
      more, and `includeSubDomains`. `preload` is effectively irreversible.
- [ ] `Content-Security-Policy`: nonce- or hash-based with `strict-dynamic`,
      plus `object-src 'none'` and `base-uri 'self'` — host-allowlist CSPs are
      widely bypassable. Roll out in `-Report-Only` first. Pair with
      `X-Content-Type-Options: nosniff` on every response, no exceptions.
- [ ] Framing: `frame-ancestors` in CSP, plus `X-Frame-Options: DENY` for old
      clients. Clickjacking matters wherever one click destroys or moves money.
- [ ] `Referrer-Policy: strict-origin-when-cross-origin` or tighter — URLs
      holding tokens or IDs leak through `Referer` otherwise.
- [ ] `Permissions-Policy` disabling what you don't use (camera, mic, geo,
      payment). `X-XSS-Protection` is dead: send `0` or omit it.
- [ ] CORS uses an explicit origin allowlist. `*` with credentials is invalid;
      reflecting `Origin` unvalidated is the same bug with extra steps.

## Baseline — sessions, cookies, CSRF, rate limiting

- [ ] Session cookies: **`HttpOnly`, `Secure`, `SameSite=Lax`** minimum, plus a
      `__Host-` prefix where possible. `SameSite=None` requires `Secure`, and
      cross-site cookies increasingly need `Partitioned` (CHIPS).
- [ ] **Never make login or a core flow depend on a third-party cookie.** Google
      reversed Chrome's deprecation in 2024 and confirmed in April 2025 there'd
      be no prompt, but Safari and Firefox block them by default already.
- [ ] Rotate the session identifier on login and on privilege change — not
      rotating is session fixation — and invalidate server-side on logout,
      password change and revocation. A token you cannot revoke is a liability.
- [ ] CSRF: cookie-authenticated writes need a synchronizer or double-submit
      token *and* `SameSite`. `SameSite` alone misses sibling subdomains and old
      clients. Bearer tokens dodge CSRF but are XSS-prone in `localStorage`.
- [ ] **Rate-limit login, reset, MFA, token issuance, invite and export per
      account *and* per IP**, with lockout or progressive delay. Keep failure
      copy generic so you don't confirm which accounts exist.

## Baseline — secrets, uploads, SSRF, webhooks

- [ ] **No secrets in the repo, client bundles or URLs.** Anything shipped to a
      browser or mobile binary is public; rotate anything ever committed. Load
      from a secret manager, scoped per environment — staging holds no
      production keys.
- [ ] Uploads: validate by sniffed content, not extension or client MIME; cap
      size before buffering; generate your own storage key so no user-supplied
      path reaches the filesystem; serve from a separate origin or signed
      URLs with `Content-Disposition: attachment` and `nosniff`. Upload UX:
      `import-export.md`
- [ ] SSRF: anything fetching a user-supplied URL — webhooks, avatar-by-URL,
      link previews, importers — resolves first, blocks private, loopback,
      link-local and metadata ranges *and* redirects into them, and times out.
- [ ] Inbound webhooks: verify the signature over the **raw** body before
      parsing, compare in constant time, reject stale timestamps to stop replay,
      and re-fetch authoritative state rather than trusting the payload.

## Baseline — logging, errors, supply chain

- [ ] User-facing errors say what to do; stack traces, SQL and internal
      hostnames stay server-side (`states.md`).
- [ ] **Never log passwords, tokens, session IDs, card numbers or raw auth
      request bodies.** Redact at the logger, not per call site, and scrub
      before anything reaches third-party telemetry.
- [ ] Log logins, MFA changes, permission grants, exports, deletes and key
      issuance with actor, target, IP and time. Append-only, not UI-editable.
- [ ] Lockfiles committed, nothing floating on `latest`, and CI dependency
      scanning that **fails the build** on known criticals. An advisory nobody
      reads is not a control.
- [ ] Pin CI actions and base images by digest; a mutable tag in your pipeline
      is a remote-code-execution path into your build.
- [ ] Third-party scripts on credential or payment pages are inventoried,
      integrity-checked (SRI) and CSP-restricted. PCI DSS v4.0.1 req. 6.4.3 and
      11.6.1 have required this on payment pages since 31 March 2025.

## Advanced

- [ ] Automated cross-tenant probe suite: for every endpoint, tenant A's token
      against tenant B's identifier must 403/404. A test, not a review item.
- [ ] Anomaly alerting on bulk export, mass delete, privilege escalation and
      impersonation, routed somewhere a human reads.
- [ ] Admin impersonation is logged, time-boxed, banner-visible in the UI, and
      never silently writes as the user.

## On suspected compromise

- [ ] **Preserve evidence before cleaning up.** Snapshot logs, images and
      database state first; the instinct to redeploy destroys the timeline.
- [ ] Rotate in dependency order — signing keys, service accounts, API keys,
      then sessions. Revoke globally, not just accounts you *think* were hit.
- [ ] Breach notification is a legal duty with a timer: GDPR is 72 hours to the
      supervisory authority, US state laws vary, contracts are often stricter.
      Involve counsel immediately (`legal-and-compliance.md`).
- [ ] Postmortem against the control that failed, not the person who missed it.

## Quick check

Three things to try before calling it done:

1. Change an ID in the address or request to one that belongs to someone else. Are
   you refused?
2. Save `<img src=x onerror=alert(1)>` in every text field. Does it show as plain
   text everywhere?
3. Search the built JavaScript for your secret keys. Is any of them there?
