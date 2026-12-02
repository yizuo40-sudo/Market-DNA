---
name: market-dna-oos-validation
description: Freeze a market hypothesis, definitions, policy, forecast/outcome rules, and scoring before out-of-sample validation.
license: Apache-2.0
---

# Hypothesis Freeze and Out-of-Sample Validation Skill

## When to use

Promote an exploratory claim to a frozen test, reserve a prospective/holdout period, or audit leakage and post-hoc version changes.

## Inputs

Claim ID/lineage; Point versions; forecast rule; outcome rule; policy; population/time split; availability; baseline; scores; and permitted sources.

## Steps

1. State claim, population, target/horizon, categories including `ABSTAIN`, and counter-hypothesis.
2. Freeze forecast and outcome-classification rules separately; record immutable versions.
3. Freeze scoring, coverage, calibration, baseline, cost/capture metrics if applicable, sample minimum, and uncertainty method.
4. Audit availability and prevent future discoveries from entering past information states.
5. Reserve untouched OOS data. Log prior exposure/tuning; if the holdout was inspected, call it exploratory/contaminated.
6. Run without changes. Include abstentions, missingness, and failures.
7. Compare with baseline; report coverage, calibration, uncertainty, regimes, and failure boundaries.
8. Decide bounded pass, fail, or unknown/insufficient. A single pass is not general proof.
9. Any edit creates a new version and requires fresh OOS data.

## Output

Freeze manifest; lineage/versions; split; leakage audit; frozen metrics; complete results; uncertainty/coverage; bounded decision; prohibited interpretations; next untouched test.

## References

`knowledge/README.md`, `knowledge/evidence-schema.json`.

## Synthetic example

Before revealing a toy holdout, freeze a breadth threshold, source availability, outcome, score, and baseline. If the 10:00 value arrived at 10:02, the record is unavailable at 10:00. Do not adjust the threshold after reading outcomes.
