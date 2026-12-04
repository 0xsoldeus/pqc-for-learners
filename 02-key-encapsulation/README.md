# Module 02 — Key Encapsulation with ML-KEM

[![Open in Colab: liboqs ML-KEM Lab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/02-key-encapsulation/02-liboqs-lab.ipynb)

This module connects the lattice mathematics from Module 01 to the standardized Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in NIST FIPS 203.

## Learning sequence

1. **Mathematical building blocks — `mlkem_math.py`:** inspect polynomial arithmetic in \(\mathbb{Z}_q[x]/(x^n+1)\), centered-binomial sampling, coefficient compression/decompression, and a small module-LWE-shaped relation.
2. **Practical KEM lab — [02-liboqs-lab.ipynb](02-liboqs-lab.ipynb):** use the Open Quantum Safe `liboqs-python` binding to run actual ML-KEM key generation, encapsulation, and decapsulation.

## Important implementation boundary

`mlkem_math.py` is **not** a pure-Python implementation of ML-KEM. It is a collection of selected, readable mathematical building blocks. It deliberately omits the complete FIPS 203 algorithm, including the full SHAKE-based sampling and encoding paths, NTT-domain arithmetic, complete K-PKE construction, key/ciphertext serialization, implicit-rejection decapsulation, and all required validation details.

The practical notebook uses the native `liboqs` implementation through its Python wrapper. The wrapper's availability and enabled algorithm list depend on how the native library was built. The notebook checks support at runtime rather than assuming every mechanism is enabled. Using an implementation of the ML-KEM algorithm through liboqs does **not** by itself mean the installed library or host cryptographic module is FIPS 140 validated or approved for a regulated deployment.

## ML-KEM parameter sets

FIPS 203 defines three parameter sets:

| Parameter set | NIST security category | Encapsulation key | Ciphertext | Shared secret |
|---|---:|---:|---:|---:|
| ML-KEM-512 | 1 | 800 bytes | 768 bytes | 32 bytes |
| ML-KEM-768 | 3 | 1,184 bytes | 1,088 bytes | 32 bytes |
| ML-KEM-1024 | 5 | 1,568 bytes | 1,568 bytes | 32 bytes |

These are standardized encodings; inspect the active library's mechanism details in the lab rather than hardcoding assumptions into application code.

## Setup

Install the Python requirements:

```bash
python -m pip install -r requirements.txt
```

The `liboqs-python` wrapper depends on the native `liboqs` library. Follow the upstream installation instructions for your operating system, including CMake and a C compiler where required:

- [liboqs-python installation guide](https://github.com/open-quantum-safe/liboqs-python)
- [liboqs project](https://github.com/open-quantum-safe/liboqs)

After installation, verify that the wrapper can import and list enabled KEM mechanisms:

```python
import oqs
print(oqs.get_enabled_kem_mechanisms())
```

## KEM workflow

A KEM is not conventional public-key encryption. Its API is:

```text
Recipient: (encapsulation_key, decapsulation_key) = KeyGen()
Sender:    (ciphertext, shared_secret_sender) = Encaps(encapsulation_key)
Recipient: shared_secret_recipient = Decaps(decapsulation_key, ciphertext)
```

The sender transmits the ciphertext. Both parties should derive the same shared secret. That shared secret is then used with an appropriate KDF/key schedule and symmetric authenticated encryption in a complete protocol.

## Safety and scope

- Never use the pedagogical Python building blocks to protect real information.
- Do not print, commit, or log private decapsulation keys or shared secrets in real applications.
- The notebook is a learning lab, not a validation or certification test.
- FIPS 203 has a NIST planning note concerning an identified issue and a future revision; consult the current NIST publication and errata before relying on the standard in deployment.

## References

- [NIST FIPS 203 — ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [NIST SP 800-227 — Recommendations for Key-Encapsulation Mechanisms](https://csrc.nist.gov/pubs/sp/800/227/final)
- [Open Quantum Safe liboqs-python](https://github.com/open-quantum-safe/liboqs-python)
- [Open Quantum Safe liboqs](https://github.com/open-quantum-safe/liboqs)

[Back to the course overview](../README.md).
