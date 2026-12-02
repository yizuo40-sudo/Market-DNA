---
name: market-dna-opportunity-failure
description: Trace a candidate opportunity from discovery through confirmation, legal entry, exit, and failure, separating predictive information from capturable return.
license: Apache-2.0
---

# Opportunity Chain and Failure Skill

## When to use

Turn a market state into an opportunity lifecycle hypothesis or explain why a forecast did not lead to an executable/capturable outcome.

## Inputs

Time-stamped licensed facts; frozen definitions; legal entry constraints; availability times; costs/execution assumptions; holding/exit rules; and sample boundaries.

## Steps

1. Separate market state, observation, belief, decision, execution, and outcome.
2. Define lifecycle events before evaluation: `BIRTH`, `CONFIRM`, `ENTRY_WINDOW`, `STRENGTHEN`, `PEAK`, `DECAY`, `EXIT_WINDOW`, `DEAD`.
3. Record earliest reliable entry and first legal exit as observable events, not hindsight extrema.
4. Test limits, suspensions, settlement rules, liquidity, slippage, fees, capacity, and missing execution data.
5. Score forecast direction separately from timing, execution, and net capturability.
6. Freeze failure conditions: no confirmation, late signal, unavailable entry, invalidation, decay without exit, excessive costs, or evidence gaps.
7. Label the result as hypothesis, observed opportunity, executable under assumptions, or realized outcome.
8. Preserve misses and non-capturable cases as negative knowledge.

## Output

Lifecycle timeline; availability/decision times; entry/exit rules; constraints and cost assumptions; failure conditions; outcome/evidence/rights status; unresolved details.

## References

`knowledge/README.md`, `knowledge/evidence-schema.json`.

## Synthetic example

A fictional signal correctly identifies an upward close but arrives after the entry window. Record a directional hit only if that metric was frozen; classify capture as `NO_LEGAL_ENTRY`. Do not call it a profitable trade.
