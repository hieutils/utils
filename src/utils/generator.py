"""Write a bundled lab program to a text file in the current directory."""

from importlib import resources
from pathlib import Path

PROGRAMS = {
    1: "Minimax game search (tictactoe.py)",
    2: "Minimax with Alpha-Beta pruning (alpha_beta.py)",
    3: "Hill climbing optimization (hill_climbing.py)",
    4: "K-Nearest Neighbours (knn.py)",
    5: "K-Means clustering (kmeans.py)",
    6: "Logistic Regression (logistic_regression.py)",
    7: "Gaussian Naive Bayes (naive_bayes.py)",
    8: "8-puzzle using A* search (eight_puzzle.py)",
}


def run(number, overwrite=False):
    """Write program ``number`` (1-8) to ``<number>.txt`` in the current directory.

    An existing file is left untouched unless ``overwrite=True``.
    Returns the path of the written file, or ``None`` if nothing was written.
    """
    if isinstance(number, bool) or not isinstance(number, int) or number not in PROGRAMS:
        print(f"Invalid program number: {number!r}. Choose an integer from 1 to 8.")
        return None

    name = f"{number}.txt"
    try:
        source = resources.files("utils.programs").joinpath(name).read_text(encoding="utf-8")
    except (FileNotFoundError, ModuleNotFoundError, OSError) as exc:
        print(f"Program {number} is missing from the installed package ({exc}). Reinstall the package.")
        return None

    target = Path.cwd() / name
    if target.exists() and not overwrite:
        print(f"{name} already exists. Use utils.run({number}, overwrite=True) to replace it.")
        return None

    try:
        # newline="" keeps the bundled line endings byte-for-byte on every OS.
        with open(target, "w", encoding="utf-8", newline="") as fh:
            fh.write(source)
    except OSError as exc:
        print(f"Could not write {name}: {exc}")
        return None

    print(f"Program {number} generated successfully: {name}")
    return target


def list_programs():
    """Print the program number mapping."""
    for number, title in PROGRAMS.items():
        print(f"{number}: {title}")
