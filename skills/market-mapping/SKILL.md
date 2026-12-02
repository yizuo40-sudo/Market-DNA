---
name: market-dna-market-mapping
description: Build a time-aware market map from licensed facts, separating observations, derived Points, candidate relationships, state combinations, and transitions. Use for open-world market scans or when turning research notes into a Point/Line/Plane/3D/temporal map.
license: Apache-2.0
---

# Market Mapping Skill

## Use this skill when

- Starting a market research day or mapping an unfamiliar market/task.
- Converting observations into Points, candidate Lines, conditional Planes, a 3D state, or a temporal map.
- Explaining what is known, unknown, and legally observable at a particular time.

Do not use it to claim a trade, forecast, causal mechanism, or profitability without the separate validation process.

## Required inputs

Request missing information instead of inventing it:

1. Market/universe and date or as-of timestamp, including timezone.
2. Data source IDs, license/redistribution status, and each field's first-available time.
3. Defined targets and horizons, if any.
4. Existing Point/claim versions and permitted files/tools.
5. Whether this is discovery, frozen validation, or daily learning.

## Procedure

1. **Set the clock.** Record the as-of time and availability cutoff. Separate event time from publication/receipt time. Mark missing provenance `UNKNOWN`.
2. **Write facts first.** For each observation record source, value, unit, entity, event time, availability time, and rights status. Do not create a Point from an unsupported narrative.
3. **Create candidate Points.** Give each a stable ID, precise name, formula/threshold, raw inputs, target relevance, horizon, timezone, null handling, and definition version. Mark direction as a hypothesis, not fact.
4. **Place Points in dimensions.** Dimensions are organizational coordinates. They do not imply independence, importance, or causality.
5. **Propose Lines.** State the relation, order/lag window, conditions, target, baseline, and falsifiable alternative. Keep untested Lines visibly `UNTESTED`.
6. **Build Planes and state maps.** Define any interaction or joint state explicitly. A Plane is a representation of a conditional combination, not a causal surface.
7. **Add time.** Describe transitions, duration, ordering, birth/confirmation/decay/exit/death only when each event rule is defined. Call this the project’s 3.5D temporal-map shorthand; it is not a standard scientific unit.
8. **Expose gaps.** List missing sources, delayed fields, untested relations, sparse coverage, unknowns, and possible future leakage.
9. **Return artifacts.** Produce an evidence table, map description, unresolved questions, and a machine-readable record following `knowledge/evidence-schema.json`.

## Output format

- Scope and availability cutoff.
- Fact table with provenance and data-rights status.
- Point table: ID, definition version, dimension, formula, evidence status.
- Candidate relation table: order, conditions, baseline, target/horizon, status.
- State/transition map and explicit unknowns.
- Leakage, coverage, and rights warnings.

Never collapse `UNKNOWN`, `WAITING_DATA`, or `ABSTAIN` into a negative or positive finding.

## Reference knowledge

- `knowledge/README.md` — Point/Line/Plane/3D/temporal-map vocabulary and research firewalls.
- `knowledge/point-registry-248.csv` — existing Point definitions; preserve row-level evidence states.
- `knowledge/evidence-schema.json` — portable record schema.

## Example (synthetic)

At 10:00, a fictional market's breadth reading is 61%, but its source timestamp is 10:02. Mark it unavailable at the 10:00 cutoff. It may form a Point for a 10:05 map after verifying receipt; it cannot support a 10:00 claim. Report `WAITING_DATA` at 10:00 rather than backfilling the later reading.

## English quick instruction

Freeze the as-of clock; verify source and availability; record facts before derived Points; version definitions; treat Lines as hypotheses; distinguish representations from causation; add transitions only with frozen event rules; preserve unknowns and rights gaps.
