# Challenge 03 — Post-Quantum Signature Envelope Verifier

**Difficulty:** Intermediate–Advanced  
**Topics:** ML-DSA, SLH-DSA, serialization, integrity, key trust.

## Goal

Create a compact JSON-compatible envelope that carries an algorithm identifier, a message, a public key and a signature. Use native liboqs to sign and verify with ML-DSA or SLH-DSA.

## Requirements

1. Generate a fresh key pair for a demonstration.
2. Sign arbitrary message bytes.
3. Encode message, public key and signature using Base64.
4. Include an explicit format version and exact algorithm identifier.
5. Decode Base64 strictly and validate required fields.
6. Verify the original message and reject modified messages/signatures.
7. Never include the private key in the envelope.
8. Explain why verification against an untrusted public key does not establish signer identity.

## Acceptance criteria

- Support enabled ML-DSA and SLH-DSA mechanisms.
- Reject unknown formats, malformed Base64 and unsupported algorithms.
- Return a clear Boolean verification result for a well-formed envelope.
- Tests cover valid messages, tampering and malformed envelopes.
- Documentation explains public-key pinning, certificates or another trust mechanism.

## Run

```bash
python -m pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -q tests/test_signature_envelope.py
```

Reference implementation: [`solutions/03-signature-verifier/signature_envelope.py`](../../solutions/03-signature-verifier/signature_envelope.py).
