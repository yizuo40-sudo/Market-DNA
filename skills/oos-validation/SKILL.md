---
name: market-dna-oos-validation
description: Freeze a market hypothesis, its identity, definitions, policy, forecast rule, outcome rule, and scoring before out-of-sample evaluation. Use for prospective tests or guarded historical holdouts.
license: Apache-2.0
---

# Hypothesis Freeze and Out-of-Sample Validation Skill

## Use this skill when

- Promoting an exploratory claim to a frozen test.
- Reserving a time period or population for sample-out validation.
- Auditing a claim for leakage, version drift, or post-hoc threshold changes.

## Required inputs

Claim ID and prior lineage; Point versions; forecast rule; outcome-classification rule; policy version; population and date split; availability timestamps; baselines; scores; and permitted source data.

## Procedure

1. Write the claim, population, target, horizon, forecast categories including `ABSTAIN`, and counter-hypothesis.
2. Freeze separately the forecast rule and the outcome-classification rule. Record identity/version hashes or immutable references.
3. Freeze scoring: coverage, confusion measures, calibration, baseline, cost/capture measures (if relevant), minimum sample and uncertainty method.
4. Establish the temporal firewall. Ensure all features and learned knowledge were available at each decision time. Prevent later discoveries from entering earlier states.
5. Reserve untouched OOS observations. Document all prior exposure, repeated looks, tuning, and exclusions. If the holdout was already inspected, label it contaminated/exploratory.
6. Run the test without changing definitions. Record all cases, including abstentions, missing data, and failed runs.
7. Compare with baseline and report coverage, calibration, uncertainty, regime slices, and failure boundaries. Do not rename mechanical accuracy as investment success.
8. Decide `OOS_PASSED_BOUNDED`, `FAILED`, or `UNKNOWN/INSUFFICIENT`; specify the bounded conditions. Passing one test does not prove generalization.
9. Any change creates a new claim/definition/policy version and requires a fresh OOS sample.

## Output format

Freeze manifest; lineage and versions; split definition; leakage audit; frozen metrics; complete results; uncertainty and coverage; decision; prohibited interpretations; next untouched test.

## Reference knowledge

- `knowledge/README.md` (four firewalls, claim integrity, daily append-only learning)
- `knowledge/evidence-schema.json`

## Example (synthetic)

Before revealing a toy validation block, freeze: “A breadth Point exceeds 60% at 10:00 and predicts the toy target at close.” Freeze its source availability, exact threshold, target, scoring, and baseline. If the 10:00 breadth value was published at 10:02, the test fails the as-of rule; do not shift the threshold after inspecting outcomes.

## English quick instruction

Freeze claim, definitions, forecast and outcome rules, policy, split, and scoring. Audit availability. Protect an untouched holdout; if already seen, relabel it. Include abstentions and uncertainty; any modification starts a new version and new test.
