# Module 03 — Post-Quantum Digital Signatures

[![Open in Colab: ML-DSA vs SLH-DSA](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/03-digital-signatures/01-mldsa-vs-slhdsa.ipynb)
[![Open in Colab: liboqs signatures](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/03-digital-signatures/02-liboqs-signatures-lab.ipynb)

This module studies two NIST-standardized post-quantum signature families:

- **ML-DSA — FIPS 204:** module-lattice-based signatures.
- **SLH-DSA — FIPS 205:** stateless hash-based signatures.

## Learning sequence

1. [01-mldsa-vs-slhdsa.ipynb](01-mldsa-vs-slhdsa.ipynb) explains signature semantics, module-lattice intuition, hash-tree construction, parameter sets and a tiny SHA-256 Merkle proof demonstration. The Merkle code is not SLH-DSA.
2. [02-liboqs-signatures-lab.ipynb](02-liboqs-signatures-lab.ipynb) runs key generation, signing and verification through native liboqs using liboqs-python.

## Parameter-set size reference

### ML-DSA (FIPS 204)

| Set | NIST category | Public key | Private key | Signature |
|---|---:|---:|---:|---:|
| ML-DSA-44 | 2 | 1,312 B | 2,560 B | 2,420 B |
| ML-DSA-65 | 3 | 1,952 B | 4,032 B | 3,309 B |
| ML-DSA-87 | 5 | 2,592 B | 4,896 B | 4,627 B |

### SLH-DSA (FIPS 205)

| Set | NIST category | Public key | Private key | Signature |
|---|---:|---:|---:|---:|
| SLH-DSA-SHA2-128s | 1 | 32 B | 64 B | 7,856 B |
| SLH-DSA-SHA2-128f | 1 | 32 B | 64 B | 17,088 B |
| SLH-DSA-SHA2-192s | 3 | 48 B | 96 B | 16,224 B |
| SLH-DSA-SHA2-192f | 3 | 48 B | 96 B | 35,664 B |
| SLH-DSA-SHA2-256s | 5 | 64 B | 128 B | 29,792 B |
| SLH-DSA-SHA2-256f | 5 | 64 B | 128 B | 49,856 B |

FIPS 205 also defines SHAKE variants with matching size profiles. The suffix `s` indicates smaller signatures / slower signing; `f` indicates faster signing / larger signatures.

## Installation

```bash
python -m pip install -r requirements.txt
```

The liboqs-python wrapper requires the native liboqs library. Follow the upstream platform-specific instructions:

- [liboqs-python](https://github.com/open-quantum-safe/liboqs-python)
- [liboqs](https://github.com/open-quantum-safe/liboqs)

The notebooks inspect enabled mechanisms at runtime and do not silently substitute another algorithm family.

## Security boundary

A successful sign/verify operation is an interoperability demonstration, not proof of FIPS 140 validation, secure key storage, side-channel resistance, identity authentication or production readiness. A signature verifies relative to the public key supplied; a protocol must authenticate that key.

## References

- [NIST FIPS 204 — ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [NIST FIPS 205 — SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [NIST SP 800-208 — Stateful hash-based signatures](https://csrc.nist.gov/pubs/sp/800/208/final)
- [Open Quantum Safe liboqs-python](https://github.com/open-quantum-safe/liboqs-python)

[Back to course overview](../README.md).
