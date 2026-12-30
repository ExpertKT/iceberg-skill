# Contributing

Contributions are welcome—especially concise, battle-tested **Domain Lenses** and anonymized real-world **Field Examples**.

## Adding a Domain Lens

Keep each lens tiny and high-signal so agents pay minimal context load:

1. Create `references/<domain>.md` (target **≤ 25 lines**).
2. Group failure modes into **4 short bullets** covering the traps static checks or happy-path tests miss in that domain.
3. Add **one pointer line** under **Domain Lenses** in `SKILL.md`.
4. Ensure CI passes (frontmatter, lens link check, and relative Markdown links).

## Design Principles

- **Every line pays context load**: avoid prose fluff, tutorials, or restating defaults the model already knows.
- **Evidence over dogma**: prefer concrete failure mechanics over vague advice like *"be thorough"* or *"follow best practices"*.
- **Stay domain-agnostic in `SKILL.md`**: put domain-specific checklists exclusively inside `references/`.
