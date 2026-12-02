---
name: market-dna-market-mapping
description: Build a time-aware market map from licensed facts, separating observations, derived Points, candidate relationships, state combinations, and transitions.
license: Apache-2.0
---

# Market Mapping Skill

## When to use

Start a market research day, map an unfamiliar market/task, or organize observations into Points, Lines, Planes, a 3D state, and a temporal map. Do not use this process alone to claim causality, forecasting skill, or profitability.

## Inputs

Market/universe and as-of timestamp/timezone; source IDs and rights; each field's first-available time; target/horizon if any; prior definition versions; permitted data/tools; and task stage (discovery, frozen validation, or daily learning). Ask for missing inputs instead of guessing.

## Steps

1. Freeze the as-of clock. Distinguish event time from publication/receipt time.
2. Record source-backed facts with value, units, entity, event time, availability, and rights. Unverified provenance is `UNKNOWN`.
3. Define each candidate Point: stable ID, formula/threshold, raw inputs, target relevance, horizon, timezone, null rule, and version. Keep direction a hypothesis.
4. Assign dimensions as organizational coordinates; they do not imply independence, importance, or causality.
5. Propose Lines with relation, order/lag, conditions, target, baseline, and falsifiable alternative. Keep them `UNTESTED` until tested.
6. Define any Plane/combined state explicitly. It is a representation, not a causal surface.
7. Add transitions only with frozen event rules. “3.5D temporal map” is this project's shorthand, not a standard scientific unit.
8. List gaps, delayed inputs, unknowns, coverage limits, and leakage risks.
9. Return evidence tables, map, open questions, and machine-readable records following `knowledge/evidence-schema.json`.

## Output

Scope/cutoff; fact table and provenance; Point IDs/versions/formulas/status; candidate relations and tests; state/transition map; explicit unknowns; leakage, coverage, and rights warnings.

Keep `UNKNOWN`, `WAITING_DATA`, and `ABSTAIN` distinct from positive/negative findings.

## References

`knowledge/README.md`, `knowledge/point-registry-248.csv`, `knowledge/evidence-schema.json`.

## Synthetic example

A fictional breadth reading at 10:00 is delivered at 10:02. At a 10:00 cutoff it is unavailable. Mark the Point `WAITING_DATA`; use it only after verifying its receipt time. Do not backfill it into the 10:00 map.
