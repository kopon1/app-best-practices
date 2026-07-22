# Security Policy

## What this project is

This repository contains **markdown documentation only** — no executable code,
no dependencies, no build step, no network calls. Installing it means copying
text files into a skills directory.

That shapes what a security issue means here. There is no runtime to exploit.
The realistic risks are:

1. **Incorrect security guidance.** A checklist item in
   `references/security/SKILL.md`, `references/auth-and-permissions/SKILL.md`,
   or `references/legal-and-compliance/SKILL.md` that is wrong or outdated could
   lead someone to ship an insecure application. This is the most serious kind
   of defect this project can have.
2. **Prompt injection.** These files are read by an AI coding agent. Content
   crafted to manipulate an agent into unsafe behavior — exfiltrating secrets,
   running commands, disabling safety checks — would be a genuine
   vulnerability.
3. **Malicious modification.** A pull request that quietly weakens guidance or
   inserts instructions unrelated to the stated change.

## Reporting

**For anything sensitive**, use GitHub's private vulnerability reporting:
open the repository's **Security** tab and choose **Report a vulnerability**.
This keeps the report private until a fix is published.

If that is unavailable, send a direct message to
[@kopon1](https://github.com/kopon1) on GitHub rather than opening a public
issue.

Please include:

- The file and section involved
- What the current guidance says, and why it's wrong or dangerous
- What it should say instead, with a source where possible
- The realistic consequence for someone who followed it

**For non-sensitive corrections** — an outdated threshold, a superseded
standard, a stale legal date — please open a normal public issue instead.
Those benefit from being discussed in the open, and there is no disclosure risk
in a documentation fix.

## Response

- Acknowledgement within **7 days**.
- Assessment and a planned fix within **30 days** for confirmed issues.
- Credit in the changelog for reporters who want it.

This is a volunteer-maintained project with no paid security team. Timelines are
intentions, not guarantees.

## Scope

**In scope:** incorrect or dangerous security, privacy, or compliance guidance;
prompt-injection vectors in file content; anything that would cause an agent
following this skill to introduce a vulnerability.

**Out of scope:** vulnerabilities in Claude Code itself (report those to
Anthropic), vulnerabilities in your own application that the checklists failed
to catch, and disagreements about opinionated defaults — those are issues, not
vulnerabilities.

## A note on the guidance itself

The security and compliance files are written to be defensive and were verified
against public standards at a point in time. They are a starting point for
review, **not** a substitute for a security audit or legal counsel. Standards
move; check anything with a date before relying on it.
