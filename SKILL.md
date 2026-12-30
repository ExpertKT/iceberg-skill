---
name: iceberg
description: Deep root-cause analysis, blind-spot hunting, and ruthless scope-pruning workflow ("冰山" / "挖冰山" / "找盲区" / "审视冰山" / "审视盲区"). Use before fixing recurring defects, redesigning architecture/pipelines, or whenever the user asks to go deeper via the Iceberg method.
---

Run a four-stage **Iceberg Audit** before editing code or dispatching heavy work. Every finding must rest on direct evidence from the workspace (exact `file:line`, measured pixels/coordinates, math, or runtime output), never generic speculation.

## 1. 挖冰山（Surface → Root Causes）

Treat every visible defect or user complaint as the tip of a systemic failure.

1. Read the actual code, configs, schemas, pipelines, and outputs involved.
2. Trace each symptom down to its structural cause across layers: data/units, upstream pipeline, runtime/performance, interfaces/boundaries, and resource budgets.
3. Group findings as numbered **Icebergs**: `症状 → 实锤（文件/行号/实测数据） → 根治方案`.
4. Label any claim without direct evidence (file/line, measurement, or reproduction) as **`待验证假设`** rather than a confirmed root cause; run the cheapest disproving check first.

**Done when:** every reported symptom maps to a verified root cause rather than a cosmetic patch, and deeper structural layers (integration, scaling, asset governance) have been checked.

## 2. 找盲区（Blind-Spot Hunt）

Actively hunt failure modes that static inspection or happy-path tests hide. Start with a **Pre-mortem** prompt: *"Assume this architecture or pipeline stalls the project 3 months from now — where does it break first?"*

Then check:

- **Data & contract mismatches**: units, timezones, encodings, coordinate frames, color spaces, serialization formats, precision/scaling truncation, mirrored/inverted state.
- **Dynamic & scale gaps**: concurrency/race conditions, cold-start hitches, latency/memory/quota explosion at scale, state drift between static inspection and live execution.
- **Pipeline & coupling fragility**: brittle name matching or silent fallbacks, uncleaned external/generated inputs (origin, schema, defaults, outliers), hardcoded shortcuts bypassing abstractions, missing automated assertions.
- **End-to-end reality gap**: divergence between happy-path tests/mocks and actual user conditions (readability, affordance, latency, failure modes, pacing).

## Domain Lenses (load only the matching file)

- Game, 3D scene, shader, or real-time engine: [`references/gamedev.md`](references/gamedev.md)
- Web app, API, backend service, or database: [`references/web-backend.md`](references/web-backend.md)
- AI/LLM prompts, agents, MCP/tool bridges, or RAG: [`references/ai-agents.md`](references/ai-agents.md)
- Data/ETL, warehouse, or analytics pipeline: [`references/data-pipeline.md`](references/data-pipeline.md)

**Done when:** every non-obvious cross-layer trap relevant to the current task is surfaced with concrete failure mechanics.

## 3. 审视与砍范围（Ruthless Self-Audit）

Attack the full list of Icebergs and Blind Spots with zero ego:

1. **Catch backfires（反向坑）**: verify whether any proposed fix contradicts another requirement, introduces noise/distortion, or breaks existing contracts.
2. **Prune over-engineering**: cut premature refactors, speculative menus, and low-ROI tooling.
3. **Classify every surviving item into three hard tiers**:
   - **P0（立刻做）**: directly fixes current defects or prevents imminent rework; high leverage, low risk.
   - **P1（下一波）**: required for live integration/playability right after P0 is visually and functionally verified.
   - **P2（明确暂缓）**: record as a future rule only; leave untouched until scale demands it.

**Done when:** backfires are corrected, over-engineering is explicitly deferred to P2, and P0 is a tight, executable batch.

## 4. 锁门禁与实机验收（Guardrails & Verification）

- Turn every P0 invariant (grounding tolerance, resource/shadow caps, compile zero-error, asset parity) into an automated test or audit check so the defect cannot silently return.
- Verify both **static outputs** (tests, audits, screenshots inspected visually) and **dynamic runtime behavior** (live movement, transitions, frame pacing).
