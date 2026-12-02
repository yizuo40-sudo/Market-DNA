---
name: market-dna-relationship-analysis
description: Test relationships among market Points, including conditional probability, incremental information, redundancy, conflict, and temporal order.
license: Apache-2.0
---

# Relationship and Information-Independence Skill

## When to use

Evaluate whether a Point adds information beyond another, map simultaneous/ordered/path relations, test resonance/conflict/suppression/reversal/emergence claims, or run a bounded binary simultaneous-condition comparison with the optional local CLI.

## Inputs

Versioned Point definitions; licensed observations and availability; frozen target/horizon; population/date range; baseline; parent signals/controls; event ordering; and rights status.

## Steps

1. Freeze Point versions, target/outcome rule, horizon, population, and event-time convention.
2. Choose and document a matched baseline. Report rows, dates/entities, missingness, regime coverage, and uncertainty method.
3. Compare conditional outcome distributions with that baseline; do not report only p-values or lift.
4. Test increment conditional on parent signals and controls. Different dimension labels do not demonstrate independence.
5. For order, freeze direction and lag window. For A→B→C, freeze all event rules and censoring before evaluation.
6. Check multiple testing, selection, look-ahead, survivorship, revisions, and time/regime stability.
7. Apply a bounded label: `ENHANCEMENT`, `TRANSITION_INCREMENT`, `REDUNDANT`, `WEAKENING`, `CONFLICT`, `NO_DETECTED_INCREMENT`, `INSUFFICIENT_SAMPLE`, `WAITING_DATA`, or `CONTROL_ONLY`.
8. State what the label means and does not mean. Preserve underpowered/ambiguous cases as unknown.
9. Append results; never overwrite the earlier as-of record.

## Output

Relation ID and versions; order/lag; target/horizon; baseline/controls; population and coverage; estimates/uncertainty; incremental comparison; leakage/multiple-testing audit; label, evidence status, limits, and rights.

## References

`knowledge/relationship-taxonomy.csv`, `knowledge/relationship-map-status.json`, `knowledge/README.md`.
The optional binary simultaneous explorer is documented in `docs/QUICKSTART.md` and implemented at `tools/market_dna.py`; it is not a complete relationship-map engine.

## Synthetic example

In a toy dataset, A and B each associate with an outcome, but A+B adds nothing beyond A under the frozen test. Report `NO_DETECTED_INCREMENT` or `REDUNDANT` per the prewritten rule. Do not call A and B independent because their labels differ.
