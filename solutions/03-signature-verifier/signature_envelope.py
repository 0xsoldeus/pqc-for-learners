"""JSON-compatible educational envelope for ML-DSA and SLH-DSA signatures."""

from __future__ import annotations

import base64
import binascii
from typing import Any

import oqs

FORMAT_VERSION = 1


def _normalize_algorithm_name(name: str) -> str:
    """Normalize provider spelling for validation; never rewrite stored names."""
    return name.casefold().replace("_", "-")


def _require_pqc_signature_algorithm(algorithm: str) -> None:
    if not isinstance(algorithm, str):
        raise ValueError(
            f"algorithm must identify ML-DSA or SLH-DSA, got {algorithm!r}"
        )
    normalized = _normalize_algorithm_name(algorithm)
    if not (
        normalized.startswith("ml-dsa-") or normalized.startswith("slh-dsa-")
    ):
        raise ValueError(
            f"algorithm must identify ML-DSA or SLH-DSA, got {algorithm!r}"
        )
    if algorithm not in oqs.get_enabled_sig_mechanisms():
        raise RuntimeError(f"signature mechanism is not enabled: {algorithm}")


def create_envelope(algorithm: str, message: bytes) -> dict[str, Any]:
    """Generate an ephemeral key pair and return a signed JSON-ready envelope."""
    if not isinstance(message, bytes):
        raise TypeError("message must be bytes")
    _require_pqc_signature_algorithm(algorithm)

    with oqs.Signature(algorithm) as signer:
        public_key = signer.generate_keypair()
        signature = signer.sign(message)

    return {
        "format": "pqc-for-learners-signature",
        "version": FORMAT_VERSION,
        "algorithm": algorithm,
        "message_b64": base64.b64encode(message).decode("ascii"),
        "public_key_b64": base64.b64encode(public_key).decode("ascii"),
        "signature_b64": base64.b64encode(signature).decode("ascii"),
    }


def _decode_base64_field(envelope: dict[str, Any], name: str) -> bytes:
    value = envelope.get(name)
    if not isinstance(value, str):
        raise ValueError(f"{name} must be a Base64 string")
    try:
        return base64.b64decode(value, validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError(f"{name} is not valid Base64") from exc


def verify_envelope(envelope: dict[str, Any]) -> bool:
    """Verify a well-formed envelope; malformed structure raises ValueError."""
    if not isinstance(envelope, dict):
        raise TypeError("envelope must be a dictionary")
    required = {
        "format",
        "version",
        "algorithm",
        "message_b64",
        "public_key_b64",
        "signature_b64",
    }
    if set(envelope) != required:
        raise ValueError("envelope fields do not match the required schema")
    if envelope["format"] != "pqc-for-learners-signature":
        raise ValueError("unsupported envelope format")
    if type(envelope["version"]) is not int or envelope["version"] != FORMAT_VERSION:
        raise ValueError("unsupported envelope version")

    algorithm = envelope["algorithm"]
    _require_pqc_signature_algorithm(algorithm)
    message = _decode_base64_field(envelope, "message_b64")
    public_key = _decode_base64_field(envelope, "public_key_b64")
    signature = _decode_base64_field(envelope, "signature_b64")
    if not public_key or not signature:
        raise ValueError("public key and signature must be non-empty")

    with oqs.Signature(algorithm) as verifier:
        if len(public_key) != verifier.details["length_public_key"]:
            raise ValueError("public key has an invalid length")
        if len(signature) != verifier.details["length_signature"]:
            raise ValueError("signature has an invalid length")
        return bool(verifier.verify(message, signature, public_key))


if __name__ == "__main__":
    enabled = oqs.get_enabled_sig_mechanisms()
    algorithm = next(
        (name for name in ("ML-DSA-65", "SLH-DSA-SHA2-128s") if name in enabled),
        next(
            (name for name in enabled if _normalize_algorithm_name(name).startswith(("ml-dsa-", "slh-dsa-"))),
            "",
        ),
    )
    if not algorithm:
        raise SystemExit("No enabled ML-DSA or SLH-DSA mechanism is available.")
    sample = b"Firmware manifest: version 1.0.0"
    envelope = create_envelope(algorithm, sample)
    print("Valid envelope:", verify_envelope(envelope))
    envelope["message_b64"] = base64.b64encode(sample + b" modified").decode("ascii")
    print("Tampered envelope verifies:", verify_envelope(envelope))
