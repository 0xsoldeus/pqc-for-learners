# Module 01 — Foundations

[![Open in Colab: Quantum Threat](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/01-foundations/01-the-quantum-threat.ipynb)
[![Open in Colab: LWE Math](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/01-foundations/02-lwe-math.ipynb)

This module establishes the conceptual and mathematical background needed for the practical post-quantum cryptography labs.

## Learning sequence

1. **[01 — The Quantum Threat](01-the-quantum-threat.ipynb):** understand Shor's algorithm, order finding, and the difference between Shor and Grover.
2. **[02 — LWE Mathematics](02-lwe-math.ipynb):** generate modular noisy linear equations, visualize public samples, and explore a bounded exhaustive search using NumPy.

## Suggested prerequisites

- Basic Python functions, loops, and arrays.
- Integer arithmetic, modular reduction, and greatest common divisors.
- Basic vectors and matrices.

## Setup

From the repository root:

```bash
python -m pip install -r requirements.txt
jupyter lab
```

The quantum-threat notebook uses only the Python standard library. The LWE notebook uses NumPy and Matplotlib.

## Important scope and safety notes

- The Shor notebook computes tiny multiplicative orders classically to illustrate the mathematics; it does not simulate Shor's quantum circuit.
- The LWE notebook uses deliberately tiny teaching parameters and a brute-force search over a small secret range.
- Neither notebook implements ML-KEM or provides cryptographic security.
- For standardized algorithms, consult the relevant NIST FIPS publication and use maintained cryptographic libraries.

## Completion checklist

- [ ] Explain the public-key problems threatened by Shor's algorithm.
- [ ] Explain why Grover's impact is different.
- [ ] Compute and verify a small multiplicative order.
- [ ] Explain the LWE sample equation.
- [ ] Run the exhaustive-search demonstration and complete the exercises.

[Back to the course overview](../README.md).
