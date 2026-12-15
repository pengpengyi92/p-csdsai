# DS101 · A faster median, a worse service?

[Course](../courses/DS101-statistics/README.md) · [Notebook](../notebooks/DS101-deadlines.ipynb) · [Assignment](../assignments/README.md)

**Pilot lesson · 15 minutes · Python 3.11+ · offline.** Distinguish the experience of completed requests from the outcome of every attempt. Both traces below are invented for this lesson. They are not hardware or model measurements.

## Before running any code

Each service receives ten attempts. A number is a successful response time in milliseconds. A dash means the request timed out without a known completion time. The deadline applies to successful responses.

| Service | Attempts in original order |
| --- | --- |
| A | 50, 60, 65, 70, 75, 80, 85, 90, 100, 130 |
| B | 30, –, 40, 45, –, 55, 60, 65, –, 70 |

You must choose one service. Would you choose differently if rewarded for a low median instead of the number of requests successfully completed by 100 ms?

## Two denominators

1. Sort the **n completed** responses. Take the central value (mean of the central pair for even n). For nearest-rank p95 use position $\lceil 0.95n \rceil$ counting from one. With zero completions both statistics are undefined.
2. Divide the number of successes at or before the deadline by **all attempts**, including timeouts. This answers a different question. A timeout is neither a response at zero milliseconds nor an observation of its actual latency.

## Check the prediction

From the repository root, run `python labs/deadlines.py`. Read the [implementation](deadlines.py) and reproduce the counts by hand.

| Trace | Completed median | Completed p95 | Timeouts | By 100 ms |
| --- | ---: | ---: | ---: | ---: |
| A | 77.5 ms | 130 ms | 0 | 9/10 |
| B | 55 ms | 70 ms | 3 | 7/10 |

The smaller median belongs to B, yet A delivers two more responses by the deadline. B's median describes only seven successes. At this sample size nearest-rank p95 is simply the maximum completed latency. Neither trace establishes population tail behavior or why any request timed out.

## Change one assumption

In the notebook, set the deadline to 60 ms. Without Jupyter, run this from the repository root:

```sh
python -c "from labs.deadlines import TRACES, summarize; print({k: summarize(v, 60) for k,v in TRACES.items()})"
```

Check that the medians stay put. Explain the new ordering in the [assignment](../assignments/README.md).
