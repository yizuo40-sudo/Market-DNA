---
name: market-dna-factor-discovery
description: Discover, define, and version candidate market factors as observable Points with explicit formulas, availability times, inputs, targets, and failure boundaries. Use when proposing or cleaning a factor registry.
license: Apache-2.0
---

# Factor Discovery and Definition Skill

## Use this skill when

- Naming a newly observed market condition.
- Splitting an ambiguous factor into testable variants.
- Auditing a registry for duplicate meanings, hidden look-ahead, or untestable claims.

## Required inputs

Market/universe, as-of clock, raw licensed fields, candidate idea, target and horizon (or `UNSPECIFIED`), prior registry IDs, and the intended use (exploration or frozen test).

## Procedure

1. Restate the idea without directional language. Identify the observable state, entity, event-time, and decision-time.
2. Write an exact formula, threshold, units, timezone, adjustment policy, null rule, minimum coverage, and input field names.
3. Record source IDs, license status, first-available time, and the latest legal cutoff. Reject unlicensed or unverifiable inputs from public/data use.
4. Compare with existing Points by semantic definition, not name alone. Mark `DISTINCT`, `DUPLICATE`, `SPLIT_REQUIRED`, or `UNKNOWN`; never silently merge identities.
5. Separate the definition from the claimed direction. Store the direction as a testable hypothesis with a stated alternative.
6. Set evidence state honestly: `UNTESTED`, `EXPLORATORY`, or a later frozen/OOS state only if backed by evidence.
7. Define failure boundaries: regimes, coverage, market structure, survivorship, revisions, corporate actions, transaction constraints, and invalid-data conditions.
8. Freeze a new definition version before evaluation. Preserve prior versions and failed variants.

## Output format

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

## Reference knowledge

- `knowledge/point-registry-248.csv`
- `knowledge/evidence-schema.json`
- `knowledge/README.md` (future-data and claim-integrity firewalls)

## Example (synthetic)

Idea: “strong breadth predicts continuation.” Convert only the observable part into a Point: `breadth_share = advancing_entities / eligible_entities`, with a frozen eligible universe and timestamp. Store “predicts continuation” as a separate hypothesis; do not encode it into the Point definition.

## English quick instruction

Define what is observed, not what you hope it predicts. Specify formula, time availability, source rights, population, version, duplicates, target, and failure boundaries. Freeze before testing; keep the claim separate from the measurement.
