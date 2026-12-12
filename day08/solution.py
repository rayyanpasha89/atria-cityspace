BATCH = [
    {"id": 1, "category": "billing",  "order_id": "A1", "ts": 1000},
    {"id": 2, "category": "shipping", "order_id": None, "ts": 1100},
    {"id": 3, "category": None,       "order_id": "A3", "ts": 1200},
    {"id": 4, "category": "billing",  "order_id": "",   "ts": 1250},
]

OLD_ROWS = [
    {"id": 1, "category": "billing", "order_id": "A1", "priority": 3},
    {"id": 2, "category": "billing", "order_id": "A2", "priority": 4},
]
NEW_ROWS = [
    {"id": 3, "category": "billing", "priority": 3, "sentiment": "neg"},
    {"id": 4, "category": "billing", "priority": 5, "sentiment": "pos"},
]


def null_rate(rows, field):
    """Return the fraction of rows with a missing, None, or empty field."""
    if not rows:
        return 0.0

    null_count = sum(row.get(field) in (None, "") for row in rows)
    return round(null_count / len(rows), 2)


def is_fresh(rows, now_ts, max_age_sec):
    """True if (now_ts - latest row ts) <= max_age_sec; False on empty input."""
    if not rows:
        return False

    latest_ts = max(row["ts"] for row in rows)
    return now_ts - latest_ts <= max_age_sec


def schema_drift(old_rows, new_rows):
    """Return (sorted added keys, sorted removed keys) between two row-sets."""
    old_keys = {key for row in old_rows for key in row}
    new_keys = {key for row in new_rows for key in row}
    return sorted(new_keys - old_keys), sorted(old_keys - new_keys)
