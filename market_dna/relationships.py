"""Batch factor-event relationships with temporal train/holdout separation."""
from collections import defaultdict
from itertools import combinations


def _rate(successes, n):
    return None if n == 0 else successes / n


def _metrics(cells, minimum):
    # cells hold (anchor_date, exposed_A, future_B) for one symbol/date.
    exposed = [cell for cell in cells if cell[1]]
    controls = [cell for cell in cells if not cell[1]]
    successes = sum(bool(cell[2]) for cell in exposed)
    control_successes = sum(bool(cell[2]) for cell in controls)
    base_successes = successes + control_successes
    n_a, n_control = len(exposed), len(controls)
    rate_a, rate_control = _rate(successes, n_a), _rate(control_successes, n_control)
    baseline = _rate(base_successes, len(cells))
    difference = None if rate_a is None or rate_control is None else rate_a - rate_control
    lift = None if rate_a is None or baseline in (None, 0) else rate_a / baseline
    if n_a < minimum or n_control < minimum:
        status = "INSUFFICIENT_SAMPLE"
    elif difference is None or difference == 0:
        status = "NO_DESCRIPTIVE_DIFFERENCE"
    elif difference > 0:
        status = "EXPLORATORY_POSITIVE_DIFFERENCE"
    else:
        status = "EXPLORATORY_NEGATIVE_DIFFERENCE"
    return {"rows": len(cells), "exposed_rows": n_a, "control_rows": n_control,
            "exposed_events": successes, "control_events": control_successes,
            "baseline_rate": baseline, "conditional_rate": rate_a,
            "control_rate": rate_control, "rate_difference": difference,
            "lift_vs_baseline": lift, "status": status,
            "inference_status": "NOT_ESTIMATED"}


def _partition_metrics(cells, minimum, split):
    train, holdout, rejected_cross_split = [], [], 0
    for anchor_date, outcome_date, exposed, outcome in cells:
        if anchor_date < split:
            if outcome_date >= split:
                rejected_cross_split += 1
            else:
                train.append((anchor_date, exposed, outcome))
        else:
            holdout.append((anchor_date, exposed, outcome))
    return {"train": _metrics(train, minimum), "holdout": _metrics(holdout, minimum),
            "train_cross_split_outcomes_excluded": rejected_cross_split}


def _stability(cells, split, minimum):
    by_year = defaultdict(list)
    for anchor_date, outcome_date, exposed, outcome in cells:
        if anchor_date >= split:
            by_year[anchor_date[:4]].append((anchor_date, exposed, outcome))
    return {year: _metrics(by_year[year], minimum) for year in sorted(by_year)}


def _pair_cells(by_ticker, left, right, lag):
    cells = []
    for rows in by_ticker.values():
        for i, row in enumerate(rows):
            j = i + lag
            if j >= len(rows):
                break
            left_value, right_value = row.get(left), rows[j].get(right)
            if left_value is None or right_value is None:
                continue
            cells.append((row["date"], rows[j]["date"], bool(left_value), bool(right_value)))
    return cells


def _chain_cells(by_ticker, points, step):
    cells = []
    first, second, third = points
    for rows in by_ticker.values():
        for i, row in enumerate(rows):
            j, k = i + step, i + 2 * step
            if k >= len(rows):
                break
            a, b, c = row.get(first), rows[j].get(second), rows[k].get(third)
            if a is None or b is None or c is None:
                continue
            cells.append((row["date"], rows[k]["date"], bool(a and b), bool(c)))
    return cells


def build_map(rows, points, split, lags=(0, 1, 3), chains=(), minimum=30):
    """Create simultaneous, lead/lag and explicit three-event chain comparisons.

    No causal interpretation or inferential significance is assigned. Training
    anchors whose target event crosses the split are excluded.
    """
    points = list(dict.fromkeys(points))
    if len(points) < 2 or len(points) > 30:
        raise ValueError("select between 2 and 30 distinct Points to limit pair growth")
    if minimum < 1 or not lags or any(lag < 0 for lag in lags):
        raise ValueError("minimum must be positive and lags must be nonnegative")
    rows = sorted(rows, key=lambda row: (row["ticker"], row["date"]))
    known = set().union(*(row.keys() for row in rows)) if rows else set()
    unknown = set(points) - known
    if unknown:
        raise ValueError("factor columns missing: " + ",".join(sorted(unknown)))
    by_ticker = defaultdict(list)
    for row in rows:
        by_ticker[row["ticker"]].append(row)
    edges = []
    lag_values = sorted(set(lags))
    for left, right in combinations(points, 2):
        for lag in lag_values:
            cells = _pair_cells(by_ticker, left, right, lag)
            relation = "SIMULTANEOUS" if lag == 0 else "A_LEADS_B"
            edges.append({"id": "%s:%s:%s:%d" % (left, relation, right, lag),
                          "relation": relation, "source": left, "target": right,
                          "lag_sessions": lag, "split": _partition_metrics(cells, minimum, split),
                          "holdout_stability_by_year": _stability(cells, split, minimum)})
            if lag > 0:
                reverse_cells = _pair_cells(by_ticker, right, left, lag)
                edges.append({"id": "%s:B_LEADS_A:%s:%d" % (right, left, lag),
                              "relation": "B_LEADS_A", "source": right, "target": left,
                              "lag_sessions": lag, "split": _partition_metrics(reverse_cells, minimum, split),
                              "holdout_stability_by_year": _stability(reverse_cells, split, minimum)})
    chain_results = []
    for chain in chains:
        if len(chain) != 3 or len(set(chain)) != 3 or set(chain) - set(points):
            raise ValueError("each chain must contain three distinct selected Point IDs")
        for step in [lag for lag in lag_values if lag > 0]:
            cells = _chain_cells(by_ticker, chain, step)
            chain_results.append({"id": "%s->%s->%s:%d" % (chain[0], chain[1], chain[2], step),
                                  "relation": "A_THEN_B_THEN_C", "points": chain,
                                  "step_lag_sessions": step,
                                  "split": _partition_metrics(cells, minimum, split),
                                  "holdout_stability_by_year": _stability(cells, split, minimum)})
    return {"schema": "market-dna-relationship-map/0.2", "split_date": split,
            "points": points, "minimum_group_rows": minimum, "edges": edges,
            "chains": chain_results,
            "evidence_status": "EXPLORATORY",
            "limits": ["Association is not causation.",
                       "No multiple-testing-adjusted inference is estimated in this dev build.",
                       "Yearly stability is descriptive and does not replace independent replication.",
                       "Rows may be serially or cross-sectionally dependent.",
                       "The supplied universe, calendar, corporate actions and data rights are not independently verified."]}
