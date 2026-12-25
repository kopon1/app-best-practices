<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/banner-still.gif"><img src="assets/banner.webp" alt="A pixel-art fox walks past signs reading empty state, loading, undo, error state and dark mode, ticking each one off." width="100%"></picture>

# App Best Practices

A Claude Code skill that stops your AI from shipping half-finished features.

Ask for "a delete button on each row" and the checklists change what done means:

| Happy path only | With the checklists |
|---|---|
| Click, and the row is gone | An undo toast, or a dialog that says exactly what will be lost |
| Nothing happens while it saves | The button shows a busy state and can't be clicked twice |
| A failed delete looks like it worked | The row comes back with an error message |
| Deleting the last row leaves a blank page | An empty state that says what to do next |

See it working: [the same members table, built both ways](examples/README.md).

## About

The gap between a demo and a product is never the happy path. It's the forty
small things everyone expects and nobody writes down: what the button looks like
while it's saving, what the list says when it's empty, what happens when the
delete was a mistake, whether the filter survives a refresh.

Coding agents build the happy path well and skip the rest — not because they
can't, but because nothing prompts them to. This skill is the prompt. It's 25
checklists covering the parts of an app that get forgotten, wired so the right
one loads at the moment it's needed.

Framework-agnostic. Nothing here assumes React, a component library, or a
particular backend — the checklists say *what* must exist, never *how*.

## Install

In Claude Code:

```
/plugin marketplace add kopon1/app-best-practices
/plugin install app-best-practices@kopon1
```

That's it. No dependencies, no build step, no config.

<details>
<summary>Manual install</summary>

Skills are plain folders. Copy it wherever you want it:

```bash
git clone https://github.com/kopon1/app-best-practices
cp -r app-best-practices/skills/app-best-practices ~/.claude/skills/   # all projects
cp -r app-best-practices/skills/app-best-practices .claude/skills/     # one project
```

</details>

Verify it loaded by asking Claude: `what skills do you have?`

### Other agents

The checklists are plain markdown — nothing in them is Claude-specific. Only the
packaging is.

| Agent | How it picks this up |
|---|---|
| Claude Code | `/plugin install`, or the skill folder in `.claude/skills/` |
| Codex | `AGENTS.md` at the repo root; interface metadata in `agents/openai.yaml` |
| Cursor, Windsurf, Jules, Amp | `AGENTS.md` |
| Gemini CLI | `GEMINI.md` |
| Anything else | Point it at `skills/app-best-practices/SKILL.md` |

To use the checklists in your own project with a non-Claude agent, copy
`skills/app-best-practices/` into the repo and reference it from your
`AGENTS.md`.

## Usage

You don't invoke it directly. It activates on what you're already doing.

**Build mode** — triggers when you're implementing something:

```
build the members table
add a delete button to each row
create the notification settings page
```

Claude loads the matching checklist and treats it as part of the requirements —
so the table arrives with an empty state, a loading skeleton, and filters in the
URL, without you asking for them.

**Audit mode** — triggers when you're reviewing:

```
what's missing on the checkout flow?
make this page feel production-ready
audit the settings screen
```

You get findings ranked by severity — P0 data-loss and security issues first,
P3 polish last — with the specific file and line, then an offer to fix them
grouped by severity.

You can also ask for a checklist directly: `what should a header contain?`

## What's inside

`SKILL.md` is a router. It loads one or two reference files per task rather than
dumping 3,000 lines into context.

**Interaction**

| File | Covers |
|---|---|
| `crud` | Create/read/update/delete, bulk actions, archive, restore |
| `destructive-actions` | Confirm vs. undo vs. type-to-confirm, cascade warnings |
| `undo-redo` | History stacks, coalescing, redo invalidation, per-user undo |
| `feedback` | Cursors, hover/focus, skeletons, optimistic updates, toasts |
| `states` | Four kinds of empty state, per-status-code errors, edge cases |
| `forms` | Validation timing, unsaved changes, autosave, wizards |
| `lists-and-tables` | Search, filter, sort, pagination, selection, virtualization |
| `settings` | Every section a settings area needs, and save semantics |
| `import-export` | CSV injection, round-tripping, preview + error-file pattern |
| `ai-features` | Chat UI, streaming, jump-to-latest, output parsing, attachments |
| `auth-and-permissions` | Sign-in, session expiry, server-side authz, sharing |
| `navigation-and-state` | URL as state, back button, modals, what to persist |
| `accessibility` | Keyboard, screen readers, contrast, touch targets |

**Structure and appearance**

| File | Covers |
|---|---|
| `page-anatomy` | Headers, nav, sidebars, breadcrumbs, footers, the page shell |
| `visual-design` | Spacing, type, color tokens, elevation, density, dark mode |
| `routing` | Guards, redirect codes, slug changes, tenant and locale paths |
| `content-and-microcopy` | Labels, error wording, tone, terminology |

**Engineering quality**

| File | Covers |
|---|---|
| `resilience` | Timeouts, retries, race conditions, concurrency |
| `performance` | Core Web Vitals, images, fonts, waterfalls, budgets |
| `security` | Authz/IDOR, XSS, CSRF, headers, secrets, tenant isolation |

**Business and obligation**

| File | Covers |
|---|---|
| `payments-and-billing` | Checkout, proration, trials, dunning, cancellation |
| `notifications-and-email` | Transactional email, deliverability, digests, push |
| `legal-and-compliance` | Consent, privacy rights, retention, AI disclosure |
| `internationalization` | Translation, RTL, timezones, locale formatting |

Plus `universal` — cross-cutting rules read on every task.

## Customizing it

The checklists say what must exist, not how. To adapt them to your stack, edit
the reference files directly — they're plain markdown, and the skill explicitly
instructs Claude to match your codebase's existing patterns over its own
suggestions.

To add a topic: create `skills/app-best-practices/references/your-topic.md` and add a row to the
router table in `SKILL.md`. Match the existing format (`## Section` headings,
`- [ ]` items) so it reads consistently.

To make one stricter, promote items into the **Baseline** section of that file.
Baseline is treated as required; Advanced is treated as a judgement call.

## Contributing

Corrections are the most valuable contribution here — these files cite
thresholds, standards, and legal requirements that move, and a checklist that's
confidently wrong is worse than one that's incomplete. Missing items and new
topics are welcome too.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the house style and what's likely to
be declined, and [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for community
expectations. To report guidance that could cause real harm, see
[SECURITY.md](SECURITY.md).

## Notes

- **Standards drift.** Files citing dated requirements — OWASP, Core Web Vitals,
  privacy law, PCI, email sender rules — were verified in July 2026. The EU
  accessibility standard, EU AI Act, FTC cancellation and ADA Title II entries
  were re-checked in December 2026. Re-check anything with a date before relying
  on it.
- **Not legal advice.** `legal-and-compliance` is engineering guidance for
  spotting obligations, not a substitute for counsel. Jurisdiction varies.
- **Security guidance is defensive only.**
- **Opinionated by design.** Where practice is genuinely split, the files pick a
  default and say so. Disagree and edit — that's cheaper than hedging everywhere.

## License

See [`LICENSE`](LICENSE).
