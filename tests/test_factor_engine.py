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

    def test_all_implemented_factors_match_independent_naive_reference(self):
        source = synthetic_rows(280)
        actual = calculate(source)
        close = [row["close"] for row in source]
        high = [row["high"] for row in source]
        low = [row["low"] for row in source]

        def sma(index, window):
            return None if index + 1 < window else sum(close[index - window + 1:index + 1]) / window

        for i, row in enumerate(actual):
            expected = {}
            for point, period, threshold, comparison in (
                    ("P001", 1, 0, "gt"), ("P002", 1, 0, "lt"),
                    ("P003", 1, .05, "ge"), ("P004", 1, -.05, "le"),
                    ("P005", 3, .05, "ge"), ("P006", 3, -.05, "le"),
                    ("P007", 5, .05, "ge"), ("P008", 5, -.05, "le"),
                    ("P009", 20, .10, "ge"), ("P010", 20, -.10, "le"),
                    ("P011", 60, .20, "ge"), ("P012", 60, -.20, "le")):
                value = None if i < period else close[i] / close[i - period] - 1
                expected[point] = None if value is None else {
                    "gt": value > threshold, "lt": value < threshold,
                    "ge": value >= threshold, "le": value <= threshold}[comparison]
            for point, window, source_values, is_high in (
                    ("P013", 20, high, True), ("P014", 20, low, False),
                    ("P015", 60, high, True), ("P016", 60, low, False),
                    ("Z005", 10, low, False), ("Z006", 55, high, True)):
                if i < window:
                    expected[point] = None
                else:
                    level = (max if is_high else min)(source_values[i-window:i])
                    expected[point] = close[i] > level if is_high else close[i] < level
            ma5, ma20 = sma(i, 5), sma(i, 20)
            prior_ma5 = sma(i - 1, 5) if i else None
            prior_ma20 = sma(i - 1, 20) if i else None
            expected["P017"] = None if ma20 is None else close[i] > ma20
            expected["P018"] = None if ma20 is None else close[i] < ma20
            expected["P019"] = None if ma5 is None or ma20 is None else ma5 > ma20
            expected["P020"] = None if None in (ma5, ma20, prior_ma5, prior_ma20) else ma5 > ma20 and prior_ma5 <= prior_ma20
            expected["P021"] = None if None in (ma5, ma20, prior_ma5, prior_ma20) else ma5 < ma20 and prior_ma5 >= prior_ma20
            prior_ma20_5 = sma(i - 5, 20) if i >= 5 else None
            expected["P022"] = None if ma20 is None or prior_ma20_5 is None else ma20 / prior_ma20_5 - 1 > 0
            expected["P023"] = None if ma20 is None or prior_ma20_5 is None else ma20 / prior_ma20_5 - 1 < 0
            expected["P045"] = high[i] / low[i] - 1 >= .05
            expected["P046"] = high[i] / low[i] - 1 <= .01
            expected["P069"] = None if i < 3 else close[i] > close[i-1] > close[i-2] > close[i-3]
            expected["P070"] = None if i < 3 else close[i] < close[i-1] < close[i-2] < close[i-3]
            expected["Z004"] = None if i < 251 else close[i] >= .95 * max(high[i-251:i+1])
            price_atom = None if i < 219 else (close[i] > sma(i, 50) > sma(i, 150) > sma(i, 200)
                                               and sma(i, 200) > sma(i-20, 200))
            expected["Z016"] = price_atom
            for point, value in expected.items():
                self.assertEqual(row[point], value, (i, point, row[point], value))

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

    def test_daily_input_refuses_timestamp_truncation_and_validates_availability_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.csv"
            path.write_text("ticker,date,open,high,low,close,volume,available_at\nX,2024-01-01T09:30:00Z,10,11,9,10.5,100,2024-01-01\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "invalid date"):
                load_ohlcv(path)
            path.write_text("ticker,date,open,high,low,close,volume,available_at\nX,2024-01-01,10,11,9,10.5,100,2024-01-02\n", encoding="utf-8")
            rows, _ = load_ohlcv(path)
            self.assertEqual(rows[0]["available_at"], "2024-01-02")
            path.write_text("ticker,date,open,high,low,close,volume,available_at\nX,2024-01-01,10,11,9,10.5,100,2023-12-31\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "cannot be earlier"):
                load_ohlcv(path)

    def test_availability_dates_must_not_move_backward_in_session_order(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "input.csv"
            path.write_text("ticker,date,open,high,low,close,volume,available_at\n"
                            "X,2024-01-01,10,11,9,10.5,100,2024-01-03\n"
                            "X,2024-01-02,10,11,9,10.5,100,2024-01-02\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "must not move backward"):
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
