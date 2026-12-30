#!/usr/bin/env python3
"""Validate SKILL.md frontmatter, linked domain lenses, and relative Markdown links."""
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
errors = []

skill_md = root / "SKILL.md"
if not skill_md.exists():
    sys.exit("Missing SKILL.md")
text = skill_md.read_text(encoding="utf-8")

m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
if not m:
    errors.append("SKILL.md is missing valid YAML frontmatter.")
else:
    fm = m.group(1)
    for key in ("name:", "description:"):
        if key not in fm:
            errors.append(f"SKILL.md frontmatter missing '{key}'.")

refs_dir = root / "references"
if refs_dir.exists():
    for ref in sorted(refs_dir.glob("*.md")):
        rel = f"references/{ref.name}"
        if rel not in text:
            errors.append(f"Unlinked domain lens: {rel}")

link_re = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")
for md in list(root.glob("*.md")) + (list(refs_dir.glob("*.md")) if refs_dir.exists() else []):
    content = md.read_text(encoding="utf-8")
    for target in link_re.findall(content):
        if target.startswith(("http://", "https://", "mailto:")):
            continue
        resolved = (md.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"Broken link in {md}: {target}")

if errors:
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    sys.exit(1)

print("All checks passed: frontmatter, domain lenses, and relative links are valid.")
