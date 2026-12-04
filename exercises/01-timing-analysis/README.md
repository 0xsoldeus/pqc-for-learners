# Challenge 01 — Timing-Analysis Harness

**Difficulty:** Intermediate  
**Topics:** Python timing, comparison behavior, statistical noise, constant-time caveats.

## Goal

Build a local experiment that compares a deliberately early-exit byte-string comparison with Python's `hmac.compare_digest`. Measure comparisons where the first differing byte appears at different positions.

## Requirements

1. Implement a byte-string comparison function that exits on the first mismatch.
2. Implement a wrapper around `hmac.compare_digest`.
3. Generate equal-length test inputs with mismatch positions at the beginning, middle and end.
4. Collect repeated measurements using `time.perf_counter_ns()`.
5. Report sample count, median, mean and a Welch-style two-sample t statistic for two timing groups.
6. Randomize the order of test cases to reduce obvious ordering bias.
7. Explain why interpreter overhead, CPU scheduling, frequency scaling, cache state and timer resolution make timing measurements noisy.

## Acceptance criteria

- Reject non-byte inputs and invalid sample counts.
- Include tests for equality, inequality and length mismatch.
- Do not print secret data.
- Do not claim that a small or statistically insignificant difference proves constant-time behavior.
- Do not benchmark ML-KEM internals and infer side-channel resistance from Python-level timings.

## Deliverables

- A runnable timing harness.
- Unit tests.
- A short report containing the environment, number of samples, summary statistics and limitations.

## Run

```bash
python solutions/01-timing-analysis/timing_analysis.py --samples 5000
pytest -q tests/test_timing_analysis.py
```

The reference solution is [here](../../solutions/01-timing-analysis/timing_analysis.py).
