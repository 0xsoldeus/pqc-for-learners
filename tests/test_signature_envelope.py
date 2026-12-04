from __future__ import annotations

import base64
import copy

import pytest

oqs = pytest.importorskip("oqs")

from solutions_03_signature import signature_module


def available_algorithm():
    enabled = oqs.get_enabled_sig_mechanisms()
    for preferred in ("ML-DSA-65", "SLH-DSA-SHA2-128s"):
        if preferred in enabled:
            return preferred
    return next(
        (name for name in enabled if name.startswith(("ML-DSA-", "SLH-DSA-"))),
        None,
    )


def test_native_signature_envelope_round_trip_and_tampering():
    algorithm = available_algorithm()
    if algorithm is None:
        pytest.skip("No native ML-DSA or SLH-DSA mechanism enabled")
    message = b"pqc-for-learners signed test payload"
    envelope = signature_module.create_envelope(algorithm, message)
    assert signature_module.verify_envelope(envelope)

    changed_message = copy.deepcopy(envelope)
    changed_message["message_b64"] = base64.b64encode(message + b"!").decode("ascii")
    assert not signature_module.verify_envelope(changed_message)

    changed_signature = copy.deepcopy(envelope)
    raw = bytearray(base64.b64decode(changed_signature["signature_b64"]))
    raw[0] ^= 1
    changed_signature["signature_b64"] = base64.b64encode(raw).decode("ascii")
    assert not signature_module.verify_envelope(changed_signature)


def test_signature_envelope_rejects_bad_schema_and_base64():
    algorithm = available_algorithm()
    if algorithm is None:
        pytest.skip("No native ML-DSA or SLH-DSA mechanism enabled")
    envelope = signature_module.create_envelope(algorithm, b"sample")
    malformed = dict(envelope)
    malformed.pop("signature_b64")
    with pytest.raises(ValueError, match="fields"):
        signature_module.verify_envelope(malformed)

    malformed = dict(envelope)
    malformed["message_b64"] = "not base64!"
    with pytest.raises(ValueError, match="Base64"):
        signature_module.verify_envelope(malformed)
