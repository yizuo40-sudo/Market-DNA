"""Loopback-only browser workbench API; no remote access or third-party assets."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import hashlib
import json
from pathlib import Path
from urllib.parse import urlparse

from .data import parse_ohlcv_text
from .factors import calculate, support_manifest
from .learning import append_study, read_recent
from .relationships import build_map


STATIC = Path(__file__).resolve().parent / "static"
EXAMPLE_CSV = Path(__file__).resolve().parent.parent / "examples" / "synthetic_ohlcv.csv"
CSV_TEMPLATE = "ticker,date,open,high,low,close,volume,available_at\n"
MAX_BODY = 25 * 1024 * 1024


def make_handler(store_path=None, registry_path=None):
    registry_path = registry_path or (Path(__file__).resolve().parent.parent / "knowledge" / "point-registry-248.csv")

    class Handler(BaseHTTPRequestHandler):
        server_version = "MarketDNA-Local/0.2"

        def _send(self, status, content, content_type):
            data = content.encode("utf-8") if isinstance(content, str) else content
            self.send_response(status)
            self.send_header("Content-Type", content_type)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.send_header("Referrer-Policy", "no-referrer")
            self.send_header("Content-Security-Policy", "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self' 'unsafe-inline'; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
            self.end_headers()
            self.wfile.write(data)

        def _json(self, status, value):
            self._send(status, json.dumps(value, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

        def do_GET(self):
            route = urlparse(self.path).path
            if route == "/":
                self._send(200, (STATIC / "dashboard.html").read_text(encoding="utf-8"), "text/html; charset=utf-8")
            elif route == "/api/health":
                self._json(200, {"status": "ready", "version": "0.2.0-dev", "learning_enabled": bool(store_path), "network": "loopback-only"})
            elif route == "/api/points":
                self._json(200, {"points": support_manifest(registry_path)})
            elif route == "/api/demo.csv":
                self._send(200, EXAMPLE_CSV.read_text(encoding="utf-8-sig"), "text/csv; charset=utf-8")
            elif route == "/api/template.csv":
                self._send(200, CSV_TEMPLATE, "text/csv; charset=utf-8")
            elif route == "/api/learning":
                if not store_path:
                    self._json(200, {"enabled": False, "records": []})
                else:
                    self._json(200, {"enabled": True, "records": read_recent(store_path)})
            else:
                self._json(404, {"error": "not found"})

        def do_POST(self):
            if self.headers.get("Origin") not in (None, "http://127.0.0.1:%d" % self.server.server_port,
                                                    "http://localhost:%d" % self.server.server_port):
                self._json(403, {"error": "origin rejected; use the local workbench URL"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
            except ValueError:
                self._json(400, {"error": "invalid content length"})
                return
            if length <= 0 or length > MAX_BODY:
                self._json(413, {"error": "request must be between 1 byte and 25 MiB"})
                return
            try:
                body = json.loads(self.rfile.read(length).decode("utf-8"))
                route = urlparse(self.path).path
                if route == "/api/analyze":
                    self._analyze(body)
                elif route == "/api/learn":
                    self._learn(body)
                else:
                    self._json(404, {"error": "not found"})
            except (ValueError, TypeError, KeyError) as exc:
                self._json(400, {"error": str(exc)})

        def _analyze(self, body):
            text = body.get("csv", "")
            if not isinstance(text, str) or not text.strip():
                raise ValueError("select an OHLCV CSV file")
            rows, _ = parse_ohlcv_text(text)
            calculated = calculate(rows)
            points = body.get("points", [])
            if not isinstance(points, list):
                raise ValueError("points must be a list")
            lags = body.get("lags", [0, 1, 3])
            chains = body.get("chains", [])
            report = build_map(calculated, points, body["split"], lags, chains,
                               int(body.get("minimum", 30)),
                               price_basis=body.get("price_basis", "unspecified"))
            definitions = {row["point_id"]: {key: row[key] for key in
                            ("name", "source_formula", "status", "implementation", "raw_inputs", "source_ids", "definition_version", "evidence_status")}
                           for row in support_manifest(registry_path) if row["point_id"] in points}
            report["point_definitions"] = definitions
            tickers = sorted({row["ticker"] for row in calculated})
            ticker = tickers[0] if tickers else None
            series = [{"date": row["date"], "close": row["close"], **{point: row.get(point) for point in points}}
                      for row in calculated if row["ticker"] == ticker]
            if len(series) > 1000:
                stride = max(1, len(series) // 1000)
                series = series[::stride]
            self.server.last_report = report
            self.server.last_data_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()
            self._json(200, {"report": report, "data_sha256": self.server.last_data_hash,
                             "rows": len(rows), "tickers": tickers, "chart_ticker": ticker,
                             "series": series, "learning_enabled": bool(store_path)})

        def _learn(self, body):
            if not store_path:
                raise ValueError("start the workbench with --store PATH to enable local learning records")
            report = body.get("report")
            data_hash = body.get("data_sha256")
            if not isinstance(report, dict) or not isinstance(data_hash, str) or len(data_hash) != 64:
                raise ValueError("run a study first; report or dataset hash is missing")
            record = append_study(store_path, report, data_hash, body.get("supersedes"))
            self._json(201, {"saved": True, "store": str(store_path), **record})

        def log_message(self, fmt, *args):
            # Avoid logging request bodies, file names, or local data.
            return

    return Handler


def serve(host="127.0.0.1", port=8765, store_path=None):
    if host not in ("127.0.0.1", "localhost", "::1"):
        raise ValueError("the V0.2 workbench may bind only to loopback")
    server = ThreadingHTTPServer((host, port), make_handler(store_path))
    server.last_report = None
    server.last_data_hash = None
    print("Market DNA local workbench: http://%s:%d/" % (host, server.server_port))
    print("Input files are processed locally; close this process to stop the workbench.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
