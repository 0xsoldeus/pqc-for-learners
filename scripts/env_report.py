#!/usr/bin/env python3
"""Report enabled native liboqs mechanisms and enforce required families."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Iterable

import oqs


def normalize(name: str) -> str:
    """Normalize spelling only for matching; preserve provider names in output."""
    return name.casefold().replace("_", "-")


def resolve(names: Iterable[str], wanted: str) -> list[str]:
    """Resolve one required mechanism or family from the provider's own names."""
    hits = sorted(name for name in names if normalize(name).startswith(normalize(wanted)))
    if not hits:
        raise SystemExit(
            f"missing {wanted}; available: {sorted(names)}"
        )
    return hits


def render_verification(report: dict[str, object]) -> str:
    resolved = report["resolved_required"]
    lines = [
        "# Native PQC environment verification",
        "",
        f"- liboqs: `{report['liboqs_version']}`",
        f"- liboqs-python: `{report['liboqs_python_version']}`",
        "",
        "Names below are the exact mechanism identifiers returned by liboqs-python.",
        "Matching normalizes underscores to hyphens; emitted identifiers are not rewritten.",
        "",
    ]
    for requested in ("ml-kem-768", "ml-dsa-65", "slh-dsa"):
        names = resolved[requested]
        lines.extend([f"## {requested}", ""])
        lines.extend(f"- `{name}`" for name in names)
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("artifacts/mechanisms.json"))
    parser.add_argument("--verification-md", type=Path, default=Path("VERIFICATION.md"))
    args = parser.parse_args()

    kems = sorted(oqs.get_enabled_kem_mechanisms())
    sigs = sorted(oqs.get_enabled_sig_mechanisms())
    resolved = {
        "ml-kem-768": resolve(kems, "ml-kem-768"),
        "ml-dsa-65": resolve(sigs, "ml-dsa-65"),
        "slh-dsa": resolve(sigs, "slh-dsa"),
    }
    report = {
        "liboqs_version": oqs.oqs_version(),
        "liboqs_python_version": oqs.oqs_python_version(),
        "KEMs": kems,
        "Sigs": sigs,
        "resolved_required": resolved,
    }
    payload = json.dumps(report, indent=2, sort_keys=True) + "\n"

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload, encoding="utf-8")
    verification = render_verification(report)
    args.verification_md.write_text(verification, encoding="utf-8")

    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as summary:
            summary.write("## Native liboqs environment report\n\n")
            summary.write(f"- liboqs: `{report['liboqs_version']}`\n")
            summary.write(f"- liboqs-python: `{report['liboqs_python_version']}`\n\n")
            summary.write("### Resolved required mechanisms\n\n")
            for wanted, names in resolved.items():
                summary.write(f"- {wanted}: {', '.join(names)}\n")
            summary.write("\n```json\n")
            summary.write(payload)
            summary.write("```\n")

    print(payload, end="")


if __name__ == "__main__":
    main()
