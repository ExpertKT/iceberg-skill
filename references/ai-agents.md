# AI / LLM / Agent Workflow Blind-Spot Lens

Consult this addendum alongside `SKILL.md` when auditing prompts, agentic workflows, tool-calling bridges, or RAG pipelines.

- **Context & instruction rot**: duplicated or contradicting rules across prompts/docs, negation traps (*"don't do X"* activating X), silent context truncation dropping critical constraints, stale caches of tool schemas or repo layout.
- **Tooling & bridge fragility**: flaky external UI/MCP/CDP connections, missing pre-flight capability probes, unisolated parallel workers editing the same files, silent fallbacks to wrong models/tools, bypassing sanctioned pipelines.
- **Evaluation & hallucination gaps**: grading outputs by prose confidence rather than runnable checks/receipts, claims without direct evidence, testing only happy-path prompts, missing token/quota/latency budgets and retry-loop circuit breakers.
- **Safety & state drift**: irreversible side effects without confirmation, prompt injection from untrusted tool outputs, runaway background loops or orphaned locks.
