from __future__ import annotations

import os
from pathlib import Path

import nbformat
import pytest
from nbclient import NotebookClient


ROOT = Path(__file__).resolve().parents[1]
EXECUTED_DIR = Path(os.environ.get("PQC_EXECUTED_NOTEBOOKS_DIR", ROOT / "executed-notebooks"))
NOTEBOOKS = sorted(
    path for path in ROOT.rglob("*.ipynb")
    if ".ipynb_checkpoints" not in path.parts
    and not path.is_relative_to(ROOT / "executed-notebooks")
    and not path.is_relative_to(EXECUTED_DIR.resolve())
)


@pytest.mark.parametrize(
    "notebook_path",
    NOTEBOOKS,
    ids=lambda path: str(path.relative_to(ROOT)),
)
def test_notebook_executes(notebook_path: Path):
    notebook = nbformat.read(notebook_path, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=600,
        kernel_name="python3",
        allow_errors=False,
        resources={"metadata": {"path": str(notebook_path.parent)}},
    )
    client.execute()

    errors = [
        (cell_index, output)
        for cell_index, cell in enumerate(notebook.cells)
        if cell.cell_type == "code"
        for output in cell.get("outputs", [])
        if output.output_type == "error"
    ]
    assert not errors, f"Notebook errors: {errors}"

    # Persist the executed notebook (including outputs) as CI evidence.
    relative = notebook_path.relative_to(ROOT)
    executed_path = EXECUTED_DIR / relative
    executed_path.parent.mkdir(parents=True, exist_ok=True)
    nbformat.write(notebook, executed_path)
