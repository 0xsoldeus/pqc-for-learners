from __future__ import annotations

import ast
import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "01-foundations" / "02-lwe-math.ipynb"
HELPER = ROOT / "01-foundations" / "lwe_utils.py"


def test_lwe_helper_exports_match_notebook_imports():
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    imported: set[str] = set()
    for cell in notebook["cells"]:
        if cell["cell_type"] != "code":
            continue
        source = "".join(cell["source"])
        for node in ast.walk(ast.parse(source)):
            if isinstance(node, ast.ImportFrom) and node.module == "lwe_utils":
                imported.update(alias.name for alias in node.names)

    expected = {"centered_mod", "generate_lwe_samples"}
    assert imported == expected

    spec = importlib.util.spec_from_file_location("lwe_utils", HELPER)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert all(callable(getattr(module, name, None)) for name in imported)
