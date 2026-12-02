# Contributing

Market DNA welcomes reproducible improvements to the knowledge schemas, Skills, and local relationship-explorer starter.

## Before opening a change

- Use synthetic or clearly redistributable data only. Never commit vendor market data, personal account/trade records, private chats, credentials, or datasets whose terms are unclear.
- Preserve the meaning of `UNKNOWN`, `UNTESTED`, `EXPLORATORY`, `PIT_PARTIAL`, and `INSUFFICIENT_SAMPLE`; do not upgrade evidence states to make examples look successful.
- Keep as-of and availability-time checks explicit. Describe precisely which leakage cases a change does and does not address.
- Do not present descriptive rates as statistical inference, forecasting performance, causal effect, or profit evidence.
- Keep the CLI dependency-free unless a justified change is reviewed; document the Python version and all platform results.

## Local smoke check

```text
python tools/market_dna.py selftest
python tools/market_dna.py demo demo.csv
```

Use only synthetic fixtures in pull requests. Include platform, Python version, exact command, and observed result. Windows has not yet been verified for the v0.1.0-beta.1 starter.

## License

Skills/code contributions follow Apache-2.0. Research-document/data contributions follow CC BY 4.0 only when the contributor has authority to license them. By submitting a contribution, identify its source and intended license; do not submit third-party datasets.
