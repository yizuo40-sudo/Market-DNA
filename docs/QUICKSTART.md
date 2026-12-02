# Market DNA 因子关系探索器 / Factor Relationship Explorer

## 这是什么

`tools/market_dna.py` 是一个本地运行的 Python CLI 起点，不需要模型、API 密钥或第三方 Python 包，使用 Python 3.9+ 标准库。它读取用户准备且有权使用的 CSV，比较两个**已计算好的二元因子** A/B 与一个**已定义好的二元结果**之间的描述性发生率。

它不会从行情 OHLCV 自动生成因子，也不是完整的关系地图引擎。当前仅支持同时发生的二元组合，不支持连续因子、A→B→C 时序传播、批量全市场地图、显著性检验、因果推断或交易回测。

## 运行

在仓库根目录打开终端：

```text
python tools/market_dna.py selftest
python tools/market_dna.py demo demo.csv
python tools/market_dna.py analyze demo.csv --split 2025-01-07T00:00:00Z --evaluation 2025-01-13T00:00:00Z --min-group 2 --output report.json
```

`demo.csv` 只含合成数据。演示中的 `--min-group 2` 仅用于显示格式，不能用于实证结论。实际研究通常应保留默认 `--min-group 30` 或在看结果前设定合理门槛；该门槛指记录数，不代表独立样本数足够。

## 输入 CSV 字段

| 字段 | 含义 |
|---|---|
| `entity` | 稳定实体标识；同一实体和 `asof` 只能有一行 |
| `asof` | 决策时点，必须含 UTC 偏移或时区 |
| `available_at` | A/B 两个输入中较晚的实际可用时间 |
| `a`, `b` | 事先定义的二元条件，只能为 `0` 或 `1` |
| `target` | 事先定义的未来二元结果，只能为 `0` 或 `1` |
| `target_available_at` | 结果真实可知时间，必须晚于 `asof` |

示例 CSV：

```csv
entity,asof,available_at,a,b,target,target_available_at
ACME,2025-01-08T10:00:00-05:00,2025-01-08T09:59:00-05:00,1,0,1,2025-01-08T16:00:00-05:00
```

样本总体、Point 版本、A/B 定义、目标、结果窗口、时区、切分时间和最小样本门槛都应在查看留出结果前冻结。操作者负责数据授权、实体历史成分、复权、公司行动及每个时间戳的真实性。

## 时间切分和输出

- `--split` 将 `asof < split` 作为训练区间，其余未成熟但已属于评估范围的记录进入留出区间。
- `--evaluation` 是目标数据的成熟截止时间。
- 自动拒绝晚于决策时间可用的特征、跨越切分点的训练标签、尚未成熟/超出评估截止的结果，以及重复实体/时点。
- 输出各区间的 A/B 四种组合计数、条件结果发生率、联合条件与 A 单独发生率之差、独立决策时间计数及拒绝行计数。
- 若分组记录数低于 `--min-group`，发生率写为 `null`，标为 `INSUFFICIENT_SAMPLE`。

结果只标为 `EXPLORATORY` / `DESCRIPTIVE_ONLY`。A、B、目标必须在真实数据应用时由研究者定义并有权使用。该工具不会验证数据源权利，也不会将关联转为预测或收益结论。

## English

`tools/market_dna.py` is a local Python 3.9+ standard-library CLI. It uses no model, API key, or third-party Python package. It compares two already-computed binary conditions (A/B) with one pre-defined binary outcome in a CSV the user is authorized to use.

It does not derive factors from raw market bars. The current starter supports only simultaneous binary conditions; it is not a batch relationship-map engine, temporal propagation engine, significance test, causal model, or trading backtest. See the examples and exact schema above. The demo is synthetic only. Keep the default minimum group size for empirical work, freeze definitions and cutoffs before inspecting holdout outcomes, and remember that a row-count threshold does not establish independent sample size.
