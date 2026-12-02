"""Local-only OHLCV import and validation."""
import csv
import io
import math
from datetime import date


ALIASES = {
    "ticker": ("ticker", "symbol", "entity", "code"),
    "date": ("date", "session", "asof", "timestamp"),
    "open": ("open", "o"), "high": ("high", "h"),
    "low": ("low", "l"), "close": ("close", "c"),
    "volume": ("volume", "vol", "v"),
}


def load_ohlcv(path):
    """Read a CSV with ticker/date/OHLCV; return validated rows and input header."""
    with open(path, "r", encoding="utf-8-sig", newline="") as stream:
        return parse_ohlcv_stream(stream)


def parse_ohlcv_text(text):
    return parse_ohlcv_stream(io.StringIO(text, newline=""))


def parse_ohlcv_stream(stream):
    output = []
    seen = set()
    reader = csv.DictReader(stream)
    if not reader.fieldnames:
        raise ValueError("CSV has no header")
    names = {name.strip().lower(): name for name in reader.fieldnames}
    columns = {}
    for canonical, options in ALIASES.items():
        match = next((names[x] for x in options if x in names), None)
        if match is None:
            raise ValueError("missing required column: " + canonical)
        columns[canonical] = match
    available_col = names.get("available_at")
    for line_no, source in enumerate(reader, 2):
        ticker = (source.get(columns["ticker"]) or "").strip()
        date_text = (source.get(columns["date"]) or "").strip()
        if not ticker or not date_text:
            raise ValueError("empty ticker/date at row %d" % line_no)
        try:
            day = date.fromisoformat(date_text)
            values = {key: float(source[columns[key]]) for key in ("open", "high", "low", "close", "volume")}
        except (ValueError, TypeError) as exc:
            raise ValueError("invalid date or numeric OHLCV at row %d" % line_no) from exc
        if not all(math.isfinite(value) for value in values.values()):
            raise ValueError("OHLCV values must be finite at row %d" % line_no)
        o, h, low, close, volume = (values[k] for k in ("open", "high", "low", "close", "volume"))
        if min(o, h, low, close) <= 0 or volume < 0:
            raise ValueError("prices must be positive and volume nonnegative at row %d" % line_no)
        if low > min(o, close) or h < max(o, close) or low > h:
            raise ValueError("inconsistent OHLC range at row %d" % line_no)
        key = (ticker, day)
        if key in seen:
            raise ValueError("duplicate ticker/date at row %d" % line_no)
        seen.add(key)
        available = (source.get(available_col) or "").strip() if available_col else ""
        if available:
            try:
                available_day = date.fromisoformat(available)
            except ValueError as exc:
                raise ValueError("daily available_at must be an ISO date without a time at row %d" % line_no) from exc
            if available_day < day:
                raise ValueError("bar availability cannot be earlier than its session at row %d" % line_no)
        output.append({"ticker": ticker, "date": day.isoformat(), "_day": day,
                       "available_at": available or day.isoformat(), **values})
    output.sort(key=lambda row: (row["ticker"], row["_day"]))
    last_available = {}
    for row in output:
        available_day = date.fromisoformat(row["available_at"])
        previous = last_available.get(row["ticker"])
        if previous is not None and available_day < previous:
            raise ValueError("available_at must not move backward within a ticker's session history")
        last_available[row["ticker"]] = available_day
    return output, reader.fieldnames
