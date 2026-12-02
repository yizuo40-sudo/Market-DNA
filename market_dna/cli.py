"""Command line interface for the Market DNA V0.2 local research core."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

from .data import load_ohlcv
from .factors import IMPLEMENTED, PARTIAL, calculate, support_manifest
from .relationships import build_map


def default_registry():
    return Path(__file__).resolve().parent.parent / "knowledge" / "point-registry-248.csv"


def write_rows(rows, path):
    if not rows:
        raise ValueError("no rows to write")
    columns = list(rows[0])
    with open(path, "w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Local-only Market DNA factor research tools")
    sub = parser.add_subparsers(dest="command", required=True)
    catalog = sub.add_parser("catalog", help="write a support status for all 248 registry Points")
    catalog.add_argument("--registry", default=str(default_registry()))
    catalog.add_argument("--output", required=True)
    factor = sub.add_parser("factors", help="calculate conservatively supported factors from OHLCV CSV")
    factor.add_argument("--input", required=True)
    factor.add_argument("--output", required=True)
    relation = sub.add_parser("map", help="compare selected factor events with a time split")
    relation.add_argument("--factors", required=True, help="comma-separated Point IDs in calculated CSV")
    relation.add_argument("--input", required=True)
    relation.add_argument("--split", required=True, help="ISO session date separating train from holdout")
    relation.add_argument("--lags", default="0,1,3", help="input-row offsets within ticker, e.g. 0,1,3; not exchange-calendar sessions")
    relation.add_argument("--chain", action="append", default=[], help="three comma-separated Point IDs; repeatable")
    relation.add_argument("--minimum", type=int, default=30)
    relation.add_argument("--price-basis", choices=("adjusted", "unadjusted", "unspecified"), required=True,
                          help="user-declared input price basis; never treated as independently verified")
    relation.add_argument("--output", required=True)
    ui = sub.add_parser("workbench", help="start the browser UI on loopback only")
    ui.add_argument("--host", default="127.0.0.1")
    ui.add_argument("--port", type=int, default=8765)
    ui.add_argument("--store", help="optional append-only JSONL learning log path")
    args = parser.parse_args(argv)

    if args.command == "catalog":
        manifest = support_manifest(args.registry)
        with open(args.output, "w", encoding="utf-8") as stream:
            json.dump({"schema": "market-dna-factor-support/0.2", "points": manifest}, stream,
                      ensure_ascii=False, indent=2)
            stream.write("\n")
        counts = {}
        for row in manifest:
            counts[row["status"]] = counts.get(row["status"], 0) + 1
        print(json.dumps({"points": len(manifest), "status_counts": counts}, ensure_ascii=False))
    elif args.command == "factors":
        source, _ = load_ohlcv(args.input)
        calculated = calculate(source)
        write_rows(calculated, args.output)
        implemented_count = sum(point in calculated[0] for point in set(IMPLEMENTED) | set(PARTIAL))
        print(json.dumps({"input_rows": len(source), "output_rows": len(calculated),
                          "calculated_points": implemented_count, "output": str(args.output)}, ensure_ascii=False))
    elif args.command == "map":
        source, _ = load_ohlcv(args.input)
        calculated = calculate(source)
        points = [value.strip() for value in args.factors.split(",") if value.strip()]
        lags = [int(value.strip()) for value in args.lags.split(",") if value.strip()]
        chains = [[value.strip() for value in chain.split(",")] for chain in args.chain]
        report = build_map(calculated, points, args.split, lags, chains, args.minimum,
                           price_basis=args.price_basis)
        definitions = {row["point_id"]: {key: row[key] for key in
                        ("name", "source_formula", "status", "implementation", "raw_inputs", "source_ids", "definition_version", "evidence_status")}
                       for row in support_manifest(default_registry()) if row["point_id"] in points}
        report["point_definitions"] = definitions
        digest = hashlib.sha256()
        with open(args.input, "rb") as source_file:
            for chunk in iter(lambda: source_file.read(1024 * 1024), b""):
                digest.update(chunk)
        report["input_sha256"] = digest.hexdigest()
        with open(args.output, "w", encoding="utf-8") as stream:
            json.dump(report, stream, ensure_ascii=False, indent=2)
            stream.write("\n")
        print(json.dumps({"points": len(points), "edges": len(report["edges"]),
                          "chains": len(report["chains"]), "output": str(args.output)}, ensure_ascii=False))
    elif args.command == "workbench":
        from .server import serve
        serve(args.host, args.port, args.store)


if __name__ == "__main__":
    main()
