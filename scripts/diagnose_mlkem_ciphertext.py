#!/usr/bin/env python3
"""Record liboqs-python ML-KEM ciphertext-boundary behavior without hiding outputs."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import oqs


def describe_result(value: bytes) -> dict[str, object]:
    return {
        "type": type(value).__name__,
        "length": len(value),
        "sha256": hashlib.sha256(value).hexdigest(),
    }


def main() -> None:
    enabled = sorted(oqs.get_enabled_kem_mechanisms())
    algorithm = "ML-KEM-768"
    if algorithm not in enabled:
        raise SystemExit(f"{algorithm} is not enabled; available KEMs: {enabled}")

    observations: list[dict[str, object]] = []
    with oqs.KeyEncapsulation(algorithm) as recipient:
        public_key = recipient.generate_keypair()
        with oqs.KeyEncapsulation(algorithm) as sender:
            ciphertext, original_secret = sender.encap_secret(public_key)

        expected_length = int(recipient.details["length_ciphertext"])
        if len(ciphertext) != expected_length:
            raise AssertionError(
                f"encap_secret returned {len(ciphertext)} bytes; expected {expected_length}"
            )

        cases = [
            ("truncated_by_one", ciphertext[:-1]),
            ("extended_by_one", ciphertext + b"\\x00"),
            ("single_bit_flip", bytes([ciphertext[0] ^ 1]) + ciphertext[1:]),
            ("all_zero", bytes(expected_length)),
        ]

        for case_name, candidate in cases:
            call = "recipient.decap_secret(candidate_ciphertext)"
            item: dict[str, object] = {
                "case": case_name,
                "exact_call": call,
                "input_length": len(candidate),
                "expected_ciphertext_length": expected_length,
            }
            try:
                returned = recipient.decap_secret(candidate)
            except Exception as exc:  # diagnostic records the actual exception
                item["outcome"] = "exception"
                item["exception_type"] = type(exc).__name__
                item["exception_message"] = str(exc)
            else:
                item["outcome"] = "returned"
                item["return"] = describe_result(returned)
                item["equals_original_sender_secret"] = returned == original_secret
            observations.append(item)

    report = {
        "liboqs_version": oqs.oqs_version(),
        "liboqs_python_version": oqs.oqs_python_version(),
        "algorithm": algorithm,
        "observations": observations,
    }
    payload = json.dumps(report, indent=2, sort_keys=True) + "\\n"
    Path("artifacts").mkdir(exist_ok=True)
    Path("artifacts/mlkem-ciphertext-diagnostic.json").write_text(
        payload, encoding="utf-8"
    )
    print(payload, end="")

    by_case = {item["case"]: item for item in observations}
    truncated = by_case["truncated_by_one"]
    if truncated.get("outcome") == "returned" and truncated.get(
        "equals_original_sender_secret"
    ):
        raise SystemExit(
            "SECURITY-RELEVANT: truncated ciphertext returned the original shared secret"
        )

    for name in ("single_bit_flip", "all_zero"):
        item = by_case[name]
        if item.get("outcome") != "returned":
            raise SystemExit(f"{name}: expected implicit rejection without an exception")
        if item.get("equals_original_sender_secret") is not False:
            raise SystemExit(f"{name}: returned secret did not differ from original")


if __name__ == "__main__":
    main()
