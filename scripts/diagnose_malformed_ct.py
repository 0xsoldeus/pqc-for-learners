#!/usr/bin/env python3
"""Measure ML-KEM-768 decapsulation behavior for five independent cases."""
from __future__ import annotations

import json
from pathlib import Path

import oqs


def run_case(algorithm: str, case: str) -> dict[str, object]:
    # Every case gets fresh recipient/sender objects so one malformed input
    # cannot corrupt state or prevent the remaining observations.
    with oqs.KeyEncapsulation(algorithm) as recipient:
        public_key = recipient.generate_keypair()
        with oqs.KeyEncapsulation(algorithm) as sender:
            ciphertext, original_ss = sender.encap_secret(public_key)

        expected = int(recipient.details["length_ciphertext"])
        if len(ciphertext) != expected:
            raise RuntimeError(
                f"encapsulation produced {len(ciphertext)} bytes, metadata says {expected}"
            )

        if case == "A":
            candidate = ciphertext
        elif case == "B":
            candidate = ciphertext[:-1]
        elif case == "C":
            candidate = ciphertext + b"\x00"
        elif case == "D":
            candidate = bytes([ciphertext[0] ^ 1]) + ciphertext[1:]
        elif case == "E":
            candidate = bytes(expected)
        else:
            raise ValueError(f"unknown diagnostic case: {case}")

        result: dict[str, object] = {
            "case": case,
            "mechanism": algorithm,
            "expected_ct_len": expected,
            "input_len": len(candidate),
            "raised": False,
            "exc_type": None,
            "exc_msg": None,
            "returned_ss_bytes": None,
            "returned_ss_equals_original": None,
        }
        try:
            returned_ss = recipient.decap_secret(candidate)
        except Exception as exc:
            result.update(
                raised=True,
                exc_type=type(exc).__name__,
                exc_msg=str(exc),
            )
        else:
            result.update(
                returned_ss_bytes=len(returned_ss),
                returned_ss_equals_original=(returned_ss == original_ss),
            )
        return result


def main() -> None:
    algorithm = "ML-KEM-768"
    if algorithm not in oqs.get_enabled_kem_mechanisms():
        raise SystemExit(f"{algorithm} is not enabled")

    cases = [run_case(algorithm, case) for case in "ABCDE"]
    report = {
        "liboqs_version": oqs.oqs_version(),
        "liboqs_python_version": oqs.oqs_python_version(),
        "cases": cases,
    }
    payload = json.dumps(report, indent=2, sort_keys=True)
    print(payload)

    Path("artifacts").mkdir(exist_ok=True)
    Path("artifacts/mlkem-ciphertext-diagnostic.json").write_text(
        payload + "\n", encoding="utf-8"
    )

    # This is the harness control: exact ciphertext must recover the
    # encapsulated secret. Only failure of this control makes the diagnostic
    # step fail; malformed-input observations are measurements.
    control = cases[0]
    if control["raised"] or control["returned_ss_equals_original"] is not True:
        raise SystemExit(
            "CONTROL CASE A FAILED: exact ciphertext did not recover original shared secret"
        )


if __name__ == "__main__":
    main()
