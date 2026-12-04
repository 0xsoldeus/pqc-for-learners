from __future__ import annotations

import base64
import copy

import pytest

oqs = pytest.importorskip("oqs")

from solutions_03_signature import signature_module


@pytest.mark.parametrize(
    "family,preferred",
    [
        ("ML-DSA-", "ML-DSA-65"),
        ("SLH-DSA-", "SLH-DSA-SHA2-128s"),
    ],
)
def test_native_signature_family_round_trip_and_tampering(family, preferred):
    enabled = oqs.get_enabled_sig_mechanisms()
    algorithm = preferred if preferred in enabled else next(
        (name for name in enabled if name.startswith(family)), None
    )
    if algorithm is None:
        pytest.fail(f"CI requires an enabled native {family} mechanism")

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
    enabled = oqs.get_enabled_sig_mechanisms()
    algorithm = next(
        (name for name in enabled if name.startswith(("ML-DSA-", "SLH-DSA-"))),
        None,
    )
    if algorithm is None:
        pytest.fail("CI requires an enabled native ML-DSA or SLH-DSA mechanism")

    envelope = signature_module.create_envelope(algorithm, b"sample")
    malformed = dict(envelope)
    malformed.pop("signature_b64")
    with pytest.raises(ValueError, match="fields"):
        signature_module.verify_envelope(malformed)

    malformed = dict(envelope)
    malformed["message_b64"] = "not base64!"
    with pytest.raises(ValueError, match="Base64"):
        signature_module.verify_envelope(malformed)
