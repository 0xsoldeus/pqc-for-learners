from __future__ import annotations

from dataclasses import replace

import pytest
import oqs

from solutions_02_hybrid import hybrid_module


def enabled_mlkem() -> str:
    names = sorted(oqs.get_enabled_kem_mechanisms())
    normalize = lambda name: name.casefold().replace("_", "-")
    matches = [name for name in names if normalize(name).startswith("ml-kem-768")]
    if not matches:
        pytest.fail(f"Required native ML-KEM-768 is unavailable; enabled KEMs: {names}")
    return matches[0]


def test_hybrid_round_trip_and_one_shot_lifecycle():
    algorithm = enabled_mlkem()
    with hybrid_module.HybridRecipient(algorithm) as recipient:
        bundle = recipient.public_bundle()
        message, initiator_key = hybrid_module.encapsulate(bundle)
        responder_key = recipient.decapsulate(message)
        assert len(initiator_key) == 32
        assert initiator_key == responder_key
        with pytest.raises(RuntimeError, match="already been used"):
            recipient.decapsulate(message)


def test_length_delimited_encoding_is_unambiguous():
    encode = hybrid_module.encode_fields
    assert encode(b"ab", b"c") != encode(b"a", b"bc")
    assert encode(b"", b"x") != encode(b"x", b"")


def test_hybrid_rejects_algorithm_mismatch():
    algorithm = enabled_mlkem()
    with hybrid_module.HybridRecipient(algorithm) as recipient:
        message, _ = hybrid_module.encapsulate(recipient.public_bundle())
        changed = hybrid_module.InitiatorMessage(
            algorithm="ML-KEM-INVALID",
            x25519_public_key=message.x25519_public_key,
            mlkem_ciphertext=message.mlkem_ciphertext,
        )
        with pytest.raises(ValueError, match="does not match"):
            recipient.decapsulate(changed)


def test_hybrid_rejects_malformed_x25519_key():
    algorithm = enabled_mlkem()
    with hybrid_module.HybridRecipient(algorithm) as recipient:
        message, _ = hybrid_module.encapsulate(recipient.public_bundle())
        changed = hybrid_module.InitiatorMessage(
            algorithm=algorithm,
            x25519_public_key=b"short",
            mlkem_ciphertext=message.mlkem_ciphertext,
        )
        with pytest.raises(ValueError, match="exactly 32"):
            recipient.decapsulate(changed)


@pytest.mark.parametrize("delta", [-1, 1])
def test_hybrid_validates_mlkem_input_lengths(delta):
    def resize(value):
        return value[:-1] if delta < 0 else value + bytes(1)

    with hybrid_module.HybridRecipient(enabled_mlkem()) as recipient:
        bundle = recipient.public_bundle()
        with pytest.raises(ValueError, match="public key.*length"):
            hybrid_module.encapsulate(replace(bundle, mlkem_public_key=resize(bundle.mlkem_public_key)))

        message, key = hybrid_module.encapsulate(bundle)
        with pytest.raises(ValueError, match="ciphertext.*length"):
            recipient.decapsulate(replace(message, mlkem_ciphertext=resize(message.mlkem_ciphertext)))
        assert recipient.decapsulate(message) == key
