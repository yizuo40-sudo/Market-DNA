"""Generate the deterministic, artificial OHLCV fixture used by the quickstart."""
import argparse
import csv
import math
from datetime import date, timedelta


def sessions(start, count):
    current, generated = start, 0
    while generated < count:
        if current.weekday() < 5:  # synthetic weekday calendar; no exchange holidays
            yield current
            generated += 1
        current += timedelta(days=1)


def generate(path, count=270):
    with open(path, "w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["ticker", "date", "open", "high", "low", "close", "volume"])
        for symbol_no, symbol in enumerate(("SYN-A", "SYN-B", "SYN-C")):
            close = 100.0 + symbol_no * 15
            for i, day in enumerate(sessions(date(2020, 1, 1), count)):
                previous = close
                change = 0.004 * math.sin((i + symbol_no * 3) / 8.0) + 0.002 * math.cos(i / 17.0)
                close = previous * (1.0 + change)
                gap = 0.012 if i % 29 == 0 else (-0.009 if i % 37 == 0 else 0.001 * math.sin(i / 5.0))
                open_ = previous * (1.0 + gap)
                high = max(open_, close) * (1.002 + (i % 4) * 0.001)
                low = min(open_, close) * (0.998 - (i % 3) * 0.0005)
                volume = 100000.0 * (1.0 + (i % 13) / 20.0) * (2.0 if i % 31 == 0 else 1.0)
                writer.writerow([symbol, day.isoformat(), "%.6f" % open_, "%.6f" % high,
                                 "%.6f" % low, "%.6f" % close, "%.0f" % volume])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="examples/synthetic_ohlcv.csv")
    parser.add_argument("--sessions", type=int, default=270)
    args = parser.parse_args()
    if args.sessions < 252:
        parser.error("at least 252 sessions are needed to demonstrate the longest supported Point")
    generate(args.output, args.sessions)
    print("Wrote artificial synthetic OHLCV; it is not real market data: %s" % args.output)


if __name__ == "__main__":
    main()
