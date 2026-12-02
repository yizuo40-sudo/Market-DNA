# Market DNA V0.2 browser demo

This is a reproducible **software workflow demo using synthetic data**. It does not show market evidence, a prediction result, or an investment return.

## Run it

1. Extract the complete project ZIP.
2. On Windows, double-click `Start-Market-DNA.cmd`. On Linux, run `./Start-Market-DNA.sh` from the extracted directory.
3. Use `examples/synthetic_ohlcv.csv`.
4. Select the 30 fully implemented Points (leave partial Z016 unchecked for this run).
5. Set split date `2020-07-01`, lags `0,1,3`, minimum group rows `5`, and price basis `unspecified`.
6. Enter the ordered chain `P001,P013,P045` and run the study.
7. Review the network, same-day heatmap, price/factor chart, and train/holdout table. Export the JSON report and append a local learning record.
8. Stop the workbench and start it again. Open the local learning log to verify that the record remains available.

## Observed result in the Windows browser acceptance

- 810 input rows across 3 synthetic tickers.
- 30 full factors selected; 2,175 pairwise relationship rows and 2 chain rows (step offsets 1 and 3).
- Simultaneous, A-leads-B, and B-leads-A relation types rendered; network, heatmap, chart, and holdout table present.
- Exported JSON report: 5,108,846 bytes.
- One learning record remained after the launcher stopped the service and started it again.

The timestamps are an artificial weekday sequence, not an exchange calendar. The status labels and rates are expected software outputs only. Do not interpret the synthetic results as evidence that any factor works in a market.

## Captured evidence

- [Initial workbench and saved-log view](../evidence/browser-workbench-synthetic-acceptance.png)
- [Relationship network, heatmap, and price chart](../evidence/browser-workbench-results.png)
- [Train/holdout relation table](../evidence/browser-workbench-holdout-table.png)
- [Learning record after restart](../evidence/browser-workbench-after-restart.png)
- [Machine-readable workflow result](../evidence/browser-workbench-synthetic-acceptance.json)
- [Restart persistence check](../evidence/browser-workbench-restart-check.json)
