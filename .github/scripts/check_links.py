"""Check that every checklist is reachable and every cross-reference resolves.

Run from the repo root: python3 .github/scripts/check_links.py
"""
import re
import sys
from pathlib import Path

SKILL = Path("skills/app-best-practices")
REFS = SKILL / "references"
PLACEHOLDERS = {"topic-name.md", "topic.md", "your-topic.md"}  # used in the docs as examples

files = {p.name for p in REFS.glob("*.md")}
problems = []

if not files:
    sys.exit(f"No checklists found in {REFS}. Run this from the repo root.")

# Every checklist is listed in the router and in the README.
router = (SKILL / "SKILL.md").read_text(encoding="utf-8")
readme = Path("README.md").read_text(encoding="utf-8")
for name in sorted(files):
    if f"`references/{name}`" not in router:
        problems.append(f"{SKILL / 'SKILL.md'}: router does not list references/{name}")
    if f"`{name[:-3]}`" not in readme:
        problems.append(f"README.md: does not mention `{name[:-3]}`")

for path in sorted(Path(".").rglob("*.md")):
    if ".git" in path.parts:
        continue
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        # `topic.md` and `references/topic.md`
        for prefix, name in re.findall(r"`(references/)?([a-z0-9-]+\.md)`", line):
            if name not in files and (prefix or name not in PLACEHOLDERS):
                problems.append(f"{path}:{number}: `{prefix}{name}` does not exist")
        # [text](relative/path)
        for target in re.findall(r"\]\((?!https?:|mailto:|#)([^)#\s]+)", line):
            if "/blob/" in target:  # GitHub web path, used in the PR template
                continue
            if not (path.parent / target).exists():
                problems.append(f"{path}:{number}: link target {target} does not exist")

if problems:
    print("\n".join(problems))
    sys.exit(f"\n{len(problems)} problem(s) found.")
print(f"{len(files)} checklists, all listed and all cross-references resolve.")
