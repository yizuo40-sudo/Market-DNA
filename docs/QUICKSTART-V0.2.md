# Market DNA V0.2 dev — quickstart / 快速开始

This is a development branch, not a replacement for the published V0.1 release. It processes user-provided data locally and does not download market data.

## Requirements

- Python 3.9 or newer.
- No third-party Python packages, AI API key, or GPU.
- Daily CSV columns: `ticker,date,open,high,low,close,volume`; optional `available_at`.
- Use consistent adjusted/unadjusted prices for the entire file. Each ticker/session pair must be unique. Dates use `YYYY-MM-DD`.
- A reproducible artificial sample is included at `examples/synthetic_ohlcv.csv`; its weekday sequence is not an exchange calendar and it is not real market data.

## Start the browser workbench

From the repository root:

```text
python -m market_dna workbench --store ./market-dna-learning.jsonl
```

Open `http://127.0.0.1:8765/`. Choose an out-of-sample split date and two or more implemented Points. The browser sends the selected CSV only to this computer's loopback server. Stop the server with Ctrl+C. Omit `--store` to disable persistent learning records.

The interface calculates supported factors, compares simultaneous and lagged events, optionally evaluates one selected three-Point chain, shows train and holdout rates, filters by descriptive status, and exports a JSON report. If a store path was enabled, the “append learning record” button adds a new JSONL line; previous lines are not edited. Select the included `examples/synthetic_ohlcv.csv` to try the complete path without a data provider.

## Command line

Write the complete support inventory for all 248 registry items:

```text
python -m market_dna catalog --output factor-support.json
```

Calculate supported factors from an OHLCV file:

```text
python -m market_dna factors --input prices.csv --output factor-events.csv
```

Build a relationship report directly from OHLCV:

```text
python -m market_dna map --input prices.csv --factors P001,P013,P017,P045 --split 2024-01-01 --lags 0,1,3 --chain P001,P013,P045 --minimum 30 --output study.json
```

The bundled synthetic demo can be run with:

```text
python -m market_dna map --input examples/synthetic_ohlcv.csv --factors P001,P013,P017,P045 --split 2020-07-01 --lags 0,1,3 --chain P001,P013,P045 --minimum 5 --output synthetic-study.json
```

The map builder requires 2–30 selected Points to bound pair growth. A training observation is excluded if its paired future event crosses the split. Lags count rows within each ticker, so the data should contain one row per actual session and should not silently omit sessions.

## Implemented factors and boundaries

The current full formula whitelist covers P001–P023, P045–P046, P069–P070, and Z004–Z006 (30 Points). Z016 is partial: only its documented price/SMA trend-template atom is calculated; financial and relative-strength clauses are not included. In the reviewed registry, P058/P059 have no precise `GAP` reference-price/session convention and P062–P064 have no precise `VR20` denominator/window convention, so they remain unimplemented. Every other Point is `NOT_IMPLEMENTED` pending sufficient definitions, inputs, calendar conventions, and tests. The catalog command is the authoritative current inventory.

Long-window values remain blank until enough history exists. Point-in-time evaluation uses completed daily bars. The engine does not repair survivorship bias, corporate-action adjustments, vendor revisions, delistings, missing sessions, or point-source rights. Confirm these properties before research. A successful formula calculation does not establish that a Point predicts an outcome.

## Interpretation limits

V0.2 reports exploratory rates, yearly descriptive stability, and—when at least ten date blocks are available—a date-block cluster-robust normal approximation with Benjamini–Hochberg q-values across the selected test family. This is not a full moving-block bootstrap; dependence between blocks, regime shifts, model selection and other assumptions can invalidate the approximation. It excludes training labels that cross the split. No causal effect, forecast performance, tradable strategy, or after-cost return has been demonstrated. Do not label a relationship “validated” from this build.

## 中文说明

这是独立开发分支，不替代已发布的 V0.1。程序只处理用户提供、且有权使用的数据，不下载行情。

### 环境与数据

- Python 3.9+；无需第三方 Python 包、AI API 密钥或 GPU。
- CSV 必须包含 `ticker,date,open,high,low,close,volume`，可选 `available_at`。
- 全文件使用一致的复权口径；同一证券同一交易日不能重复；日期格式为 `YYYY-MM-DD`。
- 仓库附带 `examples/synthetic_ohlcv.csv` 可供练习；它只是人工生成的工作日序列，不是交易所日历，也不是真实行情。

### 启动图形工作台

在仓库根目录运行：

```text
python -m market_dna workbench --store ./market-dna-learning.jsonl
```

浏览器打开 `http://127.0.0.1:8765/`。选择样本外切分日期和至少两个已实现 Point 后运行。浏览器只把 CSV 发给本机回环地址；按 Ctrl+C 停止服务。省略 `--store` 可关闭持久化学习记录。

界面会计算支持的因子，比较同时关系和滞后关系，可选运行三阶段关系链，展示训练集和样本外条件率，并支持按描述性状态筛选、导出 JSON。启用 `--store` 后，点击“追加到本地学习记录”会新增一行 JSONL，不覆盖旧记录。选择仓库自带的 `examples/synthetic_ohlcv.csv` 即可练习完整流程。

### 命令行与支持清单

生成覆盖全部 248 项的支持状态清单：

```text
python -m market_dna catalog --output factor-support.json
```

计算已支持因子：

```text
python -m market_dna factors --input prices.csv --output factor-events.csv
```

直接生成关系报告：

```text
python -m market_dna map --input prices.csv --factors P001,P013,P017,P045 --split 2024-01-01 --lags 0,1,3 --chain P001,P013,P045 --minimum 30 --output study.json
```

为控制组合数量，每次关系分析需选择 2 至 30 个 Point。训练集里，如果未来配对事件跨越切分日期，该观察会被排除。滞后按每个证券的输入行数计算，因此不要无提示地漏掉交易日。

当前完整公式白名单为 P001–P023、P045–P046、P069–P070 及 Z004–Z006（30 项）。Z016 仅实现定义里的价格/SMA趋势子项，未包含财务和相对强弱条件。经核对的注册表中 P058/P059 的 `GAP` 参考价/时段定义不完整，P062–P064 的 `VR20` 分母和窗口定义不完整，因此暂不计算。其余 Point 因定义、输入、日历约定或测试不足而标记 `NOT_IMPLEMENTED`。请以 `catalog` 命令生成的清单为准。

长窗口历史不足时输出空值。引擎使用已完成日线数据，但不会修复幸存者偏差、复权错误、供应商回溯修订、退市样本、缺失交易日或数据授权问题。公式能计算，不代表该 Point 已有预测价值。

V0.2 当前提供探索性条件率、按年描述稳定性；样本外至少有十个日期分块时，还会计算按日期聚类的正态近似标准误和本次检验家族内的 Benjamini–Hochberg q 值。它不是完整的移动分块自助法；块间依赖、市场状态切换、模型选择等仍可能使近似失效。训练标签跨越切分日期会被剔除。当前没有证明因果、预测能力、可交易策略或扣费后收益，不要把结果称为“已验证关系”。
