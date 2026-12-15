"""DS101: fixed synthetic service traces. None denotes a timed-out attempt."""

from math import ceil
from statistics import median

TRACES = {
    "A": [50, 60, 65, 70, 75, 80, 85, 90, 100, 130],
    "B": [30, None, 40, 45, None, 55, 60, 65, None, 70],
}


def summarize(attempts: list[int | None], deadline_ms: int) -> dict:
    """Latency conditions on completion. Deadline success counts all attempts."""
    if not attempts or type(deadline_ms) is not int or deadline_ms < 0:
        raise ValueError("provide attempts and a nonnegative integer deadline")
    values = [value for value in attempts if value is not None]
    if any(type(value) is not int or value < 0 for value in values):
        raise ValueError("latency must be a nonnegative integer in ms or None")
    values.sort()
    met = sum(value <= deadline_ms for value in values)
    return {
        "attempts": len(attempts),
        "timeouts": len(attempts) - len(values),
        "median_ms": median(values) if values else None,
        "p95_ms": values[ceil(0.95 * len(values)) - 1] if values else None,
        "met": met,
        "deadline_rate": met / len(attempts),
    }


if __name__ == "__main__":
    print("Synthetic traces · deadline 100 ms")
    for name, trace in TRACES.items():
        print(name, summarize(trace, 100))
