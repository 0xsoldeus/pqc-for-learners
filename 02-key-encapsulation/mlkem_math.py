"""
Pedagogical ML-KEM building blocks.

This file is NOT an ML-KEM implementation and MUST NOT be used for security.
It demonstrates selected arithmetic ideas used in lattice-based cryptography:
polynomial arithmetic in Z_q[x]/(x^n + 1), a centered-binomial sampler,
coefficient compression/decompression, and a tiny module-LWE-shaped relation.

The routines prioritize clarity. In particular, polynomial multiplication is
the straightforward O(n^2) schoolbook algorithm, not the NTT-based method used
by standardized ML-KEM.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import TypeAlias

Polynomial: TypeAlias = list[int]
PolynomialVector: TypeAlias = list[Polynomial]
PolynomialMatrix: TypeAlias = list[PolynomialVector]

MLKEM_Q = 3329
MLKEM_N = 256


def _validate_polynomial(poly: Sequence[int], n: int, q: int) -> None:
    """Validate a polynomial represented by exactly n integer coefficients."""
    if n <= 0:
        raise ValueError("n must be positive")
    if q <= 2:
        raise ValueError("q must be greater than 2")
    if len(poly) != n:
        raise ValueError(f"polynomial must contain exactly {n} coefficients")
    if any(not isinstance(value, int) for value in poly):
        raise TypeError("polynomial coefficients must be integers")


def polynomial_add(
    left: Sequence[int], right: Sequence[int], q: int = MLKEM_Q
) -> Polynomial:
    """Add equal-length polynomials coefficient-wise modulo q."""
    if len(left) != len(right):
        raise ValueError("polynomials must have equal lengths")
    if q <= 2:
        raise ValueError("q must be greater than 2")
    if any(not isinstance(x, int) for x in (*left, *right)):
        raise TypeError("polynomial coefficients must be integers")
    return [(a + b) % q for a, b in zip(left, right)]


def polynomial_subtract(
    left: Sequence[int], right: Sequence[int], q: int = MLKEM_Q
) -> Polynomial:
    """Subtract equal-length polynomials coefficient-wise modulo q."""
    if len(left) != len(right):
        raise ValueError("polynomials must have equal lengths")
    if q <= 2:
        raise ValueError("q must be greater than 2")
    if any(not isinstance(x, int) for x in (*left, *right)):
        raise TypeError("polynomial coefficients must be integers")
    return [(a - b) % q for a, b in zip(left, right)]


def negacyclic_multiply(
    left: Sequence[int],
    right: Sequence[int],
    q: int = MLKEM_Q,
) -> Polynomial:
    r"""Multiply in Z_q[x]/(x^n + 1), using readable schoolbook arithmetic.

    In this quotient ring, x^n = -1. Therefore, a product term whose degree
    is at least n wraps around and changes sign.

    This is intentionally slow and is meant for small demonstrations.
    """
    if len(left) != len(right):
        raise ValueError("polynomials must have equal lengths")
    n = len(left)
    _validate_polynomial(left, n, q)
    _validate_polynomial(right, n, q)

    result = [0] * n
    for i, a_i in enumerate(left):
        for j, b_j in enumerate(right):
            degree = i + j
            product = a_i * b_j

            if degree < n:
                result[degree] += product
            else:
                # x^(n+r) = -x^r because x^n = -1.
                result[degree - n] -= product

    return [coefficient % q for coefficient in result]


def centered_binomial_sample(
    packed_bits: bytes,
    count: int,
    eta: int,
) -> list[int]:
    """Decode count centered-binomial samples from a little-endian bitstream.

    For each output coefficient, consume 2*eta bits:
        value = number_of_ones(first eta bits)
              - number_of_ones(next eta bits)

    This illustrates the CBD distribution used in ML-KEM. It does not
    implement the complete SHAKE-based pseudorandom sampling procedure.
    """
    if count < 0:
        raise ValueError("count cannot be negative")
    if eta <= 0:
        raise ValueError("eta must be positive")

    bits_needed = count * 2 * eta
    if len(packed_bits) * 8 < bits_needed:
        raise ValueError(
            f"not enough input bits: need {bits_needed}, "
            f"received {len(packed_bits) * 8}"
        )

    bit_string = int.from_bytes(packed_bits, byteorder="little")
    output: list[int] = []

    for coefficient_index in range(count):
        offset = coefficient_index * 2 * eta
        first_weight = 0
        second_weight = 0

        for bit_index in range(eta):
            first_weight += (bit_string >> (offset + bit_index)) & 1
            second_weight += (
                bit_string >> (offset + eta + bit_index)
            ) & 1

        output.append(first_weight - second_weight)

    return output


def compress_coefficient(value: int, bits: int, q: int = MLKEM_Q) -> int:
    """Pedagogically encode one residue into 'bits' bits.

    Uses nearest-integer rounding of (2^bits * value) / q, modulo 2^bits.
    """
    if q <= 2:
        raise ValueError("q must be greater than 2")
    if not 1 <= bits <= 16:
        raise ValueError("bits must be between 1 and 16")
    value %= q
    levels = 1 << bits
    return ((levels * value + q // 2) // q) % levels


def decompress_coefficient(value: int, bits: int, q: int = MLKEM_Q) -> int:
    """Map a compressed coefficient back to a representative modulo q."""
    if q <= 2:
        raise ValueError("q must be greater than 2")
    if not 1 <= bits <= 16:
        raise ValueError("bits must be between 1 and 16")
    levels = 1 << bits
    if not 0 <= value < levels:
        raise ValueError(f"value must be in the range 0..{levels - 1}")
    return ((q * value + levels // 2) // levels) % q


def module_lwe_public_vector(
    matrix: Sequence[Sequence[Sequence[int]]],
    secret: Sequence[Sequence[int]],
    error: Sequence[Sequence[int]],
    q: int = MLKEM_Q,
) -> PolynomialVector:
    r"""Compute b = A*s + e in a small polynomial module.

    A is a k-by-k matrix of polynomials, s and e are vectors of k
    polynomials. Every polynomial has the same degree bound n-1 and all
    products occur in Z_q[x]/(x^n + 1).

    This is a small educational module-LWE-shaped relation. It is not the
    full ML-KEM key-generation or encryption algorithm.
    """
    k = len(secret)
    if k == 0:
        raise ValueError("secret vector cannot be empty")
    if len(matrix) != k or len(error) != k:
        raise ValueError("matrix and error dimensions must match secret")
    if any(len(row) != k for row in matrix):
        raise ValueError("matrix must be square with dimension len(secret)")

    n = len(secret[0])
    if n == 0:
        raise ValueError("polynomial degree must be positive")

    for poly in secret:
        _validate_polynomial(poly, n, q)
    for poly in error:
        _validate_polynomial(poly, n, q)
    for row in matrix:
        for poly in row:
            _validate_polynomial(poly, n, q)

    public_vector: PolynomialVector = []
    for row_index in range(k):
        accumulator = [0] * n
        for column_index in range(k):
            product = negacyclic_multiply(
                matrix[row_index][column_index],
                secret[column_index],
                q,
            )
            accumulator = polynomial_add(accumulator, product, q)

        public_vector.append(
            polynomial_add(accumulator, error[row_index], q)
        )

    return public_vector


def run_self_tests() -> None:
    """Run small correctness checks; raise AssertionError on failure."""
    # x^2 * x^2 = x^4 = -1 in Z_17[x]/(x^4 + 1).
    product = negacyclic_multiply(
        [0, 0, 1, 0],
        [0, 0, 1, 0],
        q=17,
    )
    assert product == [16, 0, 0, 0]

    assert polynomial_add([1, 16], [2, 2], q=17) == [3, 1]
    assert polynomial_subtract([1, 1], [2, 3], q=17) == [16, 15]

    # Four low-order bits 1,0,1,1 with eta=2:
    # (1+0) - (1+1) = -1.
    assert centered_binomial_sample(bytes([0b1101]), count=1, eta=2) == [-1]

    for value in range(MLKEM_Q):
        encoded = compress_coefficient(value, bits=10)
        decoded = decompress_coefficient(encoded, bits=10)
        assert 0 <= decoded < MLKEM_Q

    matrix = [
        [[1, 0], [0, 1]],
        [[0, 1], [1, 0]],
    ]
    secret = [[1, 2], [3, 4]]
    error = [[0, 0], [1, 0]]
    public = module_lwe_public_vector(matrix, secret, error, q=17)
    assert public == [[14, 5], [2, 5]]


if __name__ == "__main__":
    run_self_tests()
    print("All pedagogical building-block self-tests passed.")
    print("Reminder: this file is not an ML-KEM implementation.")
