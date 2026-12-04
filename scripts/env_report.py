#!/usr/bin/env python3
"""Emit a machine-readable inventory of the native liboqs environment."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path

import oqs


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("artifacts/mechanisms.json"))
    args = parser.parse_args()

    report = {
        "liboqs_version": oqs.oqs_version(),
        "liboqs_python_version": oqs.oqs_python_version(),
        # These are the complete enabled mechanism inventories exposed by
        # the public liboqs-python API; preserve the requested JSON key names.
        "KEMs": sorted(oqs.get_enabled_kem_mechanisms()),
        "Sigs": sorted(oqs.get_enabled_sig_mechanisms()),
    }
    payload = json.dumps(report, indent=2, sort_keys=True) + "\n"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload, encoding="utf-8")

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as summary:
            summary.write("## Native liboqs environment report\n\n")
            summary.write(f"- liboqs: `{report['liboqs_version']}`\n")
            summary.write(f"- liboqs-python: `{report['liboqs_python_version']}`\n\n")
            summary.write("```json\n")
            summary.write(payload)
            summary.write("```\n")

    print(payload, end="")


if __name__ == "__main__":
    main()
