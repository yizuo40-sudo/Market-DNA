# Market DNA v0.1.0-beta.1 — release status

Prepared 2026-12-02. Rights holder confirmed the license split. Empirical relationship data remain excluded pending provider-rights review.

## Verified source inventory

- Point Registry: 248 rows, 248 unique IDs; public candidate copy SHA-256 matches the recovered source byte-for-byte. Original row-level statuses remain unchanged. `source_ids` crosswalk is not present in reviewed material.
- Relationship map: 4,242 rows, 102 Point pairs, 14 targets, four relation-order types, nine outcome labels. Source notes identify 2023–2025 historical exploration and `PIT_PARTIAL`. Empirical rows/metrics are excluded pending provider and derived-data redistribution rights review.
- No private conversation transcript, account/trading record, credential, personal-memory dump, raw market-data file, or third-party software is included.

## Skills

Six independent Skills have Chinese `SKILL.md` and full English `SKILL.en.md` versions. Each contains use cases, required inputs, procedure, output format, references, and synthetic example.

## Runnable starter tool

- `tools/market_dna.py` is a standard-library-only CLI for descriptive comparisons of two precomputed binary conditions against one binary outcome, with timestamp and split checks.
- The supplied independent Linux record reports passing `selftest`, `demo`, and `analyze` on synthetic data. The identical source hash is present in this candidate.
- Windows execution is **NOT TESTED**. This is not a full relationship-map engine: it does not calculate factors from raw market bars, batch-build maps, infer causality, test statistical significance, or demonstrate trading returns.

## Usage comparison

One synthetic delayed-observation task was worked with and without the prescribed workflow. The no-Skill baseline included one post-cutoff row and made a premature exploratory association statement. The Skill-guided pass excluded it and retained `INSUFFICIENT_SAMPLE / UNTESTED`. `evals/run-synthetic-check.ps1` passed. This is a single process fixture, not an LLM benchmark, financial backtest, or evidence of improved forecast accuracy.

## License and release gates

- Apache-2.0 confirmed for original Skills/software/prompt code; full text in `LICENSE`.
- CC BY 4.0 confirmed for original research documentation and the Point Registry; full text in `LICENSE-DATA`.
- Attribution is “Market DNA Research Project”; see `ATTRIBUTION.md`.
- Relationship records remain blocked until provider/source terms and derived-data sharing rights are confirmed.
- Published as the public `v0.1.0-beta.1` pre-release at https://github.com/yizuo40-sudo/Market-DNA/releases/tag/v0.1.0-beta.1. Release asset hashes are recorded in `release-candidates/SHA256SUMS.txt` in the source repository.

