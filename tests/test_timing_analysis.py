from __future__ import annotations

import pytest

from solutions_01_timing import load_timing_module


def test_naive_compare_and_stdlib_compare():
    module = load_timing_module()
    assert module.naive_compare(b"same", b"same")
    assert not module.naive_compare(b"same", b"diff")
    assert module.stdlib_compare(b"same", b"same")
    assert not module.stdlib_compare(b"same", b"diff")


def test_comparators_validate_types():
    module = load_timing_module()
    with pytest.raises(TypeError):
        module.naive_compare("x", b"x")
    with pytest.raises(TypeError):
        module.stdlib_compare(b"x", "x")


def test_measurement_and_statistics():
    module = load_timing_module()
    samples = module.measure(module.stdlib_compare, b"a", b"a", samples=5, repetitions=2)
    assert len(samples) == 5
    assert all(value >= 0 for value in samples)
    assert module.welch_t_statistic([1.0, 2.0, 3.0], [2.0, 3.0, 4.0]) < 0


def test_measurement_rejects_invalid_counts():
    module = load_timing_module()
    with pytest.raises(ValueError):
        module.measure(module.stdlib_compare, b"a", b"a", samples=1)
    with pytest.raises(ValueError):
        module.welch_t_statistic([1.0], [2.0, 3.0])
