#!/usr/bin/env bash
set -euo pipefail
python - <<'PY'
import json
from pathlib import Path
report = json.loads(Path("artifacts/mechanisms.json").read_text())
resolved = report["resolved_required"]
required = ("ml-kem-768", "ml-dsa-65", "slh-dsa")
missing = [name for name in required if not resolved.get(name)]
for name in required:
    print(f"{name}: {resolved.get(name, [])}")
if missing:
    raise SystemExit("Required native mechanisms missing: " + ", ".join(missing))
PY
