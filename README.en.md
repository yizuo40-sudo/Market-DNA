# Stock & Financial Market Factor Research Toolkit | Market DNA

[![Core CI](https://github.com/yizuo40-sudo/Market-DNA/actions/workflows/core-ci.yml/badge.svg?branch=main)](https://github.com/yizuo40-sudo/Market-DNA/actions/workflows/core-ci.yml)

**Test stock-market factor relationships with your own data—not just market narratives.**

Market DNA is an open-source financial-market research toolkit for **stock research, quantitative factor analysis, factor relationship mapping, and AI research agents**. It combines an original market-mapping knowledge base, AI Agent Skills, and relationship-exploration tools that work with data you are authorized to use. It helps researchers define signals, examine simultaneous and time-ordered relationships, guard against future leakage, and preserve failed evidence.

**Current scope:** the public V0.1 CLI analyzes precomputed binary conditions and outcomes, while the knowledge base and Skills can guide compatible AI agents. The frozen [V0.2 development candidate](https://github.com/yizuo40-sudo/Market-DNA/tree/v0.2-dev) adds OHLCV factor calculation and a browser workbench. This is not trading software, a proven forecasting model, or a promise of profit. Historical research does not establish predictive skill or investment returns. Use only data you are authorized to process.

## What's included

- [Knowledge index](knowledge/README.md): map theory, conditional probability, information increment, signal relations, knowledge states, and research firewalls.
- [248-row Point Registry](knowledge/point-registry-248.csv), covering 45 factor families and retaining the original evidence/status fields.
- [Relationship-data release status](knowledge/relationship-map-status.json). The source has 4,242 empirical rows, but those rows are withheld pending data-rights verification.
- Six bilingual Skills under [`skills/`](skills/): market mapping, factor definition, relationship analysis, opportunity/failure, OOS validation, and daily learning.
- [Runnable relationship-explorer CLI](tools/market_dna.py): developers can use their own authorized CSV to calculate descriptive rates for two precomputed binary conditions and a binary outcome, with as-of and split filters. Requires Python 3.9+; no third-party Python packages, model, or API key.
- [CLI quickstart](docs/QUICKSTART.md) · [roadmap](docs/ROADMAP.md) · [synthetic test and platform status](evidence/starter-tool-validation.md).
- [Bilingual usage guide](guides/USAGE.md) and [evidence schema](knowledge/evidence-schema.json).
- [Asset and rights register](rights/ASSET_REGISTER.csv).

## Use

Chat-based AI users can provide the knowledge index and a relevant Skill; the CLI is optional for them. Agent users can install a Skill according to their Agent's discovery convention. If the Agent environment permits local command execution, developers/agents can use the CLI from the Complete package; Skills do not grant file or command permissions, and IPB does not provide a built-in Agent memory service. See the [complete guide](guides/USAGE.md).

## Run it on your own data

The Complete package includes a standard-library Python CLI. It analyzes two already-computed binary conditions and one binary outcome; it does not upload/download market data or derive factors from OHLCV.

```text
python tools/market_dna.py selftest
python tools/market_dna.py demo demo.csv
python tools/market_dna.py analyze demo.csv --split 2025-01-07T00:00:00Z --evaluation 2025-01-13T00:00:00Z --output report.json
```

The CLI requires Python 3.9+ but no model, API key, or third-party Python package. A Linux synthetic-test pass is reported; Windows execution remains untested. It is a descriptive starter: continuous factors, batch maps, temporal propagation, significance tests, causal inference, and trading backtests are not supported. Small groups have no rate output. See the [quickstart](docs/QUICKSTART.md) and [validation evidence](evidence/starter-tool-validation.md).

## Downloads

Public beta: [`v0.1.0-beta.1`](https://github.com/yizuo40-sudo/Market-DNA/releases/tag/v0.1.0-beta.1). Choose a package:

| Package | Contents |
|---|---|
| [Market-DNA-Knowledge.zip](https://github.com/yizuo40-sudo/Market-DNA/releases/download/v0.1.0-beta.1/Market-DNA-Knowledge.zip) | Knowledge documents and the 248-entry Point Registry |
| [Market-DNA-Skills.zip](https://github.com/yizuo40-sudo/Market-DNA/releases/download/v0.1.0-beta.1/Market-DNA-Skills.zip) | Bilingual Skills, knowledge references, and the relationship-explorer CLI |
| [Market-DNA-Complete.zip](https://github.com/yizuo40-sudo/Market-DNA/releases/download/v0.1.0-beta.1/Market-DNA-Complete.zip) | Full source, knowledge base, Skills, CLI, guides, and validation records |

Packages contain no market vendor data or the 4,242 historical relationship rows. Extract the ZIP to read the files; running the CLI requires Python 3.9+. Review the [quickstart](docs/QUICKSTART.md) and license scope included in each package.

## Data and validation limits

The 248 Point definitions retain their supplied evidence status; the `source_ids` catalog is not present in the reviewed release material. The recovered relationship map contains 4,242 records across 102 Point pairs, 14 targets, and four temporal relationship types. Its notes flag `PIT_PARTIAL`, and the underlying data provider/contract and redistribution rights are unresolved. The empirical rows, pair details, metrics, stock identities, source observations, personal chats, and trading records are not included.

The three packages are prepared for the `v0.1.0-beta.1` public pre-release. Skills/software code use Apache-2.0; original research documentation and the 248-row Point Registry use CC BY 4.0. The 4,242 empirical relationship rows and their underlying market data remain excluded pending provider-rights review.


