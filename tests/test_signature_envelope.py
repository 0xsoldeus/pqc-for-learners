from __future__ import annotations

import base64
import copy

import oqs
import pytest

from solutions_03_signature import signature_module


def normalize_algorithm(name: str) -> str:
    return name.casefold().replace("_", "-")


def resolve_native_algorithm(names, wanted: str) -> str:
    enabled = sorted(names)
    matches = [
        name
        for name in enabled
        if normalize_algorithm(name).startswith(normalize_algorithm(wanted))
    ]
    if not matches:
        pytest.fail(f"CI requires native {wanted}; enabled mechanisms: {enabled}")
    return matches[0]


@pytest.mark.parametrize("wanted", ["ml-dsa-65", "slh-dsa"])
def test_native_signature_family_round_trip_and_tampering(wanted):
    algorithm = resolve_native_algorithm(oqs.get_enabled_sig_mechanisms(), wanted)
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
    algorithm = resolve_native_algorithm(oqs.get_enabled_sig_mechanisms(), "ml-dsa-65")
    envelope = signature_module.create_envelope(algorithm, b"sample")
    for version in (True, 1.0):
        with pytest.raises(ValueError, match="version"):
            signature_module.verify_envelope(dict(envelope, version=version))

    for field in ("public_key_b64", "signature_b64"):
        raw = base64.b64decode(envelope[field])
        for wrong_size in (raw[:-1], raw + bytes(1)):
            malformed = dict(envelope)
            malformed[field] = base64.b64encode(wrong_size).decode("ascii")
            with pytest.raises(ValueError, match="length"):
                signature_module.verify_envelope(malformed)

    malformed = dict(envelope)
    malformed.pop("signature_b64")
    with pytest.raises(ValueError, match="fields"):
        signature_module.verify_envelope(malformed)

    malformed = dict(envelope)
    malformed["message_b64"] = "not base64!"
    with pytest.raises(ValueError, match="Base64"):
        signature_module.verify_envelope(malformed)



def test_underscore_form_provider_identifier_round_trips_exactly():
    algorithm = resolve_native_algorithm(
        oqs.get_enabled_sig_mechanisms(), "slh-dsa"
    )
    assert "_" in algorithm, f"Expected provider underscore spelling, got {algorithm!r}"

    envelope = signature_module.create_envelope(
        algorithm, b"underscore provider identifier"
    )
    assert envelope["algorithm"] == algorithm
    assert signature_module.verify_envelope(envelope)
