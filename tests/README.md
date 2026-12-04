# Tests and Verification

The test suite is designed to run from the repository root after installing `requirements-dev.txt`.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

- `test_timing_analysis.py`: input validation, basic comparison behavior and statistics helper.
- `test_hybrid_kex.py`: native ML-KEM + X25519 round trip, 32-byte key agreement, transcript encoding and message validation.
- `test_signature_envelope.py`: native ML-DSA or SLH-DSA signature round trip and tampering rejection.
- `test_notebooks.py`: execute every repository notebook with nbclient and fail on cell errors.

The CI workflow additionally checks that all three standardized mechanism families are enabled before running the cryptographic tests. Notebook execution and native cryptographic tests are separate jobs/steps so failures are easier to diagnose.

A passing test suite is evidence for the tested code and environment only. It is not a cryptographic certification, a constant-time proof, or a security audit.
