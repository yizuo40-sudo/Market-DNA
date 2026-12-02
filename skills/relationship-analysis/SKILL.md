---
name: market-dna-relationship-analysis
description: Test candidate relationships among market Points, including conditional probability, incremental information, redundancy, conflict, and time order. Use when evaluating pair/path maps or claims of signal independence or resonance.
license: Apache-2.0
---

# Relationship and Information-Independence Skill

## Use this skill when

- Evaluating whether one Point adds information beyond another.
- Mapping simultaneous, ordered, or multi-stage relations.
- Testing claims of resonance, conflict, suppression, reversal, or emergence.
- Running a bounded binary simultaneous-condition comparison with the optional local CLI.

## Required inputs

Versioned Point definitions; legally usable observations and availability times; frozen target/horizon; universe and date range; baseline; controls/parent signals; event-order rules; and source/data rights.

## Procedure

1. Freeze Point versions, target/outcome rule, horizon, evaluation population, and event-time convention.
2. Choose a matched baseline appropriate to the question. Record sample rows, unique dates/entities, missingness, regime coverage, and uncertainty method.
3. Estimate the conditional outcome distribution for the candidate state and baseline. Report effect size and uncertainty; do not report only a p-value or lift.
4. Test incremental information conditional on parent signals and controls. A difference between dimension labels is not an independence test.
5. For a pair, compare both directions if direction matters. For paths, define A→B→C event rules, minimum/maximum lags, and censoring before evaluation.
6. Check multiple-testing exposure, selection bias, look-ahead, survivorship, revisions, and stability across time/regimes.
7. Assign a bounded classification: `ENHANCEMENT`, `TRANSITION_INCREMENT`, `REDUNDANT`, `WEAKENING`, `CONFLICT`, `NO_DETECTED_INCREMENT`, `INSUFFICIENT_SAMPLE`, `WAITING_DATA`, or `CONTROL_ONLY`.
8. State exactly what the class means and does not mean. Preserve ambiguous or underpowered cases as unknown.
9. Append the result to the relation ledger; do not overwrite a past result after seeing later data.

## Output format

Relation ID and Point versions; order/lag; target/horizon; baseline and controls; population and coverage; conditional estimates with uncertainty; incremental comparison; leakage/multiple-testing checks; classification; evidence status; failure boundaries; rights state.

## Reference knowledge

- `knowledge/relationship-taxonomy.csv`
- `knowledge/relationship-map-status.json` (the original empirical rows are withheld pending data-rights review)
- `knowledge/README.md` (conditional information and relation interpretation)
- `docs/QUICKSTART.md` and `tools/market_dna.py` (optional binary simultaneous relationship explorer; not a full map engine)

## Example (synthetic)

Suppose synthetic test rows show A alone and B alone each occur before a toy outcome, while A+B does not improve the pre-registered baseline after conditioning on A. Label the tested combination `NO_DETECTED_INCREMENT` or `REDUNDANT` according to the frozen rule. Do not call A and B “independent” because they belong to different dimensions.

## English quick instruction

Freeze definitions and outcome first. Compare against a matched baseline, then test conditional increment beyond parent signals. Report coverage and uncertainty, distinguish association from causality, guard against leakage and selection, and preserve null/underpowered results.
