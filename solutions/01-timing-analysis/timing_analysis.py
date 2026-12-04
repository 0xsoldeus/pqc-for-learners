"""Timing comparison experiment. This is not a constant-time security test."""

from __future__ import annotations

import argparse
import hmac
import random
import statistics
import time
from collections.abc import Callable

Comparator = Callable[[bytes, bytes], bool]


def naive_compare(left: bytes, right: bytes) -> bool:
    """Deliberately early-exit comparison for educational contrast only."""
    if not isinstance(left, bytes) or not isinstance(right, bytes):
        raise TypeError("inputs must be bytes")
    if len(left) != len(right):
        return False
    for a, b in zip(left, right):
        if a != b:
            return False
    return True


def stdlib_compare(left: bytes, right: bytes) -> bool:
    """Use the standard-library constant-time comparison primitive."""
    if not isinstance(left, bytes) or not isinstance(right, bytes):
        raise TypeError("inputs must be bytes")
    return hmac.compare_digest(left, right)


def measure(
    comparator: Comparator,
    left: bytes,
    right: bytes,
    *,
    samples: int = 1000,
    repetitions: int = 1,
    seed: int = 2026,
) -> list[float]:
    """Return nanoseconds per comparison for each sample."""
    if not callable(comparator):
        raise TypeError("comparator must be callable")
    if not isinstance(left, bytes) or not isinstance(right, bytes):
        raise TypeError("inputs must be bytes")
    if samples < 2 or repetitions < 1:
        raise ValueError("samples must be >= 2 and repetitions must be >= 1")

    rng = random.Random(seed)
    timings: list[float] = []
    for _ in range(samples):
        start = time.perf_counter_ns()
        for _ in range(repetitions):
            comparator(left, right)
        elapsed = time.perf_counter_ns() - start
        timings.append(elapsed / repetitions)
        # Shuffle is not needed for one group; callers can randomize group order.
        rng.random()
    return timings


def welch_t_statistic(first: list[float], second: list[float]) -> float:
    """Compute Welch's t statistic; return 0 when both groups have zero variance."""
    if len(first) < 2 or len(second) < 2:
        raise ValueError("each group must contain at least two observations")
    mean_a, mean_b = statistics.mean(first), statistics.mean(second)
    var_a, var_b = statistics.variance(first), statistics.variance(second)
    denominator = (var_a / len(first) + var_b / len(second)) ** 0.5
    if denominator == 0:
        return 0.0
    return (mean_a - mean_b) / denominator


def summarize(label: str, values: list[float]) -> None:
    print(
        f"{label:28} n={len(values):5d} "
        f"median={statistics.median(values):10.1f} ns "
        f"mean={statistics.mean(values):10.1f} ns"
    )


def run_experiment(samples: int = 5000, repetitions: int = 20) -> None:
    width = 128
    reference = b"A" * width
    cases = {
        "equal": reference,
        "mismatch at first byte": b"B" + reference[1:],
        "mismatch at middle byte": reference[: width // 2] + b"B" + reference[width // 2 + 1 :],
        "mismatch at last byte": reference[:-1] + b"B",
    }

    rng = random.Random(7)
    order = list(cases.items())
    rng.shuffle(order)

    for label, candidate in order:
        early = measure(naive_compare, reference, candidate, samples=samples, repetitions=repetitions)
        standard = measure(stdlib_compare, reference, candidate, samples=samples, repetitions=repetitions)
        print(f"\n{label}")
        summarize("early-exit Python", early)
        summarize("hmac.compare_digest", standard)
        print("Welch t statistic (early vs stdlib):", f"{welch_t_statistic(early, standard):.3f}")

    print(
        "\nInterpretation: these local timings are noisy and affected by the "
        "interpreter, CPU scheduling, caches and system load. A timing result "
        "cannot prove constant-time behavior or establish the absence of side channels."
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--samples", type=int, default=5000)
    parser.add_argument("--repetitions", type=int, default=20)
    args = parser.parse_args()
    if args.samples < 2 or args.repetitions < 1:
        parser.error("--samples must be >= 2 and --repetitions must be >= 1")
    run_experiment(args.samples, args.repetitions)


if __name__ == "__main__":
    main()
