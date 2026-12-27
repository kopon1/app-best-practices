# Changelog

All notable changes to this project are documented here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

Because this project is documentation, versioning is interpreted as:

- **Major** — the skill's structure changes in a way that breaks a fork or a
  customization (files renamed or removed, router reorganized).
- **Minor** — new reference files, or substantial new sections.
- **Patch** — corrections, clarifications, and wording.

## [Unreleased]

## [1.2.0] - 2026-12-27

### Added

- A quick check at the end of 21 checklists: three things to try by hand before
  calling the work done.

## [1.1.0] - 2026-12-25

### Added

- README banner, and a before/after example at the top of the page.
- A check on every pull request that cross-references resolve and that the router
  and README list every checklist.
- `legal-and-compliance`: ADA Title II requirements and dates for products used
  by US state and local government.
- `accessibility`: the six WCAG 2.2 criteria at levels A and AA — focus not
  obscured, dragging, target size, consistent help, redundant entry and
  accessible sign-in.
- A worked example: the same members table with and without the checklists.

### Changed

- `legal-and-compliance`: EN 301 549 v4.1.1 is published and uses WCAG 2.2; it
  was listed as expected.
- `legal-and-compliance`: the EU AI Act grace period for marking AI-generated
  content ended on 2 December 2026.
- `payments-and-billing`: the FTC click-to-cancel replacement is at the
  advance-notice stage, not re-proposed.
- The link check pins its action to a commit, as `security` recommends.

## [1.0.0] - 2026-07-22

Initial release. 25 reference files plus a router.

### Added

**Interaction**

- `crud` — create, read, update, delete, bulk actions, archive and restore
- `destructive-actions` — friction matched to consequence: undo vs. confirm vs.
  type-to-confirm, plus the destructive actions that aren't called "delete"
- `undo-redo` — history stacks, coalescing, redo invalidation, per-user undo in
  collaborative editors
- `feedback` — cursors, hover and focus states, skeletons vs. spinners,
  optimistic updates, toasts, long-operation progress
- `states` — the four kinds of empty state, per-status-code error handling,
  offline, partial failure, content edge cases
- `forms` — validation timing, unsaved-changes guards, autosave, wizards
- `lists-and-tables` — search, filter, sort, pagination, selection, scale
- `settings` — every section a settings area needs, and save semantics
- `import-export` — CSV injection, round-tripping, preview and error-file
  patterns, upload and download safety
- `ai-features` — chat UI, streaming, scroll and jump-to-latest, structured
  output and parsing, rendering model output, attachments and image paste,
  trust and labeling, cost and failure handling
- `auth-and-permissions` — sign-in, session expiry, server-side authorization,
  multi-tenancy, invites and sharing
- `navigation-and-state` — URL as state, back button, modals, client state
- `accessibility` — semantics, keyboard, screen readers, contrast, touch

**Structure and appearance**

- `page-anatomy` — headers, nav, sidebars, breadcrumbs, footers, page shell
- `visual-design` — spacing, typography, color tokens, elevation, density,
  dark mode
- `routing` — route guards, redirect status codes, slug changes, tenant and
  locale routing, scroll restoration
- `content-and-microcopy` — labels, error wording, tone, terminology

**Engineering quality**

- `resilience` — timeouts, retries, race conditions, concurrency, observability
- `performance` — Core Web Vitals, images, fonts, request waterfalls, budgets
- `security` — authorization and IDOR, XSS, CSRF, security headers, secrets,
  tenant isolation, upload safety

**Business and obligation**

- `payments-and-billing` — checkout, proration, trials, dunning, cancellation,
  webhook-driven state
- `notifications-and-email` — channel selection, transactional email,
  deliverability, digests, push permission timing
- `legal-and-compliance` — consent, data subject rights, retention, AI
  disclosure
- `internationalization` — translation, RTL and bidi, timezones, locale
  formatting

**Cross-cutting**

- `universal` — the four-states rule, affordance/acknowledgement/outcome, copy
  rules, timing thresholds
- Root `SKILL.md` with build/audit modes, a grouped router, and audit severity
  levels

### Notes

Standards cited in this release were verified against public sources in July
2026, including OWASP Top 10:2025, Core Web Vitals thresholds, WCAG 2.2,
PCI DSS 4.0.1, EU AI Act Article 50, the European Accessibility Act, and
current bulk-sender email requirements.

[Unreleased]: https://github.com/kopon1/app-best-practices/compare/v1.2.0...HEAD
[1.1.0]: https://github.com/kopon1/app-best-practices/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/kopon1/app-best-practices/releases/tag/v1.0.0
