# Phase 5 — Exercises and Reference Solutions

[![CI](https://github.com/0xsoldeus/pqc-for-learners/actions/workflows/ci.yml/badge.svg)](https://github.com/0xsoldeus/pqc-for-learners/actions/workflows/ci.yml)

This module turns the course concepts into small, reviewable engineering tasks. Try each challenge before reading its reference solution.

## Challenges

| Challenge | Main skills | Difficulty |
|---|---|---|
| [01 — Timing-analysis harness](01-timing-analysis/README.md) | Python benchmarking, measurement noise, statistical interpretation | Intermediate |
| [02 — Hybrid key-exchange mini-project](02-hybrid-key-exchange/README.md) | X25519, ML-KEM, HKDF, transcript encoding, API design, tests | Advanced |
| [03 — PQC signature envelope verifier](03-signature-verifier/README.md) | ML-DSA, SLH-DSA, serialization, integrity verification | Intermediate–Advanced |

## Suggested workflow

1. Read the problem statement and acceptance criteria.
2. Implement the TODOs in a separate working copy.
3. Run the tests and record your environment and library versions.
4. Explain the security boundary in your own words.
5. Compare your implementation with the reference solution.

## Reference solutions

- [Challenge 01 solution](../solutions/01-timing-analysis/)
- [Challenge 02 solution — portfolio mini-project](../solutions/02-hybrid-key-exchange/)
- [Challenge 03 solution](../solutions/03-signature-verifier/)

## Important

The timing exercise is an experiment, not a proof of constant-time behavior. The hybrid exchange is a pedagogical composition, not a standardized or authenticated protocol. The signature-envelope example demonstrates cryptographic verification but does not establish trust in a public key. None of the reference code is a production cryptographic protocol or substitute for a security review.
