from copy import deepcopy


SAMPLE_RUNS = [
    {"run_id": 1, "params": {"C": 0.1}, "metrics": {"f1": 0.71, "loss": 0.44}},
    {"run_id": 2, "params": {"C": 1.0}, "metrics": {"f1": 0.83, "loss": 0.30}},
    {"run_id": 3, "params": {"C": 2.0}, "metrics": {"f1": 0.83, "loss": 0.25}},
    {"run_id": 4, "params": {"C": 5.0}, "metrics": {"loss": 0.22}},
]


def record_run(store, params, metrics) -> int:
    """Append a run and return its new ID."""
    run_id = len(store) + 1
    store.append({
        "run_id": run_id,
        "params": deepcopy(params),
        "metrics": deepcopy(metrics),
    })
    return run_id


def best_run(store, metric, mode="max") -> int:
    """Return the best run ID, using the smallest ID to break ties."""
    if mode not in ("max", "min"):
        raise ValueError("mode must be 'max' or 'min'")

    direction = -1 if mode == "max" else 1
    candidates = (
        (direction * run["metrics"][metric], run["run_id"])
        for run in store
        if metric in run["metrics"]
    )
    return min(candidates, default=(0, -1))[1]


def get_metric(store, run_id, metric) -> float | None:
    """Return a run's metric rounded to two decimals, if available."""
    for run in store:
        if run["run_id"] == run_id:
            value = run["metrics"].get(metric)
            return None if value is None else round(float(value), 2)
    return None
