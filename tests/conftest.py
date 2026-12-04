from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOLUTIONS = ROOT / "solutions"


def _load(name: str, relative_path: str):
    path = SOLUTIONS / relative_path
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"Could not load module: {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


# Make the teaching modules importable without turning each solutions folder
# into a separately published Python package.
timing = _load("timing_analysis_solution", "01-timing-analysis/timing_analysis.py")
hybrid = _load("hybrid_kex_solution", "02-hybrid-key-exchange/hybrid_kex.py")
signature = _load("signature_envelope_solution", "03-signature-verifier/signature_envelope.py")

sys.modules["solutions_01_timing"] = type(sys)("solutions_01_timing")
sys.modules["solutions_01_timing"].load_timing_module = lambda: timing
sys.modules["solutions_02_hybrid"] = type(sys)("solutions_02_hybrid")
sys.modules["solutions_02_hybrid"].hybrid_module = hybrid
sys.modules["solutions_03_signature"] = type(sys)("solutions_03_signature")
sys.modules["solutions_03_signature"].signature_module = signature
