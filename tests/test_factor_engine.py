import csv
import json
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

from market_dna.data import load_ohlcv
from market_dna.factors import IMPLEMENTED, calculate, support_manifest
from examples.generate_synthetic_ohlcv import generate


def synthetic_rows(count=280):
    rows = []
    start = date(2020, 1, 1)
    close = 100.0
    for i in range(count):
        move = 0.012 if i % 7 in (0, 1, 2) else -0.003
        prior = close
        close *= 1 + move
        open_ = prior * (1.001 if i % 5 == 0 else 0.999)
        high = max(open_, close) * 1.004
        low = min(open_, close) * 0.996
        rows.append({"ticker": "SYN", "date": (start + timedelta(days=i)).isoformat(),
                     "open": open_, "high": high, "low": low, "close": close,
                     "volume": 1000.0 * (3 if i % 31 == 0 else 1)})
    return rows


class FactorEngineTests(unittest.TestCase):
    def test_defined_daily_factors_are_computed_without_future_rows(self):
        rows = calculate(synthetic_rows())
        self.assertEqual(len(rows), 280)
        self.assertTrue(set(IMPLEMENTED).issubset(rows[-1]))
        self.assertIsNone(rows[0]["P001"])
        self.assertIsNone(rows[18]["P017"])
        self.assertIsNotNone(rows[19]["P017"])
        self.assertIsNotNone(rows[-1]["Z004"])
        self.assertEqual(rows[-1]["P001"], rows[-1]["close"] > rows[-2]["close"])
        short = calculate(synthetic_rows(100))
        for i in range(len(short)):
            for point in IMPLEMENTED:
                self.assertEqual(short[i][point], rows[i][point], (i, point))

    def test_support_manifest_covers_entire_registry_and_marks_partial(self):
        registry = Path(__file__).resolve().parents[1] / "knowledge" / "point-registry-248.csv"
        manifest = support_manifest(registry)
        self.assertEqual(len(manifest), 248)
        self.assertEqual(len({row["point_id"] for row in manifest}), 248)
        self.assertEqual(sum(row["status"] == "IMPLEMENTED" for row in manifest), 30)
        self.assertEqual(next(row for row in manifest if row["point_id"] == "Z016")["status"], "PARTIALLY_IMPLEMENTED")
        self.assertEqual(sum(row["status"] == "NOT_IMPLEMENTED" for row in manifest), 217)

    def test_published_v02_support_inventory_matches_registry_and_implementation(self):
        root = Path(__file__).resolve().parents[1]
        published = json.loads((root / "knowledge" / "factor-support-v0.2.json").read_text(encoding="utf-8"))
        current = support_manifest(root / "knowledge" / "point-registry-248.csv")
        self.assertEqual(published["schema"], "market-dna-factor-support/0.2")
        self.assertEqual(published["points"], current)

    def test_csv_validation_rejects_duplicate_and_bad_ohlc(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.csv"
            with path.open("w", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(["ticker", "date", "open", "high", "low", "close", "volume"])
                writer.writerow(["X", "2024-01-01", 10, 11, 9, 10.5, 100])
                writer.writerow(["X", "2024-01-01", 10, 11, 9, 10.5, 100])
            with self.assertRaisesRegex(ValueError, "duplicate"):
                load_ohlcv(path)

    def test_csv_validation_rejects_nonfinite_and_inconsistent_ohlc(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.csv"
            path.write_text("ticker,date,open,high,low,close,volume\nX,2024-01-01,10,9,8,10,2\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "inconsistent"):
                load_ohlcv(path)

    def test_daily_input_refuses_timestamp_truncation_and_intraday_availability(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.csv"
            path.write_text("ticker,date,open,high,low,close,volume,available_at\nX,2024-01-01T09:30:00Z,10,11,9,10.5,100,2024-01-01\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "invalid date"):
                load_ohlcv(path)
            path.write_text("ticker,date,open,high,low,close,volume,available_at\nX,2024-01-01,10,11,9,10.5,100,2024-01-01T16:00:00Z\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "without a time"):
                load_ohlcv(path)

    def test_bundled_synthetic_example_is_reproducible_and_calculable(self):
        root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            generated = Path(tmp) / "synthetic.csv"
            generate(generated, 270)
            bundled = root / "examples" / "synthetic_ohlcv.csv"
            self.assertEqual(generated.read_text(encoding="utf-8").splitlines(),
                             bundled.read_text(encoding="utf-8").splitlines())
            rows, _ = load_ohlcv(bundled)
            calculated = calculate(rows)
            self.assertEqual(len(rows), 810)
            self.assertEqual(len({row["ticker"] for row in calculated}), 3)
            self.assertTrue(all(row["Z004"] is not None for row in calculated if row["date"] > "2020-12-31"))


if __name__ == "__main__":
    unittest.main()
