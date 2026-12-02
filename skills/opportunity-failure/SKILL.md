---
name: market-dna-opportunity-failure
description: Map a candidate opportunity from discovery through confirmation, legal entry, holding, exit, and failure. Use to distinguish an Opportunity Map from predictive alpha and capturable returns.
license: Apache-2.0
---

# Opportunity Chain and Failure Skill

## Use this skill when

- Turning a market state into an opportunity lifecycle hypothesis.
- Investigating why a forecast did not become an executable or capturable outcome.
- Defining entry, exit, decay, invalidation, and transaction-cost boundaries.

## Required inputs

Timestamped licensed facts; frozen opportunity/target definitions; legal entry constraints; price/volume availability timing; costs and execution assumptions; holding/exit rules; and sample/exposure boundaries.

## Procedure

1. Separate market state, observation, belief, decision, execution, and outcome.
2. Define lifecycle events before evaluation: `BIRTH`, `CONFIRM`, `ENTRY_WINDOW`, `STRENGTHEN`, `PEAK`, `DECAY`, `EXIT_WINDOW`, `DEAD`.
3. Record the earliest reliable entry and first legal exit as observable events, not hindsight extrema. Include when the information became available.
4. Test reachability and execution constraints: limits, suspensions, T+1 or other rules, liquidity, slippage, fees, capacity, and missing execution data.
5. Separate direction/forecast quality from opportunity timing and net capturability. A correct label with no legal entry or positive net outcome is not an executable success.
6. Freeze failure conditions: no confirmation, late signal, unavailable entry, invalidation, decay without exit, excessive costs, or evidence gaps.
7. Classify the result as hypothesis, observed opportunity, executable under assumptions, or realized outcome. Name assumptions and uncertainty.
8. Preserve misses and non-capturable cases as negative knowledge.

## Output format

Lifecycle timeline; availability/decision times; entry and exit rules; constraints; gross and net assumptions; failure conditions; outcome status; evidence and data-rights references; unresolved details.

## Reference knowledge

- `knowledge/README.md` (Opportunity Map is not an alpha map; predictive information is not capturable return)
- `knowledge/evidence-schema.json`

## Example (synthetic)

A fictional signal correctly identifies an up move by the close, but it becomes observable only after the simulated entry window. Record a direction hit if that metric was frozen, but classify capture as `NO_LEGAL_ENTRY`. Do not call it a profitable trade.

## English quick instruction

Trace state → observation → belief → decision → execution → outcome. Freeze lifecycle and failure rules. Identify legal, observable entry/exit times and net constraints. Report prediction, execution, and capture as separate outcomes.
