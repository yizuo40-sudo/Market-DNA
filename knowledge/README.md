# Market DNA Knowledge Base

## Scope

This knowledge base captures a research process, not an investment result. It keeps observations, features, relationships, beliefs, claims, decisions, and realized outcomes distinct.

## Core map model

1. **Reality**: the market state, including events that may not yet be observable.
2. **Fact**: a source-backed observation with an availability timestamp and provenance.
3. **Point@Time**: a precisely defined state derived only from information available at that time.
4. **Line@Time**: a candidate relation between points, tested for direction, lag, conditions, and incremental information.
5. **Plane@Time**: a conditional combination of points or lines; a useful representation, not proof of causality.
6. **3D State**: a structured cross-section of market, breadth/participation, leadership/risk, and other defined dimensions.
7. **3.5D Temporal Map**: the state plus transitions, order, duration, and event timing. The “.5D” label is the project’s research shorthand, not a standard scientific unit.
8. **Opportunity Map**: a map of candidate conditions and their lifecycle. It is not an alpha claim or an executable strategy by itself.

Every object is time-stamped and versioned. A relationship earns inclusion through evidence; different dimension labels alone do not establish information independence.

## Conditional probability and information

For a frozen target and horizon, compare the target distribution under a condition with a matched baseline. Record sample size, unique dates and entities, regime, missingness, and uncertainty. Then test whether a candidate adds information conditional on its parent signals and known controls. A marginal association can be redundant, confounded, unstable, or untradeable.

Use these labels as research outcomes, not universal truth classes: `ENHANCEMENT`, `TRANSITION_INCREMENT`, `REDUNDANT`, `WEAKENING`, `CONFLICT`, `NO_DETECTED_INCREMENT`, `INSUFFICIENT_SAMPLE`, `WAITING_DATA`, and `CONTROL_ONLY`. A non-significant or unavailable result is not evidence that a relation is impossible.

“Resonance” means multiple signals jointly change a frozen conditional distribution beyond the chosen baseline. “Conflict” means their joint behavior challenges a specified directional or transition claim. Neither term implies causation. Test interaction, conditional increment, stability, and failure boundaries separately.

## Signal lifecycle

Track candidate signal effects as:

`DISCOVERED → TESTABLE → FROZEN → VALIDATING → ACTIVE / WEAKENING / CONFLICTED / FAILED / RETIRED`

For an opportunity hypothesis, distinguish amplification, attenuation, suppression, reversal, emergence, decay, and failure. Define each outcome before examining its evaluation window. Preserve unknown and abstain states.

## Knowledge types

- **Positive knowledge**: a bounded claim that survived its stated test. Keep the tested population, time, target, horizon, and uncertainty.
- **Negative knowledge**: a failed, redundant, unstable, leaked, or non-capturable claim, including the conditions and reason. Never erase it to make a later narrative look clean.
- **Transfer knowledge**: a method or constraint that may generalize to a new task. Mark it as a hypothesis until it passes that task’s own tests.

Historical daily records are append-only. New information may update the present belief state, but must not rewrite what was knowable or believed at a past decision time.

## Research firewalls

1. **Future-data firewall**: every input has an availability time; use no information unavailable at the decision time.
2. **Future-derived-knowledge firewall**: later discoveries cannot be backfilled into an earlier decision or training state.
3. **Claim-integrity firewall**: preserve claim identity, definition version, policy version, and scoring semantics.
4. **Knowledge-continuity firewall**: preserve legally acquired prior knowledge and negative results; do not revive retired claims without a new version and new test.

## Evidence and limitations

The Point Registry contains 248 unique definitions across 45 factor families. Its row-level evidence fields include historical-exploration and untested states; all fields are retained. The registry's `source_ids` are preserved as supplied, but their source catalog is not present in the reviewed package and remains unresolved. Do not upgrade the records' evidence. The recovered relationship map has 4,242 rows across 102 point pairs, 14 targets, and four relation-order types. Its notes flag `PIT_PARTIAL`; underlying market-data provenance and redistribution rights are unresolved. Accordingly, the candidate publishes the taxonomy and count metadata only, not empirical rows, metrics, stock identities, or raw source data.

Use [`evidence-schema.json`](evidence-schema.json) for a portable evidence record. The source relationship taxonomy is listed in [`relationship-taxonomy.csv`](relationship-taxonomy.csv), with bounded label meanings in [`relationship-classifications.csv`](relationship-classifications.csv).
