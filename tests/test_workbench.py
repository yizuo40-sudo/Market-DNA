import csv
import io
import json
import tempfile
import threading
import unittest
from datetime import date, timedelta
from http.server import ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from market_dna.learning import append_study
from market_dna.server import make_handler


def csv_fixture(n=270):
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(["ticker", "date", "open", "high", "low", "close", "volume"])
    price = 100.0
    start = date(2020, 1, 1)
    for i in range(n):
        old = price
        price *= 1.01 if i % 3 else .99
        op = old
        writer.writerow(["SYN", (start + timedelta(days=i)).isoformat(), op,
                         max(op, price) * 1.01, min(op, price) * .99, price,
                         1000 * (2 if i % 10 == 0 else 1)])
    return output.getvalue()


class WorkbenchTests(unittest.TestCase):
    def test_demo_and_csv_template_endpoints_are_local_and_complete(self):
        server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler())
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base = "http://127.0.0.1:%d" % server.server_port
        try:
            demo = urlopen(base + "/api/demo.csv").read().decode("utf-8")
            self.assertTrue(demo.startswith("ticker,date,open,high,low,close,volume"))
            self.assertGreaterEqual(demo.count("\n"), 800)
            template = urlopen(base + "/api/template.csv").read().decode("utf-8")
            self.assertEqual(template, "ticker,date,open,high,low,close,volume,available_at\n")
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)

    def test_local_api_runs_factor_relation_workflow_and_appends_learning(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = Path(tmp) / "records.jsonl"
            server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(store_path=store))
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            base = "http://127.0.0.1:%d" % server.server_port
            try:
                health = json.loads(urlopen(base + "/api/health").read())
                self.assertTrue(health["learning_enabled"])
                payload = {"csv": csv_fixture(), "points": ["P001", "P013"],
                           "split": "2020-05-01", "lags": [0, 1], "minimum": 1,
                           "price_basis": "adjusted"}
                request = Request(base + "/api/analyze", data=json.dumps(payload).encode("utf-8"),
                                  headers={"Content-Type": "application/json", "Origin": base})
                result = json.loads(urlopen(request).read())
                self.assertEqual(result["report"]["schema"], "market-dna-relationship-map/0.2")
                self.assertTrue(result["report"]["edges"])
                self.assertEqual(result["report"]["time_assumptions"]["price_adjustment"], "adjusted")
                self.assertEqual(result["report"]["edges"][1]["lag_rows"], 1)
                self.assertIn("P001", result["report"]["point_definitions"])
                self.assertTrue(result["data_sha256"])
                save_payload = {"report": result["report"], "data_sha256": result["data_sha256"],
                                "supersedes": "prior-record-example"}
                save_request = Request(base + "/api/learn", data=json.dumps(save_payload).encode("utf-8"),
                                       headers={"Content-Type": "application/json", "Origin": base})
                saved = json.loads(urlopen(save_request).read())
                self.assertTrue(saved["saved"])
                lines = store.read_text(encoding="utf-8").splitlines()
                self.assertEqual(len(lines), 1)
                record = json.loads(lines[0])
                self.assertEqual(record["input_sha256"], result["data_sha256"])
                self.assertEqual(record["report"]["schema"], "market-dna-relationship-map/0.2")
                self.assertEqual(record["supersedes"], "prior-record-example")
                history = json.loads(urlopen(base + "/api/learning").read())
                self.assertTrue(history["enabled"])
                self.assertEqual(len(history["records"]), 1)
                self.assertEqual(history["records"][0]["record_id"], saved["record_id"])
            finally:
                server.shutdown()
                server.server_close()
                thread.join(timeout=3)

    def test_server_rejects_non_loopback_bind_and_cross_origin_post(self):
        from market_dna.server import serve
        with self.assertRaisesRegex(ValueError, "loopback"):
            serve("0.0.0.0", 0)
        server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler())
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            request = Request("http://127.0.0.1:%d/api/analyze" % server.server_port,
                              data=b"{}", headers={"Content-Type": "application/json", "Origin": "https://attacker.example"})
            with self.assertRaises(HTTPError) as caught:
                urlopen(request)
            self.assertEqual(caught.exception.code, 403)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=3)

    def test_append_only_learning_records_create_new_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "knowledge.jsonl"
            report = {"schema": "market-dna-relationship-map/0.2", "evidence_status": "EXPLORATORY", "edges": []}
            first = append_study(path, report, "a" * 64)
            second = append_study(path, report, "b" * 64, first["record_id"])
            rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(rows), 2)
            self.assertNotEqual(first["record_id"], second["record_id"])
            self.assertEqual(rows[0]["supersedes"], None)
            self.assertEqual(rows[1]["supersedes"], first["record_id"])


if __name__ == "__main__":
    unittest.main()
