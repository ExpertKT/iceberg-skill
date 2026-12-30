# Changelog

All notable changes to **Iceberg Skill** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-30

### Added
- Universal 4-stage `SKILL.md` workflow: **挖冰山 (Root Causes)** → **找盲区 (Pre-mortem & Blind Spots)** → **审视与砍范围 (Backfires & P0/P1/P2)** → **锁门禁与验收 (Automated Guardrails & Live Verify)**.
- Unverified-hypothesis rule (`待验证假设`) requiring direct evidence before confirming a root cause.
- 3-month **Pre-mortem** prompt at the start of blind-spot hunting.
- Progressive-disclosure **Domain Lenses** under `references/`:
  - `gamedev.md` (Game / 3D / Shaders / Real-time Engines)
  - `web-backend.md` (Web / API / Backend / Databases)
  - `ai-agents.md` (AI / LLM / Agent Workflows / MCP Bridges)
  - `data-pipeline.md` (Data / ETL / Warehouses / Metrics)
- `.claude-plugin/plugin.json` metadata for plugin discovery.
- `scripts/validate.py` check for frontmatter, unlinked lenses, and broken relative links.
- `CONTRIBUTING.md` and issue template for proposing new domain lenses.
