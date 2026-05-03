import argparse
import json
import subprocess
import sys
from pathlib import Path


EXPECTED_INTERPRETER = Path(r"C:\Users\ardik\.conda\envs\deeplearning\python.exe").resolve()
REPO_ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = REPO_ROOT / "notebooks"
README_PATH = REPO_ROOT / "README.md"

PHASE1_FILES = [
    "01-introduction.ipynb",
    "02-vectors-part-1.ipynb",
    "03-vectors-part-2.ipynb",
    "04-vector-applications.ipynb",
    "05-matrices-part-1.ipynb",
    "06-matrices-part-2.ipynb",
    "07-matrix-applications.ipynb",
    "08-matrix-inverse.ipynb",
]

PHASE2_FILES = [
    "09-orthogonal-matrices-and-qr-decomposition.ipynb",
    "10-row-reduction-and-lu-decomposition.ipynb",
    "11-general-linear-models-and-least-squares.ipynb",
    "12-least-squares-applications.ipynb",
    "13-eigendecomposition.ipynb",
    "14-singular-value-decomposition.ipynb",
    "15-eigendecomposition-and-svd-applications.ipynb",
    "16-python-tutorial.ipynb",
]

THEORY_ONLY_FILES = {
    "01-introduction.ipynb",
    "16-python-tutorial.ipynb",
}


def validate_interpreter():
    current = Path(sys.executable).resolve()
    print(f"Interpreter: {current}")
    if current != EXPECTED_INTERPRETER:
        raise SystemExit(
            "This verification script must be run with the deeplearning interpreter:\n"
            f"{EXPECTED_INTERPRETER}"
        )


def validate_imports():
    required = [
        "numpy",
        "matplotlib",
        "matplotlib_inline",
        "scipy",
        "sympy",
        "statsmodels",
        "seaborn",
        "sklearn",
        "plotly",
        "skimage",
        "pandas",
        "openpyxl",
        "PIL",
        "requests",
        "nbformat",
        "nbclient",
    ]
    missing = []
    for module_name in required:
        try:
            __import__(module_name)
        except Exception:
            missing.append(module_name)
    if missing:
        raise SystemExit(f"Missing required modules: {', '.join(missing)}")
    print("Imports: OK")


def validate_notebook_structure(path):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = notebook.get("cells", [])
    markdown_count = sum(1 for cell in cells if cell.get("cell_type") == "markdown")
    code_count = sum(1 for cell in cells if cell.get("cell_type") == "code")
    joined = "\n".join("".join(cell.get("source", [])) for cell in cells)

    if markdown_count == 0:
        raise AssertionError(f"{path.name}: missing markdown cells")
    if path.name not in THEORY_ONLY_FILES and code_count == 0:
        raise AssertionError(f"{path.name}: expected reproduced code cells")
    if "Official source notebook" not in joined and path.name not in THEORY_ONLY_FILES:
        raise AssertionError(f"{path.name}: missing source attribution")
    if "Chapter Summary" not in joined:
        raise AssertionError(f"{path.name}: missing chapter summary section")
    if "What I Learned" not in joined:
        raise AssertionError(f"{path.name}: missing reflection section")
    print(f"Structure OK: {path.name}")


def validate_readme(file_names):
    if not README_PATH.exists():
        raise AssertionError("Missing README.md")

    readme = README_PATH.read_text(encoding="utf-8")

    required_strings = [
        "Practical Linear Algebra for Data Science",
        "mikexcohen/LinAlg4DataScience",
        "farrelrassya/PracticalLinearAlgebra",
        "Chapter Overview",
        "Running the Project",
    ]
    for item in required_strings:
        if item not in readme:
            raise AssertionError(f"README.md: missing required content: {item}")

    for name in file_names:
        if name not in readme:
            raise AssertionError(f"README.md: missing notebook reference: {name}")

    print("README OK")


def execute_notebook(path):
    command = [
        sys.executable,
        "-m",
        "jupyter",
        "nbconvert",
        "--to",
        "notebook",
        "--execute",
        "--inplace",
        "--ExecutePreprocessor.timeout=600",
        str(path),
    ]
    print(f"Executing: {path.name}")
    subprocess.run(command, cwd=REPO_ROOT, check=True)


def main():
    parser = argparse.ArgumentParser(description="Verify Practical Linear Algebra submission notebooks.")
    parser.add_argument("--phase", choices=["phase1", "phase2", "all"], default="all", help="Notebook subset to verify.")
    parser.add_argument("--execute", action="store_true", help="Execute notebooks in place after structural checks.")
    args = parser.parse_args()

    validate_interpreter()
    validate_imports()

    file_names = PHASE1_FILES if args.phase == "phase1" else PHASE2_FILES if args.phase == "phase2" else PHASE1_FILES + PHASE2_FILES
    validate_readme(file_names)
    paths = [NOTEBOOK_DIR / name for name in file_names]
    for path in paths:
        if not path.exists():
            raise SystemExit(f"Missing notebook: {path}")
        validate_notebook_structure(path)

    if args.execute:
        for path in paths:
            execute_notebook(path)

    print("Verification completed successfully.")


if __name__ == "__main__":
    main()
