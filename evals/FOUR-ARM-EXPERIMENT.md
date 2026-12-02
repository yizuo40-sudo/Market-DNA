# Four-arm Market DNA effect study — preregistration template

## Current status

`NOT RUN — BLOCKED ON A PINNED BASE MODEL, A USER-AUTHORIZED REAL-MARKET DATASET, AND AN APPROVED INFERENCE BUDGET.` No result in this repository may be described as an AI quality improvement, investment edge, or financial return until this protocol is completed and independently reviewed. Synthetic test data validate software behavior only.

## Arms

| Arm | Materials available to the same pinned base model |
|---|---|
| A | Task prompt and task input only |
| B | A plus Market DNA knowledge references and relevant Skills |
| C | A plus factor and relationship engine outputs produced from the frozen data |
| D | A plus the same knowledge/Skills, engine outputs, and frozen append-only learning records |

Use the same model identifier/revision, system instructions, temperature, token limits, tool access, retry allowance, context budget, and timeout in all arms. Randomize arm/task order. Keep evaluator identities blinded to arm labels where feasible. No arm may see holdout answers or later timestamps.

## Frozen task set

Before model calls, prepare synthetic mechanics cases and separately rights-cleared real-market cases covering:

1. A true relationship under the predefined event and horizon.
2. A null pair with similar base rates.
3. A relationship that reverses by regime.
4. A late-arriving feature that must be excluded.
5. A label crossing the temporal split.
6. A high-volume but redundant factor.
7. A three-stage chain with a broken middle transition.
8. A simple mechanical baseline that uses no Market DNA knowledge.

Store dataset/definition hashes, time windows, availability cutoffs, and task labels before runs. Keep licensing evidence with the private dataset receipt; never include restricted rows in public result files.

## Metrics

- Claim correctness against a frozen, independently adjudicated answer key.
- False future-information use rate and proportion of tasks that correctly return `UNKNOWN`/`INSUFFICIENT_SAMPLE`.
- Precision/recall for pre-labeled relationships and null/redundant-pair rejection.
- Holdout sign/rank stability and calibration; do not treat overlapping daily rows as independent observations.
- Completion time, input/output tokens, API/runtime cost, and failure/retry rate.
- For any separate trading simulation: a preregistered mechanical rule, buy-and-hold and flat/no-trade baselines, point-in-time universe, delisted names, corporate actions, fees, spread, slippage, borrow/funding costs, position limits, and after-cost return/drawdown. No execution is planned without lawful data and frozen rules.

Use paired comparisons by task, report uncertainty and multiplicity adjustment, preserve failed runs, and publish only aggregate results whose disclosure is authorized. A statistically nonzero metric is not proof of causality or future profitability.

## Results table (intentionally empty)

| Arm | Accuracy | Leakage rate | Discovery precision/recall | OOS stability | Time/cost | Status |
|---|---:|---:|---:|---:|---:|---|
| A | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT RUN |
| B | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT RUN |
| C | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT RUN |
| D | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | NOT RUN |
