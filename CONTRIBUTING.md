# Contributing

Thanks for helping. This project is a set of checklists, so contributing means
writing or correcting prose — no build and no toolchain, just an automatic link
check.

## What's most useful

**Corrections, above everything else.** These files cite thresholds, standards,
and legal requirements that move. A checklist that's confidently wrong is worse
than one that's missing an item, because people act on it. If you find something
stale, that's the highest-value PR you can send. **Include a source link.**

**Missing items.** Something every app needs that no file mentions. The bar: it
should be a thing users expect, that teams routinely forget. Not a preference.

**New topics.** Open an issue first. Scope creep and two files covering the same
ground are the main risks to this project staying useful.

**Sharpening.** Turning a vague rule into a concrete one with a named failure
mode is a real improvement, even if nothing was factually wrong.

## What's likely to be declined

- Framework-specific advice (React hooks, a particular component library, a
  specific ORM). The files must map onto any stack.
- Restating something another file already covers. Cross-link instead.
- Broad style preferences with no consequence attached.
- Whole new files that duplicate an existing one's scope.
- Padding — items added for completeness that no real user would notice.

## House style

Consistency matters more than usual here, because an AI agent reads these files
and inconsistent structure degrades how well it follows them.

- One `# Title` at the top. No YAML frontmatter in `references/` files — only
  the root `SKILL.md` has that.
- `## Section` headings. Items as `- [ ] ` checklist lines.
- Wrap around 80 characters. Indent continuation lines 6 spaces so they align
  under the text.
- Keep files under roughly 150 lines, and end each with a `## Quick check`: three
  things to try by hand. If a topic outgrows that, it's two topics.
- **State the failure mode, not just the rule.** This is the single most
  important style rule.
  - Weak: "Ensure proper authorization is implemented."
  - Better: "Authorization is enforced server-side on every request. **A hidden
    button is not a permission check.**"
- Give real numbers where numbers help — contrast ratios, timing thresholds,
  target sizes. Vague advice doesn't survive contact with an implementation.
- **Bold** the non-negotiables. Sparingly — if everything is bold, nothing is.
- Use a markdown table only when a decision matrix genuinely helps.
- Name standards (WCAG, CLDR, OWASP, RFC numbers), not libraries or vendors.
- Cross-reference siblings as `topic-name.md`.
- No emoji. No introductory throat-clearing beyond two sentences.

Where practice is genuinely split, pick a default and say why, rather than
listing options and leaving the reader to decide. Hedged guidance doesn't change
what anyone ships.

## Adding a new reference file

1. Create `skills/app-best-practices/references/your-topic.md`.
2. Add a row to the router table in `skills/app-best-practices/SKILL.md`, under the right group, with a
   trigger phrase describing when to load it.
3. Cross-link from any related file, and check you're not duplicating one.
4. Add a line to `CHANGELOG.md` under Unreleased.

## Pull requests

- One topic per PR. A PR touching eight files is hard to review and usually
  contains one good change and seven arguable ones.
- Say what problem the change solves. For corrections, link the source.
- Verify your cross-links resolve and the router lists any new file. This runs on
  every PR; to run it yourself: `python3 .github/scripts/check_links.py`.

## Code of Conduct

Participation is governed by [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License

By contributing, you agree that your contributions will be licensed under the
MIT License covering this project.
