<div align="center">

<img src="assets/social-preview.svg?v=2" alt="Iceberg Skill Banner" width="100%" />

<br/>

[![Validate Skill](https://github.com/ExpertKT/iceberg-skill/actions/workflows/validate.yml/badge.svg)](https://github.com/ExpertKT/iceberg-skill/actions/workflows/validate.yml)
[![Release](https://img.shields.io/github/v/release/ExpertKT/iceberg-skill?color=0891b2&label=Release)](https://github.com/ExpertKT/iceberg-skill/releases)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Format: SKILL.md](https://img.shields.io/badge/Format-SKILL.md-0f172a.svg)](SKILL.md)
[![Domains: 4 Lenses](https://img.shields.io/badge/Domain%20Lenses-4-0284c7.svg)](#domain-lenses)

[Why Iceberg](#why-iceberg) · [The 4-Stage Loop](#the-4-stage-loop) · [Domain Lenses](#domain-lenses) · [Field Example](#field-example) · [Install](#install) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

</div>

---

## Why Iceberg?

AI coding agents are great at fixing the single bug you point at—and terrible at telling you that the bug is just the tip of a systemic failure.

**Iceberg** turns any *"something feels off"* moment into a disciplined, evidence-backed engineering audit before a single line of code is edited:

- **Evidence over speculation**: anything without a file/line, measurement, or reproduction is labeled `待验证假设` (unverified hypothesis) and tested cheapest-first.
- **Pre-mortem thinking**: asks *"Assume this stalls the project 3 months from now — where does it break first?"* to uncover blind spots static checks miss.
- **Zero-ego pruning**: audits its own proposals for backfires and over-engineering, cutting cleanly into **P0 / P1 / P2**.
- **Progressive disclosure**: a lean universal core (`SKILL.md`) paired with tiny, on-demand domain lenses under `references/`—zero context bloat.

---

## The 4-Stage Loop

```mermaid
flowchart LR
    A["1. 挖冰山<br/>Surface → Root Causes"] --> B["2. 找盲区<br/>Pre-mortem & Blind Spots"]
    B --> C["3. 审视与砍范围<br/>Backfires & P0 / P1 / P2"]
    C --> D["4. 锁门禁与验收<br/>Assertions & Live Verify"]
    D -. "Regressions blocked" .-> A
```

| Stage | Goal | Key Guardrail |
|---|---|---|
| **1. 挖冰山** | Trace visible defects down to structural causes | No evidence → mark as `待验证假设` |
| **2. 找盲区** | Catch cross-layer, dynamic, and scale traps | Opens with a 3-month **Pre-mortem** prompt |
| **3. 审视与砍范围** | Kill backfires and premature abstractions | Hard tiers: **P0** (now), **P1** (next), **P2** (defer) |
| **4. 锁门禁与验收** | Prevent silent regressions | Turn P0 invariants into automated checks + live verify |

---

## Domain Lenses

The core `SKILL.md` is domain-agnostic. Load **only** the matching lens when you need deep domain traps:

| Domain | Lens | Covers |
|---|---|---|
| **Game / 3D / Shaders** | [`references/gamedev.md`](references/gamedev.md) | Normal-map spaces (`Linear`/`sRGB`, `+Y`/`-Y`), mixels, `flip_h` normal inversion, pixel swimming, AI asset cleanup, combat readability |
| **Web / Backend / API** | [`references/web-backend.md`](references/web-backend.md) | Timezone/rounding drift, race conditions, non-idempotent retries, N+1 queries, cache invalidation, silent exception swallows |
| **AI / LLM / Agents** | [`references/ai-agents.md`](references/ai-agents.md) | Prompt/rule rot, negation traps, flaky MCP/UI bridges, unisolated parallel edits, hallucinated verification, runaway loops |
| **Data / ETL / Warehouses** | [`references/data-pipeline.md`](references/data-pipeline.md) | Join fan-out, grain mismatches, late-arriving data, backfill duplication, full-table scans, missing freshness checks |

---

## Field Example

*Distilled from a real Godot 4.8 HD-2D vertical slice audit where renders looked "flat, muddy, and slightly wrong":*

| Surface Symptom | Iceberg Root Cause Found | Fix (P0) |
|---|---|---|
| "Stonework looks like it has no normal map" | Shader fed `[-1, 1]` normals into `[0, 1]` `NORMAL_MAP` and applied `normal_strength` twice | Fix mapping + verify Linear / OpenGL `+Y` import |
| "3D world looks blurry and doesn't match pixel hero" | Downscaling to `480×270` crushed detail while hero sprite was `50 px/m` (`90 px = 1.80 m`) | Native `960×540` + exact camera lock (`FOV 34° / Z = 17.66 m`) for 1:1 pixel parity |
| "Player is shorter than the bridge railing" | `offset.y` was 16 px short (feet sank `0.33 m`) + low wide-angle camera magnified `1.26 m` front rail | Re-ground feet (`offset.y = 68`), lower front rail to `0.65–0.70 m`, keep rear rail `1.20 m` |
| "Lighting flips wrong when character turns left" | `flip_h = true` mirrored albedo without inverting normal-map X | Pass `facing_sign` uniform and flip `n_map.x` |

---

## Install

Clone directly into your agent's skills directory (or install via plugin metadata in [`.claude-plugin/plugin.json`](.claude-plugin/plugin.json)):

```bash
# Generic Agent Skills root
git clone https://github.com/ExpertKT/iceberg-skill.git ~/.agents/skills/iceberg

# Or Claude Code
git clone https://github.com/ExpertKT/iceberg-skill.git ~/.claude/skills/iceberg
```

### Trigger Phrases

Works out of the box when you say:
- `冰山` / `挖冰山` / `找盲区` / `审视冰山` / `审视盲区`
- Or whenever you ask an agent to run a deep root-cause, blind-spot, or pre-mortem audit before editing code.

---

## Extending

To add a new domain lens (e.g., Mobile, Security, DevOps):

1. Create `references/<domain>.md` with 4 concise bullet groups (≤ 25 lines total).
2. Add one pointer line under **Domain Lenses** in [`SKILL.md`](SKILL.md).

Keep it crisp—every line in `SKILL.md` pays context load on every run.

---

<div align="center">

MIT License © 2026 [ExpertKT](https://github.com/ExpertKT)

</div>
