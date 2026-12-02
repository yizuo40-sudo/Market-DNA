---
name: market-dna-daily-learning
description: Run an append-only daily market learning cycle that scores prior frozen claims before explaining today's market, preserving positive knowledge, failures, unknowns, and transferable methods.
license: Apache-2.0
---

# Daily Learning and Negative Knowledge Skill

## Use this skill when

- Updating a daily research ledger.
- Reviewing forecasts or claims whose outcome window has closed.
- Carrying a finding, failure, or method to a new day/task.

## Required inputs

Prior frozen predictions/claims and their versions; latest legally available observations; prior belief/knowledge state; target/outcome rules; scoring rules; source timestamps/rights; and today's cutoff.

## Procedure

1. Verify the daily cutoff and source freshness. Never overwrite historical as-of records.
2. Resolve yesterday's frozen outcomes first using the already frozen outcome rule. Record score, coverage, calibration, abstention, and unknowns.
3. Do not use today's explanation to alter yesterday's forecast or label. Keep mechanical evaluation separate from semantic interpretation.
4. Describe today's state from currently available facts, then update belief state with lineage and reason for change.
5. Store positive knowledge with its exact boundary; store negative knowledge with failure reason, affected version, and forbidden recurrence; store unknowns and missing data explicitly.
6. Classify transfer knowledge as a method hypothesis, not an established result. Require a new task-specific test.
7. Append today's record and link superseded/new versions. Retain stale, failed, and retired claims for audit.
8. Produce a short next-day checklist stating what is frozen, what is open for discovery, and what remains unknown.

## Output format

Date/as-of; yesterday's claim IDs and frozen scores; today's facts and availability; belief update with lineage; positive/negative/transfer knowledge; unknowns; next-step checklist; data-rights and leakage notes.

## Reference knowledge

- `knowledge/README.md` (append-only history, positive/negative/transfer knowledge)
- `knowledge/evidence-schema.json`

## Example (synthetic)

Yesterday's frozen toy claim predicted `UP`; today's allowed outcome data resolves it as `DOWN`. Record a miss under the original claim ID. Today's narrative may suggest a new volatility condition, but add it as a new exploratory Point; do not rewrite yesterday or declare the new factor validated.

## English quick instruction

Score closed claims first, under frozen rules. Then describe today's available facts and update beliefs. Append all outcomes, negative knowledge, and unknowns. Transfer methods as hypotheses, never as evidence. Keep time, claim identity, and licensing intact.
