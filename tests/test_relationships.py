import unittest
from datetime import date, timedelta

from market_dna.relationships import build_map


def event_panel(count=18):
    rows = []
    start = date(2024, 1, 1)
    for i in range(count):
        a = i % 2 == 0
        b = (i - 1) % 4 == 0
        c = (i - 2) % 6 == 0
        rows.append({"ticker": "SYN", "date": (start + timedelta(days=i)).isoformat(),
                     "P001": a, "P002": b, "P003": c})
    return rows


class RelationshipMapTests(unittest.TestCase):
    def test_split_drops_training_outcomes_that_cross_cutoff(self):
        report = build_map(event_panel(), ["P001", "P002"], "2024-01-10", [0, 1], minimum=1)
        edge = next(row for row in report["edges"] if row["relation"] == "A_LEADS_B")
        self.assertGreater(edge["split"]["train_cross_split_outcomes_excluded"], 0)
        self.assertEqual(edge["split"]["holdout"]["inference_status"], "NOT_ENOUGH_DATE_BLOCKS")
        self.assertIn("Association is not causation.", report["limits"])

    def test_split_uses_availability_date_and_lag_requires_chronological_information(self):
        rows = event_panel(12)
        for row in rows:
            row["available_at"] = (date.fromisoformat(row["date"]) + timedelta(days=20)).isoformat()
        report = build_map(rows, ["P001", "P002"], "2024-01-10", [1], minimum=1)
        edge = report["edges"][0]
        self.assertEqual(edge["split"]["train"]["rows"], 0)
        self.assertEqual(report["time_assumptions"]["event_time"], "available_at date when supplied; otherwise session date")
        self.assertIn("not an exchange-calendar session count", report["time_assumptions"]["lag_basis"])
        self.assertEqual(report["time_assumptions"]["price_adjustment"], "unspecified")

    def test_price_basis_is_explicit_and_restricted_to_supported_values(self):
        report = build_map(event_panel(), ["P001", "P002"], "2024-01-10", [0], minimum=1,
                           price_basis="adjusted")
        self.assertEqual(report["time_assumptions"]["price_adjustment"], "adjusted")
        with self.assertRaisesRegex(ValueError, "price_basis"):
            build_map(event_panel(), ["P001", "P002"], "2024-01-10", [0], minimum=1,
                      price_basis="auto-detected")

        delayed = event_panel(4)
        for index, row in enumerate(delayed):
            row["available_at"] = (date(2024, 1, 10) - timedelta(days=index)).isoformat()
        report = build_map(delayed, ["P001", "P002"], "2024-01-03", [1], minimum=1)
        self.assertEqual(report["edges"][0]["split"]["train"]["rows"], 0)
        self.assertEqual(report["edges"][0]["split"]["holdout"]["rows"], 0)

    def test_lag_inputs_require_integers(self):
        with self.assertRaisesRegex(ValueError, "lags must be nonnegative"):
            build_map(event_panel(), ["P001", "P002"], "2024-01-10", [1.5])

    def test_both_directions_and_three_stage_chain_are_created(self):
        report = build_map(event_panel(), ["P001", "P002", "P003"], "2024-01-10",
                           [0, 1], chains=[["P001", "P002", "P003"]], minimum=1)
        relations = {row["relation"] for row in report["edges"]}
        self.assertIn("SIMULTANEOUS", relations)
        self.assertIn("A_LEADS_B", relations)
        self.assertIn("B_LEADS_A", relations)
        self.assertEqual(len(report["chains"]), 1)
        self.assertEqual(report["chains"][0]["relation"], "A_THEN_B_THEN_C")

    def test_date_block_uncertainty_and_bh_correction_are_reported_when_eligible(self):
        report = build_map(event_panel(120), ["P001", "P002", "P003"], "2024-02-10",
                           [0, 1], minimum=1, block_size=3, minimum_blocks=5)
        self.assertEqual(report["multiple_testing"]["method"], "Benjamini-Hochberg")
        eligible = [edge["split"]["holdout"] for edge in report["edges"]
                    if edge["split"]["holdout"].get("p_value") is not None]
        self.assertTrue(eligible)
        self.assertTrue(all(item["q_value_bh"] is not None for item in eligible))
        self.assertTrue(all(len(item["confidence_interval_95"]) == 2 for item in eligible))
        self.assertIn("EXPLORATORY_DATE_BLOCK_CLUSTER_NORMAL_APPROXIMATION",
                      {item["inference_status"] for item in eligible})

    def test_small_groups_do_not_get_inference_values(self):
        report = build_map(event_panel(120), ["P001", "P002"], "2024-02-10",
                           [1], minimum=100, block_size=3, minimum_blocks=5)
        holdout = report["edges"][0]["split"]["holdout"]
        self.assertEqual(holdout["inference_status"], "INSUFFICIENT_SAMPLE")
        self.assertNotIn("p_value", holdout)
        self.assertNotIn("confidence_interval_95", holdout)

    def test_pair_growth_is_bounded_and_chain_requires_selected_points(self):
        with self.assertRaisesRegex(ValueError, "between 2 and 30"):
            build_map(event_panel(), ["P%03d" % i for i in range(31)], "2024-01-10")
        with self.assertRaisesRegex(ValueError, "three distinct selected"):
            build_map(event_panel(), ["P001", "P002"], "2024-01-10", chains=[["P001", "P002", "P003"]])


if __name__ == "__main__":
    unittest.main()
