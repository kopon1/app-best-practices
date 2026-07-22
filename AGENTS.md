# App Best Practices

@./skills/app-best-practices/SKILL.md

The checklists live in `skills/app-best-practices/`. `SKILL.md` is a router —
read it first, then load only the reference files it points to for the task at
hand. Do not read all 25; that defeats the purpose.

Use them in two modes:

- **Building** a user-facing feature — treat the matching checklist as part of
  the requirements. Empty states, loading feedback, delete confirmation and
  error handling are expected, not optional extras to ask about.
- **Reviewing** a screen or flow — audit against the checklist and report what's
  missing, ranked by severity, before offering to fix it.

The checklists say *what* must exist, never *how*. Match the conventions already
present in the codebase you're working in.
