"""Toy LWE sample-generation helpers for the foundations notebook.

The notebook uses q=97, n=2, m=24, secret coordinates in [-3, 3],
and independent integer errors uniformly drawn from [-1, 1].
These are classroom parameters, not a cryptographic parameter set.
"""
from __future__ import annotations

import numpy as np
from numpy.typing import NDArray


def centered_mod(
    values: NDArray[np.integer] | list[int], modulus: int
) -> NDArray[np.int64]:
    """Map residues to the centered interval for an odd modulus."""
    if not isinstance(modulus, int) or modulus <= 2 or modulus % 2 == 0:
        raise ValueError("modulus must be an odd integer greater than 2")
    residues = np.asarray(values, dtype=np.int64) % modulus
    return np.where(residues > modulus // 2, residues - modulus, residues)


def generate_lwe_samples(
    modulus: int,
    dimension: int,
    sample_count: int,
    secret: NDArray[np.integer] | list[int],
    error_bound: int,
    rng: np.random.Generator,
) -> tuple[NDArray[np.int64], NDArray[np.int64], NDArray[np.int64]]:
    """Generate A, b=A@s+e (mod q), and e using the supplied RNG.

    A is uniform over Z_q^(m x n); each error coordinate is uniform over
    the inclusive integer interval [-error_bound, error_bound].
    """
    secret_array = np.asarray(secret, dtype=np.int64)
    if modulus <= 2 or dimension < 1 or sample_count < 1 or error_bound < 0:
        raise ValueError("invalid LWE dimensions, modulus, or error bound")
    if secret_array.shape != (dimension,):
        raise ValueError("secret must have shape (dimension,)")
    if not isinstance(rng, np.random.Generator):
        raise TypeError("rng must be a numpy.random.Generator")

    matrix = rng.integers(0, modulus, size=(sample_count, dimension), dtype=np.int64)
    errors = rng.integers(
        -error_bound, error_bound + 1, size=sample_count, dtype=np.int64
    )
    samples = (matrix @ secret_array + errors) % modulus
    return matrix, samples, errors
