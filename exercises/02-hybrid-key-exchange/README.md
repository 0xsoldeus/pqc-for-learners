# Challenge 02 — Hybrid Key-Exchange Mini-Project

<badge>Portfolio project</badge>

**Difficulty:** Advanced  
**Topics:** X25519, ML-KEM, HKDF-SHA-256, transcript binding, API design, test engineering.

## Objective

Build a small Python package that demonstrates a two-party hybrid key-establishment flow using:

- X25519 from the `cryptography` package.
- ML-KEM from native `liboqs` through `liboqs-python`.
- HKDF-SHA-256 for deriving a fixed-length output key.
- A canonical, length-delimited transcript with domain separation.

This is intended to demonstrate protocol engineering discipline: explicit roles, typed messages, input validation, deterministic transcript construction, resource lifecycle management, tests and clear security documentation.

## Protocol sketch

1. The responder creates an ephemeral X25519 key pair and an ML-KEM key pair.
2. The responder publishes both public keys and the exact ML-KEM algorithm identifier.
3. The initiator creates an ephemeral X25519 key pair, computes the X25519 shared secret, and encapsulates to the responder's ML-KEM public key.
4. The initiator combines the two component secrets using a length-delimited encoding and derives a 32-byte key with HKDF-SHA-256.
5. The initiator sends its X25519 public key and ML-KEM ciphertext.
6. The responder computes the matching X25519 secret, decapsulates the ML-KEM ciphertext and derives the same key from the same transcript.

## Required engineering features

- Use ML-KEM only; do not silently substitute Kyber or an unrelated KEM.
- Validate algorithm identifiers and byte-string inputs.
- Keep private key material inside the cryptographic objects; never print or serialize it.
- Use length-prefix encoding instead of ambiguous byte concatenation.
- Bind the protocol label, algorithm identifier, both X25519 public keys, the ML-KEM public key and ciphertext into the transcript.
- Apply HKDF with SHA-256 and a domain-separated `info` value.
- Provide explicit cleanup/context-manager behavior for native resources.
- Reject malformed messages, algorithm mismatches and reuse of a one-shot responder instance.
- Include tests for a successful round trip, malformed inputs, transcript encoding and one-shot lifecycle behavior.

## Acceptance criteria

- `python -m pytest -q tests/test_hybrid_kex.py` passes with native liboqs available.
- The two independently derived 32-byte keys match.
- A modified transcript produces a different derived output in the demonstration.
- Tests prove that malformed or mismatched messages are rejected.
- Documentation clearly states that the sketch has no peer authentication, no downgrade-resistant negotiation, no key confirmation, no replay protection and no standardized combiner proof.

## Threat-model boundary

**This project is not a production handshake.** Neither X25519 nor ML-KEM authenticates a peer. An active attacker can substitute public keys. The notebook and solution do not provide a standardized hybrid protocol, certificate validation, authenticated negotiation, downgrade protection, key confirmation, replay handling or application-data encryption.

For real systems, use a reviewed, standardized protocol profile and a maintained implementation. Do not deploy this teaching package as a TLS replacement or as an application protocol.

## Run

```bash
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -q tests/test_hybrid_kex.py
```

Reference implementation: [`solutions/02-hybrid-key-exchange/hybrid_kex.py`](../../solutions/02-hybrid-key-exchange/hybrid_kex.py).
