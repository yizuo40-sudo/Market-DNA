# Market DNA | Financial Market Factor Research & Relationship Mapping

**Turn stock-market ideas into testable factor research—not confident-sounding guesses.**

Market DNA is an open-source financial-market research toolkit for **stock research, quantitative factor analysis, factor relationship mapping, and AI research agents**. It combines an original market-mapping knowledge base, AI Agent Skills, and relationship-exploration tools that work with data you are authorized to use. It helps researchers define signals, examine simultaneous and time-ordered relationships, guard against future leakage, and preserve failed evidence.

**What it is today:** the knowledge base and Skills can guide compatible AI agents; the V0.1 CLI analyzes precomputed binary conditions and outcomes; the frozen V0.2 trial candidate adds OHLCV factor calculation and a browser workbench. It is not trading software, a proven forecasting model, or a promise of profit. Historical research does not establish predictive skill or investment returns. Use only data you are authorized to process.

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

## V0.2 Research Beta trial candidate (development branch, not an official release)

The V0.2 development candidate is frozen while independent external testing conditions are arranged. It is not an official release and does not replace V0.1. The V0.1.0-beta.1 release and its three packages remain unchanged.

**Try it:** open the public [`v0.2-dev` source branch](https://github.com/yizuo40-sudo/Market-DNA/tree/v0.2-dev), or [download the complete branch ZIP](https://github.com/yizuo40-sudo/Market-DNA/archive/refs/heads/v0.2-dev.zip). Extract the full folder, then double-click `Start-Market-DNA.cmd` on Windows or run `./Start-Market-DNA.sh` on Linux. In the workbench, choose **Try synthetic demo** to explore the flow without a market-data file. This demo exercises software behavior only; it is not market evidence.

The candidate includes local OHLCV CSV validation; calculation for 30 fully implemented formula Points and one partial Point; simultaneous, lead/lag, and selected three-stage relationship analysis; train/holdout time splits; a local browser workbench; JSON/Markdown report export; and optional append-only local research records. Basic use needs no GPU, AI model, API key, or third-party Python package. On Windows, the launcher can download and verify a private Python runtime after user consent; Linux uses distribution-provided Python 3.9+.

### Current UI preview / synthetic demo

This screenshot shows the current workbench running its one-click synthetic example, including the relationship network, heatmap, price chart, and bilingual control. The data are generated software fixtures; this demonstrates workflow execution only, not market research.

The workbench also offers a blank CSV template, bilingual repair hints for common file-format errors, and JSON or readable Markdown report downloads.

![Market DNA V0.2 local workbench running the bundled synthetic-data demo](evidence/browser-stage4-demo.png)

**Known limits:** only 30 of 248 Points are fully implemented; Z016 is partial and 217 are unsupported. Statistics are exploratory descriptions and do not establish causality, forecasting, or profitability. Date-block approximations and BH q-values do not remove bias from nonstationarity, model selection, or residual dependence. Lags count input rows rather than official exchange sessions; the declared price-adjustment basis is not verified by the software. The tool does not correct corporate actions, survivorship bias, delistings, or missing sessions. There is no A-share validation, after-cost strategy-return validation, or demonstrated AI capability gain. Independent clean-Windows first-install acceptance and the AI comparison await suitable external test conditions. See the [V0.2 status and operating guide](docs/V0.2-STATUS.md) for the full scope and status.

On Windows, extract the complete ZIP and double-click `Start-Market-DNA.cmd`. If Python 3.9+ is missing, the launcher asks before downloading the official Python 3.14.10 x64 embeddable runtime from python.org (about 12 MB). It verifies the pinned SHA-256 and keeps the runtime under the application folder without changing PATH or Python registry entries. The launcher opens the browser after the loopback service is ready. Research records go under `user-data/`, outside source control.

On Linux, run `./Start-Market-DNA.sh` from the extracted repository. It uses Python 3.9+ from the distribution; if missing, install Python through the distribution's official method and retry. Neither platform needs a GPU, paid AI, API key, or third-party Python package. The synthetic browser workflow was manually exercised on Windows, but a separate clean Windows OS image has not been accepted.

Manual launch for developers with Python already installed:

```text
python -m market_dna workbench --store ./market-dna-learning.jsonl
```

Then open `http://127.0.0.1:8765/` and import an authorized daily CSV. The server binds only to loopback and processes the CSV locally. Windows auto-bootstrap currently targets x64. See the [bilingual V0.2 quickstart](docs/QUICKSTART-V0.2.md).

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


