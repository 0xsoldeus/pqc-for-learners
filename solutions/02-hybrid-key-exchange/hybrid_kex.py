"""Educational X25519 + ML-KEM hybrid key-establishment sketch.

NOT a standardized protocol, authenticated handshake, or production library.
"""

from __future__ import annotations

from dataclasses import dataclass
import hashlib

import oqs
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

PROTOCOL_ID = b"PQC-FOR-LEARNERS-HYBRID-X25519-MLKEM-v1"
OUTPUT_KEY_BYTES = 32


@dataclass(frozen=True)
class RecipientPublicBundle:
    """Public material shared by the responder for one teaching session."""

    algorithm: str
    x25519_public_key: bytes
    mlkem_public_key: bytes


@dataclass(frozen=True)
class InitiatorMessage:
    """Public values sent by the initiator to the responder."""

    algorithm: str
    x25519_public_key: bytes
    mlkem_ciphertext: bytes


def encode_fields(*fields: bytes) -> bytes:
    """Encode each byte string with a four-byte big-endian length prefix."""
    encoded = bytearray()
    for field in fields:
        if not isinstance(field, bytes):
            raise TypeError("transcript fields must be bytes")
        if len(field) >= 2**32:
            raise ValueError("transcript field is too large")
        encoded.extend(len(field).to_bytes(4, "big"))
        encoded.extend(field)
    return bytes(encoded)


def _validate_algorithm(algorithm: str) -> None:
    if not isinstance(algorithm, str) or not algorithm.startswith("ML-KEM-"):
        raise ValueError("algorithm must be a FIPS 203 ML-KEM identifier")
    if algorithm not in oqs.get_enabled_kem_mechanisms():
        raise RuntimeError(f"ML-KEM mechanism is not enabled: {algorithm}")


def _transcript(
    algorithm: str,
    recipient_x25519_public: bytes,
    initiator_x25519_public: bytes,
    recipient_mlkem_public: bytes,
    ciphertext: bytes,
) -> bytes:
    return encode_fields(
        PROTOCOL_ID,
        algorithm.encode("ascii"),
        recipient_x25519_public,
        initiator_x25519_public,
        recipient_mlkem_public,
        ciphertext,
    )


def _derive_key(
    x25519_secret: bytes,
    mlkem_secret: bytes,
    transcript: bytes,
) -> bytes:
    if len(x25519_secret) != 32 or len(mlkem_secret) != 32:
        raise ValueError("both component shared secrets must be 32 bytes")

    ikm = encode_fields(
        b"PQC-FOR-LEARNERS-HYBRID-IKM-v1",
        b"X25519",
        x25519_secret,
        b"ML-KEM",
        mlkem_secret,
    )
    transcript_hash = hashlib.sha256(transcript).digest()
    return HKDF(
        algorithm=hashes.SHA256(),
        length=OUTPUT_KEY_BYTES,
        salt=transcript_hash,
        info=b"PQC-FOR-LEARNERS-HYBRID-KEY-v1",
    ).derive(ikm)


class HybridRecipient:
    """One-shot responder holding ephemeral X25519 and ML-KEM private keys."""

    def __init__(self, algorithm: str = "ML-KEM-768") -> None:
        _validate_algorithm(algorithm)
        self.algorithm = algorithm
        self._x25519_private = X25519PrivateKey.generate()
        self._kem = oqs.KeyEncapsulation(algorithm)
        self._kem_public = self._kem.generate_keypair()
        self._x25519_public = self._x25519_private.public_key().public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )
        self._used = False
        self._closed = False

    def public_bundle(self) -> RecipientPublicBundle:
        if self._closed:
            raise RuntimeError("recipient has been closed")
        return RecipientPublicBundle(
            algorithm=self.algorithm,
            x25519_public_key=self._x25519_public,
            mlkem_public_key=self._kem_public,
        )

    def decapsulate(self, message: InitiatorMessage) -> bytes:
        if self._closed:
            raise RuntimeError("recipient has been closed")
        if self._used:
            raise RuntimeError("this one-shot recipient has already been used")
        if not isinstance(message, InitiatorMessage):
            raise TypeError("message must be an InitiatorMessage")
        if message.algorithm != self.algorithm:
            raise ValueError("message algorithm does not match recipient key")
        if not isinstance(message.x25519_public_key, bytes) or len(message.x25519_public_key) != 32:
            raise ValueError("initiator X25519 public key must be exactly 32 bytes")
        if not isinstance(message.mlkem_ciphertext, bytes) or (
            len(message.mlkem_ciphertext) != self._kem.details["length_ciphertext"]
        ):
            raise ValueError("ML-KEM ciphertext has an invalid type or length")

        # X25519 rejects invalid/low-order public inputs in the cryptography API.
        x_secret = self._x25519_private.exchange(
            X25519PublicKey.from_public_bytes(message.x25519_public_key)
        )
        mlkem_secret = self._kem.decap_secret(message.mlkem_ciphertext)
        transcript = _transcript(
            self.algorithm,
            self._x25519_public,
            message.x25519_public_key,
            self._kem_public,
            message.mlkem_ciphertext,
        )
        key = _derive_key(x_secret, mlkem_secret, transcript)
        self._used = True
        return key

    def close(self) -> None:
        if not self._closed:
            self._kem.free()
            self._closed = True

    def __enter__(self) -> "HybridRecipient":
        if self._closed:
            raise RuntimeError("recipient has been closed")
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()


def encapsulate(bundle: RecipientPublicBundle) -> tuple[InitiatorMessage, bytes]:
    """Initiator operation: return the public message and its derived key."""
    if not isinstance(bundle, RecipientPublicBundle):
        raise TypeError("bundle must be a RecipientPublicBundle")
    _validate_algorithm(bundle.algorithm)
    if not isinstance(bundle.x25519_public_key, bytes) or len(bundle.x25519_public_key) != 32:
        raise ValueError("recipient X25519 public key must be exactly 32 bytes")
    if not isinstance(bundle.mlkem_public_key, bytes) or not bundle.mlkem_public_key:
        raise ValueError("recipient ML-KEM public key must be non-empty")

    initiator_private = X25519PrivateKey.generate()
    initiator_public = initiator_private.public_key().public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw,
    )
    x_secret = initiator_private.exchange(
        X25519PublicKey.from_public_bytes(bundle.x25519_public_key)
    )

    with oqs.KeyEncapsulation(bundle.algorithm) as kem_sender:
        if len(bundle.mlkem_public_key) != kem_sender.details["length_public_key"]:
            raise ValueError("ML-KEM public key has an invalid length")
        ciphertext, mlkem_secret = kem_sender.encap_secret(bundle.mlkem_public_key)

    message = InitiatorMessage(
        algorithm=bundle.algorithm,
        x25519_public_key=initiator_public,
        mlkem_ciphertext=ciphertext,
    )
    transcript = _transcript(
        bundle.algorithm,
        bundle.x25519_public_key,
        initiator_public,
        bundle.mlkem_public_key,
        ciphertext,
    )
    return message, _derive_key(x_secret, mlkem_secret, transcript)


if __name__ == "__main__":
    selected = "ML-KEM-768"
    if selected not in oqs.get_enabled_kem_mechanisms():
        selected = next(
            (name for name in oqs.get_enabled_kem_mechanisms() if name.startswith("ML-KEM-")),
            "",
        )
    if not selected:
        raise SystemExit("No enabled FIPS 203 ML-KEM mechanism is available.")

    with HybridRecipient(selected) as responder:
        public_bundle = responder.public_bundle()
        public_message, initiator_key = encapsulate(public_bundle)
        responder_key = responder.decapsulate(public_message)
        assert initiator_key == responder_key
        print(f"{selected} hybrid round trip: PASS")
        print(f"Derived key length: {len(initiator_key)} bytes")
        print("Key material is intentionally not printed.")
