from __future__ import annotations

import pytest

oqs = pytest.importorskip("oqs")

from solutions_02_hybrid import hybrid_module


def enabled_mlkem():
    names = oqs.get_enabled_kem_mechanisms()
    return "ML-KEM-768" if "ML-KEM-768" in names else next(
        (name for name in names if name.startswith("ML-KEM-")), None
    )


def test_hybrid_round_trip_and_one_shot_lifecycle():
    algorithm = enabled_mlkem()
    if algorithm is None:
        pytest.skip("No native FIPS 203 ML-KEM mechanism enabled")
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
    if algorithm is None:
        pytest.skip("No native FIPS 203 ML-KEM mechanism enabled")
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
    if algorithm is None:
        pytest.skip("No native FIPS 203 ML-KEM mechanism enabled")
    with hybrid_module.HybridRecipient(algorithm) as recipient:
        message, _ = hybrid_module.encapsulate(recipient.public_bundle())
        changed = hybrid_module.InitiatorMessage(
            algorithm=algorithm,
            x25519_public_key=b"short",
            mlkem_ciphertext=message.mlkem_ciphertext,
        )
        with pytest.raises(ValueError, match="exactly 32"):
            recipient.decapsulate(changed)
