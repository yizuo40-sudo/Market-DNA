# Starter tool validation evidence

Imported validation record date: 2026-12-02. The originating report is preserved in the private `next-release` work area; this public summary excludes internal paths and session details.

- `tools/market_dna.py` SHA-256: `f7de94857bb44c00969befb3ecd205dcaaab2685d6af046fbce696d2bd972c2d` (6,934 bytes).
- The supplied independent Linux test record states that a copy with the same hash passed `selftest`, `demo`, and `analyze`, using only synthetic observations.
- The recorded synthetic case had 15 input rows: 6 training and 6 holdout rows retained; one late-feature row, one training label crossing the split, and one immature/future outcome were rejected. Duplicate entity/time was rejected and insufficient-sample rates were suppressed.
- Windows execution is **NOT TESTED**. This publication environment has no usable Python interpreter available for a Windows run.
- No real market data, forecast performance, causality, or investment return was tested. Batch maps and temporal relationship types are not implemented.

The imported Linux result is attributed to the provided test record; it has not been independently rerun in this Windows environment.
