# Data / ETL / Analytics Pipeline Blind-Spot Lens

Consult this addendum alongside `SKILL.md` when auditing ETL jobs, notebooks, warehouses, or metrics pipelines.

- **Schema & semantic drift**: silent type coercion, duplicate keys after joins (fan-out inflation), inconsistent grain (event-level vs. daily rollup), redefined business metrics breaking historical comparisons, encoding/delimiter edge cases.
- **Time & completeness**: late-arriving data missed by naive watermarks, backfill non-idempotency creating duplicates, partial/failed writes leaving corrupt snapshots, DST/timezone boundary shifts.
- **Scale & cost traps**: full-table scans instead of partitioned reads, small-file explosion degrading query speed, skew causing OOM on a single worker, unbounded cloud compute or storage growth.
- **Observability**: missing row-count/null-rate/freshness assertions, silently dropped malformed records, zero lineage between raw source and final dashboard number.
