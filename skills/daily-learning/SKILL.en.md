---
name: market-dna-daily-learning
description: Run an append-only daily research cycle: score prior frozen claims first, then explain today's market and retain positive, negative, transferable, and unknown knowledge.
license: Apache-2.0
---

# Daily Learning and Negative Knowledge Skill

## When to use

Update a daily research ledger, review claims whose outcome windows have closed, or transfer a method/failure to a new task.

## Inputs

Prior frozen claims/versions; current legally available observations; prior belief state; target/outcome and scoring rules; source times/rights; and today's cutoff.

## Steps

1. Verify cutoff and source freshness; never overwrite historical as-of records.
2. Resolve yesterday's claims first under frozen outcome rules. Record score, coverage, calibration, abstentions, and unknowns.
3. Do not use today's narrative to alter yesterday's forecast or label. Separate mechanical scoring and semantic review.
4. Describe today's state using currently available facts; update belief with lineage and reason.
5. Record bounded positive knowledge; negative knowledge with failure reason/version; and unknowns/missing data.
6. Mark transferable methods as hypotheses until tested on the new task.
7. Append the record and link new/superseded versions. Retain failed and retired claims.
8. Provide a next-day list of frozen, open, and unknown questions.

## Output

Date/cutoff; yesterday's IDs/scores; today's facts/times; belief update; positive/negative/transfer knowledge; unknowns; next steps; rights/leakage notes.

## References

`knowledge/README.md`, `knowledge/evidence-schema.json`.

## Synthetic example

A frozen toy claim predicted `UP`; allowed outcome data resolves it as `DOWN`. Append a miss under the original claim. A new volatility explanation becomes an exploratory Point, not a rewrite of yesterday or a validated factor.
