"""Execute each portfolio notebook in a fresh Python process and IPython kernel."""

from pathlib import Path
import argparse
import os
import subprocess
import sys

import nbformat
from IPython.utils.capture import capture_output
from ipykernel.inprocess.manager import InProcessKernelManager


ROOT = Path(__file__).resolve().parents[1]


def execute_notebook(notebook_path):
    os.chdir(ROOT)
    notebook = nbformat.read(notebook_path, as_version=4)
    manager = InProcessKernelManager()
    manager.start_kernel()
    execution_count = 0
    try:
        for cell in notebook.cells:
            if cell.cell_type != "code":
                continue
            execution_count += 1
            with capture_output() as captured:
                result = manager.kernel.shell.run_cell(cell.source, store_history=True)
            error = result.error_before_exec or result.error_in_exec
            if error:
                raise RuntimeError(
                    f"{notebook_path.name}, code cell {execution_count} failed.\n{captured.stdout}\n{captured.stderr}"
                ) from error
            cell.execution_count = execution_count
            cell.outputs = []
            if captured.stdout:
                cell.outputs.append(nbformat.v4.new_output("stream", name="stdout", text=captured.stdout))
            if captured.stderr:
                cell.outputs.append(nbformat.v4.new_output("stream", name="stderr", text=captured.stderr))
            for output in captured.outputs:
                cell.outputs.append(nbformat.v4.new_output(
                    "display_data", data=output.data, metadata=output.metadata,
                ))
        nbformat.validate(notebook)
        nbformat.write(notebook, notebook_path)
    finally:
        manager.shutdown_kernel()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--notebook", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.notebook:
        execute_notebook(args.notebook.resolve())
        return
    notebook_paths = sorted((ROOT / "notebooks").glob("*.ipynb"))
    if len(notebook_paths) != 3:
        raise FileNotFoundError("Expected the three portfolio notebooks in notebooks/.")
    for notebook_path in notebook_paths:
        print(f"Executing {notebook_path.name}", flush=True)
        subprocess.run(
            [sys.executable, "-Xfrozen_modules=off", str(Path(__file__).resolve()),
             "--notebook", str(notebook_path)],
            check=True,
            cwd=ROOT,
        )
        print(f"Completed {notebook_path.name}", flush=True)


if __name__ == "__main__":
    main()
