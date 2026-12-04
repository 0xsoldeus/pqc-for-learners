# Module 04 — Hybrid Cryptography and Migration

[![Open in Colab: X25519 + ML-KEM hybrid lab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/0xsoldeus/pqc-for-learners/blob/main/04-migration-and-practice/03-hybrid-cryptography.ipynb)

This module demonstrates a **teaching-only** hybrid key-establishment flow combining a classical X25519 shared secret with a post-quantum ML-KEM shared secret, then deriving a 256-bit output using HKDF-SHA-256.

## Notebook

- [03-hybrid-cryptography.ipynb](03-hybrid-cryptography.ipynb)

The notebook models a responder publishing an ephemeral X25519 public key and an ML-KEM encapsulation key. The initiator computes X25519, encapsulates to the ML-KEM key, and sends its X25519 public key and KEM ciphertext. Both parties derive the same output using a length-delimited transcript and HKDF context.

## Critical security boundary

This is **not a standardized hybrid protocol**. It is a learning sketch of component composition and key derivation. It does not implement peer authentication, algorithm negotiation, downgrade protection, key confirmation, application encryption, or a reviewed security proof for the combiner. Do not use it as a production handshake or replacement for TLS.

For production, use a standardized, reviewed protocol profile and a maintained implementation. Authenticate peer keys and transcript, and ensure algorithm negotiation is downgrade-resistant.

## Dependencies

- Python 3.10+
- `cryptography` for X25519 and HKDF
- `liboqs-python` and native `liboqs` for ML-KEM

## References

- [NIST FIPS 203 — ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [RFC 7748 — X25519](https://www.rfc-editor.org/rfc/rfc7748)
- [RFC 5869 — HKDF](https://www.rfc-editor.org/rfc/rfc5869)
- [NIST SP 800-227 — KEM recommendations](https://csrc.nist.gov/pubs/sp/800/227/final)
- [Open Quantum Safe liboqs-python](https://github.com/open-quantum-safe/liboqs-python)

[Back to course overview](../README.md).
