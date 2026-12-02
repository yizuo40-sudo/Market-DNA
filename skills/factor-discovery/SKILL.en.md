---
name: market-dna-factor-discovery
description: Discover and define candidate market factors as observable, versioned Points with formulas, availability, inputs, targets, and failure boundaries.
license: Apache-2.0
---

# Factor Discovery and Definition Skill

## When to use

Name a newly observed condition, split an ambiguous factor into testable variants, or audit a registry for duplicates, look-ahead, and untestable claims.

## Inputs

Market/universe; as-of clock; licensed raw fields; candidate idea; target/horizon or `UNSPECIFIED`; prior registry IDs; and task stage.

## Steps

1. Restate the idea without directional language. Identify observable state, entity, event time, and decision time.
2. Specify exact formula, threshold, units, timezone, adjustment and null policies, coverage minimum, and input names.
3. Record source IDs, rights, first-available time, and legal cutoff. Exclude unlicensed/unverifiable inputs from public/data use.
4. Compare semantic definitions with prior Points; label `DISTINCT`, `DUPLICATE`, `SPLIT_REQUIRED`, or `UNKNOWN`. Never silently merge identities.
5. Separate the measurement from its directional claim. Store direction as a falsifiable hypothesis.
6. Mark evidence `UNTESTED`, `EXPLORATORY`, or an evidence-backed later state.
7. State failure boundaries: regimes, coverage, survivorship, revisions, corporate actions, execution constraints, and invalid-data conditions.
8. Freeze a new version before evaluation and preserve failed variants.

## Output

```yaml
point_id: temporary-or-assigned-id
definition_version: v1
name: plain observable name
formula: exact expression
raw_inputs: [source.field]
asof_time: timestamp-with-timezone
first_available_rule: explicit rule
target: explicit target or UNSPECIFIED
horizon: explicit interval or UNSPECIFIED
claimed_direction: HYPOTHESIS_ONLY
evidence_status: UNTESTED
duplicate_check: DISTINCT | DUPLICATE | SPLIT_REQUIRED | UNKNOWN
failure_boundaries: []
data_rights: VERIFIED | RESTRICTED | UNKNOWN
```

## References

`knowledge/point-registry-248.csv`, `knowledge/evidence-schema.json`, `knowledge/README.md`.

## Synthetic example

Do not encode “strong breadth predicts continuation” into a factor. Define the observable separately, e.g. advancing entities divided by the frozen eligible universe at a specified timestamp. Test continuation as a separate hypothesis.
