"""Batch factor-event relationships with temporal train/holdout separation."""
from collections import defaultdict
from datetime import date
from itertools import combinations
import math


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


def _clustered_stats(cells, block_size, minimum, minimum_blocks):
    """Date-block cluster-robust approximation; not a causal or trading test."""
    dates = sorted({cell[0] for cell in cells})
    block_ids = {day: i // block_size for i, day in enumerate(dates)}
    blocks = defaultdict(lambda: [0, 0, 0, 0])  # n1, s1, n0, s0
    for day, exposed, outcome in cells:
        group = blocks[block_ids[day]]
        if exposed:
            group[0] += 1
            group[1] += int(bool(outcome))
        else:
            group[2] += 1
            group[3] += int(bool(outcome))
    g = len(blocks)
    n1 = sum(v[0] for v in blocks.values())
    n0 = sum(v[2] for v in blocks.values())
    if n1 < minimum or n0 < minimum:
        return {"block_count": g, "block_size_observed_dates": block_size,
                "inference_status": "INSUFFICIENT_SAMPLE"}
    if g < minimum_blocks:
        return {"block_count": g, "block_size_observed_dates": block_size,
                "inference_status": "NOT_ENOUGH_DATE_BLOCKS"}
    p1 = sum(v[1] for v in blocks.values()) / n1
    p0 = sum(v[3] for v in blocks.values()) / n0
    diff = p1 - p0
    contributions = [((v[1] - p1 * v[0]) / n1) - ((v[3] - p0 * v[2]) / n0)
                     for v in blocks.values()]
    variance = (g / (g - 1)) * sum(value * value for value in contributions)
    se = math.sqrt(max(0.0, variance))
    if se == 0:
        p_value = 1.0 if diff == 0 else 0.0
    else:
        p_value = math.erfc(abs(diff / se) / math.sqrt(2.0))
    return {"block_count": g, "block_size_observed_dates": block_size,
            "standard_error": se, "confidence_interval_95": [diff - 1.96 * se, diff + 1.96 * se],
            "p_value": p_value, "q_value_bh": None,
            "inference_status": "EXPLORATORY_DATE_BLOCK_CLUSTER_NORMAL_APPROXIMATION"}


def _apply_bh(tests):
    valid = sorted((item for item in tests if item.get("p_value") is not None),
                   key=lambda item: item["p_value"])
    m, next_q = len(valid), 1.0
    for reverse_rank, item in enumerate(reversed(valid), 1):
        rank = m - reverse_rank + 1
        next_q = min(next_q, item["p_value"] * m / rank)
        item["q_value_bh"] = min(1.0, next_q)
    return m


def _partition_metrics(cells, minimum, split, block_size, minimum_blocks):
    train, holdout, rejected_cross_split = [], [], 0
    for anchor_date, outcome_date, exposed, outcome in cells:
        if anchor_date < split:
            if outcome_date >= split:
                rejected_cross_split += 1
            else:
                train.append((anchor_date, exposed, outcome))
        else:
            holdout.append((anchor_date, exposed, outcome))
    holdout_metrics = _metrics(holdout, minimum)
    holdout_metrics.update(_clustered_stats(holdout, block_size, minimum, minimum_blocks))
    return {"train": _metrics(train, minimum), "holdout": holdout_metrics,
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
            anchor_available = row.get("available_at", row["date"])
            outcome_available = rows[j].get("available_at", rows[j]["date"])
            if lag > 0 and outcome_available <= anchor_available:
                continue
            cells.append((anchor_available, outcome_available, bool(left_value), bool(right_value)))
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
            available = [rows[index].get("available_at", rows[index]["date"]) for index in (i, j, k)]
            if not available[0] < available[1] < available[2]:
                continue
            cells.append((available[0], available[2], bool(a and b), bool(c)))
    return cells


def build_map(rows, points, split, lags=(0, 1, 3), chains=(), minimum=30,
              block_size=5, minimum_blocks=10, price_basis="unspecified"):
    """Create simultaneous, lead/lag and explicit three-event chain comparisons.

    No causal interpretation or inferential significance is assigned. Training
    anchors whose target event crosses the split are excluded.
    """
    points = list(dict.fromkeys(points))
    if len(points) < 2 or len(points) > 30:
        raise ValueError("select between 2 and 30 distinct Points to limit pair growth")
    try:
        split = date.fromisoformat(split).isoformat()
    except (ValueError, TypeError) as exc:
        raise ValueError("split must be an ISO date YYYY-MM-DD") from exc
    integer_values = (minimum, block_size, minimum_blocks, *lags)
    if (any(not isinstance(value, int) or isinstance(value, bool) for value in integer_values)
            or minimum < 1 or block_size < 1 or minimum_blocks < 2 or not lags
            or any(lag < 0 for lag in lags)):
        raise ValueError("minimum must be positive and lags must be nonnegative")
    if price_basis not in ("adjusted", "unadjusted", "unspecified"):
        raise ValueError("price_basis must be adjusted, unadjusted, or unspecified")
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
                          "lag_rows": lag, "split": _partition_metrics(cells, minimum, split, block_size, minimum_blocks),
                          "holdout_stability_by_year": _stability(cells, split, minimum)})
            if lag > 0:
                reverse_cells = _pair_cells(by_ticker, right, left, lag)
                edges.append({"id": "%s:B_LEADS_A:%s:%d" % (right, left, lag),
                              "relation": "B_LEADS_A", "source": right, "target": left,
                              "lag_rows": lag, "split": _partition_metrics(reverse_cells, minimum, split, block_size, minimum_blocks),
                              "holdout_stability_by_year": _stability(reverse_cells, split, minimum)})
    chain_results = []
    for chain in chains:
        if len(chain) != 3 or len(set(chain)) != 3 or set(chain) - set(points):
            raise ValueError("each chain must contain three distinct selected Point IDs")
        for step in [lag for lag in lag_values if lag > 0]:
            cells = _chain_cells(by_ticker, chain, step)
            chain_results.append({"id": "%s->%s->%s:%d" % (chain[0], chain[1], chain[2], step),
                                  "relation": "A_THEN_B_THEN_C", "points": chain,
                                  "step_lag_rows": step,
                                  "split": _partition_metrics(cells, minimum, split, block_size, minimum_blocks),
                                  "holdout_stability_by_year": _stability(cells, split, minimum)})
    all_tests = [entry["split"]["holdout"] for entry in edges + chain_results]
    test_count = _apply_bh(all_tests)
    dates = [row["date"] for row in rows]
    return {"schema": "market-dna-relationship-map/0.2", "engine_version": "0.2.0-dev",
            "split_date": split, "data_date_start": min(dates) if dates else None,
            "data_date_end": max(dates) if dates else None,
            "ticker_count": len(by_ticker), "input_row_count": len(rows),
            "points": points, "minimum_group_rows": minimum, "edges": edges,
            "multiple_testing": {"method": "Benjamini-Hochberg", "family_tests_with_estimate": test_count},
            "dependence_adjustment": {"method": "calendar-date block-clustered normal approximation",
                                      "block_size_observed_dates": block_size, "minimum_blocks": minimum_blocks,
                                      "interpretation": "exploratory only; residual dependence across blocks and regime shifts remain possible"},
            "time_assumptions": {"event_time": "available_at date when supplied; otherwise session date",
                                 "lag_basis": "row offsets within ticker; not an exchange-calendar session count",
                                 "missing_sessions": "not inferred; rows with nonchronological availability are excluded from lead/chain comparisons",
                                 "price_adjustment": price_basis,
                                 "price_adjustment_verification": "user-declared only; provider policy and corporate actions are not independently verified"},
            "chains": chain_results,
            "evidence_status": "EXPLORATORY",
            "limits": ["Association is not causation.",
                       "Date-block cluster standard errors and BH q-values are exploratory approximations, not proof.",
                       "Yearly stability is descriptive and does not replace independent replication.",
                       "Rows may be serially or cross-sectionally dependent.",
                       "Corporate-action adjustment and point-in-time availability metadata are supplied by the user and are not independently verified.",
                       "The supplied universe, calendar, corporate actions and data rights are not independently verified."]}
