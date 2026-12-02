"""Conservative point-in-time factor calculations for explicitly defined Points."""
from collections import deque
import csv


IMPLEMENTED = {
    "P001": ("R1 > 0", "close/previous_close - 1 > 0"),
    "P002": ("R1 < 0", "close/previous_close - 1 < 0"),
    "P003": ("R1 >= 0.05", "close/previous_close - 1 >= 0.05"),
    "P004": ("R1 <= -0.05", "close/previous_close - 1 <= -0.05"),
    "P005": ("R3 >= 0.05", "close/close_3_sessions_ago - 1 >= 0.05"),
    "P006": ("R3 <= -0.05", "close/close_3_sessions_ago - 1 <= -0.05"),
    "P007": ("R5 >= 0.05", "close/close_5_sessions_ago - 1 >= 0.05"),
    "P008": ("R5 <= -0.05", "close/close_5_sessions_ago - 1 <= -0.05"),
    "P009": ("R20 >= 0.10", "close/close_20_sessions_ago - 1 >= 0.10"),
    "P010": ("R20 <= -0.10", "close/close_20_sessions_ago - 1 <= -0.10"),
    "P011": ("R60 >= 0.20", "close/close_60_sessions_ago - 1 >= 0.20"),
    "P012": ("R60 <= -0.20", "close/close_60_sessions_ago - 1 <= -0.20"),
    "P013": ("C > HH20P", "close > max(previous 20 session highs)"),
    "P014": ("C < LL20P", "close < min(previous 20 session lows)"),
    "P015": ("C > max(H[t-60:t-1])", "close > max(previous 60 session highs)"),
    "P016": ("C < min(L[t-60:t-1])", "close < min(previous 60 session lows)"),
    "P017": ("C > MA20", "close > trailing 20-session simple average including current"),
    "P018": ("C < MA20", "close < trailing 20-session simple average including current"),
    "P019": ("MA5 > MA20", "5-session SMA > 20-session SMA, both including current"),
    "P020": ("MA5 crosses above MA20", "current MA5 > MA20 and previous MA5 <= MA20"),
    "P021": ("MA5 crosses below MA20", "current MA5 < MA20 and previous MA5 >= MA20"),
    "P022": ("MA20 rising", "current MA20 / MA20 five sessions earlier - 1 > 0"),
    "P023": ("MA20 falling", "current MA20 / MA20 five sessions earlier - 1 < 0"),
    "P045": ("H/L - 1 >= 0.05", "high / low - 1 >= 0.05"),
    "P046": ("H/L - 1 <= 0.01", "high / low - 1 <= 0.01"),
    "P058": ("GAP >= 0.02", "open / previous close - 1 >= 0.02"),
    "P059": ("GAP <= -0.02", "open / previous close - 1 <= -0.02"),
    "P062": ("VR20 >= 1.5", "volume / mean(previous 20 session volumes) >= 1.5"),
    "P063": ("VR20 <= 0.7", "volume / mean(previous 20 session volumes) <= 0.7"),
    "P064": ("VR20 >= 3", "volume / mean(previous 20 session volumes) >= 3"),
    "P069": ("three positive daily returns", "close exceeds each of the previous three session closes"),
    "P070": ("three negative daily returns", "close is below each of the previous three session closes"),
    "Z004": ("within 5% of trailing 252-session high", "close >= 0.95 * max(high over 252 sessions including current)"),
    "Z005": ("close below prior 10-session low", "close < min(low over previous 10 sessions)"),
    "Z006": ("close above prior 55-session high", "close > max(high over previous 55 sessions)"),
}
PARTIAL = {
    "Z016": ("Trend-template price atom only", "price/SMA50/SMA150/SMA200 ordering and SMA200 slope; financial and relative-strength clauses omitted by the source definition"),
}


def _mean(values, window):
    out, total = [], 0.0
    for i, value in enumerate(values):
        total += value
        if i >= window:
            total -= values[i - window]
        out.append(total / window if i >= window - 1 else None)
    return out


def _extreme(values, window, shift=0, maximum=True):
    q, out, end_seen = deque(), [], -1
    for i in range(len(values)):
        end = i - shift
        while end_seen < end:
            end_seen += 1
            if end_seen < 0:
                continue
            while q and ((values[q[-1]] <= values[end_seen]) if maximum else (values[q[-1]] >= values[end_seen])):
                q.pop()
            q.append(end_seen)
        start = end - window + 1
        while q and q[0] < start:
            q.popleft()
        out.append(values[q[0]] if end >= window - 1 and q else None)
    return out


def _compare(values, fn):
    return [None if value is None else bool(fn(value)) for value in values]


def _ratio(values, reference, fn):
    out = []
    for value, base in zip(values, reference):
        out.append(None if base is None or base == 0 else bool(fn(value / base - 1.0)))
    return out


def calculate_group(rows):
    """Add supported Point columns for one already-sorted security time series."""
    if not rows:
        return []
    close = [row["close"] for row in rows]
    high = [row["high"] for row in rows]
    low = [row["low"] for row in rows]
    open_ = [row["open"] for row in rows]
    volume = [row["volume"] for row in rows]
    n = len(rows)

    def ret(period):
        return [None if i < period else close[i] / close[i - period] - 1.0 for i in range(n)]

    sma = {window: _mean(close, window) for window in (5, 20, 50, 150, 200)}
    factors = {}
    for point, period, cmp in (("P001", 1, lambda x: x > 0), ("P002", 1, lambda x: x < 0),
                               ("P003", 1, lambda x: x >= .05), ("P004", 1, lambda x: x <= -.05),
                               ("P005", 3, lambda x: x >= .05), ("P006", 3, lambda x: x <= -.05),
                               ("P007", 5, lambda x: x >= .05), ("P008", 5, lambda x: x <= -.05),
                               ("P009", 20, lambda x: x >= .10), ("P010", 20, lambda x: x <= -.10),
                               ("P011", 60, lambda x: x >= .20), ("P012", 60, lambda x: x <= -.20)):
        factors[point] = _compare(ret(period), cmp)

    for point, source, window, shift, maximum, predicate in (
        ("P013", high, 20, 1, True, lambda c, x: c > x),
        ("P014", low, 20, 1, False, lambda c, x: c < x),
        ("P015", high, 60, 1, True, lambda c, x: c > x),
        ("P016", low, 60, 1, False, lambda c, x: c < x),
        ("Z005", low, 10, 1, False, lambda c, x: c < x),
        ("Z006", high, 55, 1, True, lambda c, x: c > x),
        ("Z004", high, 252, 0, True, lambda c, x: c >= .95 * x),
    ):
        levels = _extreme(source, window, shift, maximum)
        factors[point] = [None if level is None else bool(predicate(close[i], level)) for i, level in enumerate(levels)]

    factors["P017"] = [None if m is None else close[i] > m for i, m in enumerate(sma[20])]
    factors["P018"] = [None if m is None else close[i] < m for i, m in enumerate(sma[20])]
    factors["P019"] = [None if sma[20][i] is None or sma[5][i] is None else sma[5][i] > sma[20][i] for i in range(n)]
    factors["P020"] = [None if i == 0 or sma[20][i] is None or sma[5][i] is None or sma[20][i-1] is None or sma[5][i-1] is None else (sma[5][i] > sma[20][i] and sma[5][i-1] <= sma[20][i-1]) for i in range(n)]
    factors["P021"] = [None if i == 0 or sma[20][i] is None or sma[5][i] is None or sma[20][i-1] is None or sma[5][i-1] is None else (sma[5][i] < sma[20][i] and sma[5][i-1] >= sma[20][i-1]) for i in range(n)]
    factors["P022"] = [None if i < 5 or sma[20][i] is None or sma[20][i-5] is None else sma[20][i] / sma[20][i-5] - 1 > 0 for i in range(n)]
    factors["P023"] = [None if i < 5 or sma[20][i] is None or sma[20][i-5] is None else sma[20][i] / sma[20][i-5] - 1 < 0 for i in range(n)]
    factors["P045"] = [high[i] / low[i] - 1 >= .05 for i in range(n)]
    factors["P046"] = [high[i] / low[i] - 1 <= .01 for i in range(n)]
    daily_gap = [None if i == 0 else open_[i] / close[i-1] - 1 for i in range(n)]
    factors["P058"] = _compare(daily_gap, lambda x: x >= .02)
    factors["P059"] = _compare(daily_gap, lambda x: x <= -.02)
    prior_volume = _mean(volume, 20)
    prior_volume = [None if i < 20 else sum(volume[i-20:i]) / 20 for i in range(n)]
    vr = [None if base is None or base == 0 else volume[i] / base for i, base in enumerate(prior_volume)]
    factors["P062"] = _compare(vr, lambda x: x >= 1.5)
    factors["P063"] = _compare(vr, lambda x: x <= .7)
    factors["P064"] = _compare(vr, lambda x: x >= 3)
    factors["P069"] = [None if i < 3 else close[i] > close[i-1] > close[i-2] > close[i-3] for i in range(n)]
    factors["P070"] = [None if i < 3 else close[i] < close[i-1] < close[i-2] < close[i-3] for i in range(n)]
    m50, m150, m200 = sma[50], sma[150], sma[200]
    factors["Z016"] = [None if i < 20 or m50[i] is None or m150[i] is None or m200[i] is None or m200[i-20] is None else (close[i] > m50[i] > m150[i] > m200[i] and m200[i] > m200[i-20]) for i in range(n)]

    result = []
    for i, row in enumerate(rows):
        item = {k: v for k, v in row.items() if k != "_day"}
        for point, series in factors.items():
            item[point] = series[i]
        result.append(item)
    return result


def calculate(rows):
    grouped = {}
    for row in rows:
        grouped.setdefault(row["ticker"], []).append(row)
    output = []
    for ticker in sorted(grouped):
        group = sorted(grouped[ticker], key=lambda row: row["date"])
        output.extend(calculate_group(group))
    return output


def support_manifest(registry_path):
    """Return a row for every registry Point without promoting unsupported formulas."""
    rows = []
    with open(registry_path, "r", encoding="utf-8-sig", newline="") as stream:
        for source in csv.DictReader(stream):
            point = source["point_id"]
            if point in IMPLEMENTED:
                status = "IMPLEMENTED"
                reason = "Formula implemented as written for daily OHLCV; see formula_version in the engine."
            elif point in PARTIAL:
                status = "PARTIALLY_IMPLEMENTED"
                reason = PARTIAL[point][1]
            else:
                status = "NOT_IMPLEMENTED"
                reason = "Requires an input type, calendar, formula detail, or validation path not implemented by this release."
            rows.append({"point_id": point, "name": source["name"], "source_formula": source["formula"],
                         "status": status, "implementation": IMPLEMENTED.get(point, PARTIAL.get(point, ("", "")))[0],
                         "reason": reason})
    return rows
