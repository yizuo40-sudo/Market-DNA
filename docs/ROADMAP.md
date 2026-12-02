# Development roadmap / 后续方向

## Implemented starter

- Local CSV CLI for two precomputed binary factor conditions and one binary target.
- As-of filtering, chronological train/holdout split, late-feature rejection, training-label-crossing rejection, immature-outcome filtering, duplicate-key checks, and minimum-row suppression.
- Standard-library-only Python implementation. Linux synthetic selftest/demo/analyze are reported as passing in the imported validation record; Windows execution remains untested.

## Not implemented

1. Point Registry calculators that generate factors from raw market data.
2. Batch factor-pair analysis and relationship-map visualization.
3. Ordered A→B, B→A, and A→B→C transition/event engine.
4. Dependence-aware statistics, multiple-testing correction, confidence intervals, and independent-sample estimation.
5. Causal inference or capturable-return/transaction-cost backtesting.
6. Agent memory/database service or automatic continuous learning. Current Skills describe how an Agent should record findings; durable learning storage must be provided by the user's Agent/system.

These are future directions, not current product features. The original 4,242 empirical relation rows and unlicensed market data are not required by the CLI and remain excluded.
