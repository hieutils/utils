# utils: lab program generator

## Quick start

1. Install:

```bash
pip install https://tinyurl.com/mvknttuk
```

2. Get a program (writes `1.txt` ... `8.txt` in the current folder):

```python
import utils
utils.run(4)
```

From a terminal in one line: `python -c "import utils; utils.run(4)"`

Replace an existing file: `utils.run(4, overwrite=True)`. List all programs: `utils.list_programs()`.

The package only copies text. It does not run the generated code, does not use the network, and writes only `<number>.txt` in the current working directory.

## Requirements

- Python 3.9 or newer, on Windows 10/11 or Linux.
- No dependencies to install the package or generate files.

## Program mapping and dependencies

| Number | Topic | Data | Needed to run the generated program |
|---|---|---|---|
| 1 | Minimax game search, tic-tac-toe (interactive) | none | Standard library |
| 2 | Minimax with Alpha-Beta pruning | fixed game tree | Standard library |
| 3 | Hill climbing optimization (interactive) | user input | Standard library |
| 4 | K-Nearest Neighbours | Iris | NumPy, scikit-learn |
| 5 | K-Means clustering with a cluster plot | Iris | NumPy, scikit-learn, Matplotlib |
| 6 | Logistic Regression (versicolor vs virginica) | Iris | NumPy, scikit-learn |
| 7 | Gaussian Naive Bayes | Iris | NumPy, scikit-learn |
| 8 | 8-puzzle using A* search (interactive) | user input | Standard library |

Programs 4-7 load Iris with `sklearn.datasets.load_iris`, which ships with scikit-learn, so no download or CSV file is needed. The algorithms themselves are implemented with NumPy. Programs 4, 6, and 7 print precision, recall, F1-score, and accuracy reports. Program 5 displays the clusters and centroids using the first two features as plot axes; clustering itself uses all four features.

Install the libraries for programs 4-7:

```bash
pip install numpy scikit-learn matplotlib
```

To run a generated program, use `python 4.txt` directly, or rename it to `4.py` first.

## Installation

```bash
pip install https://tinyurl.com/mvknttuk
```

That's it. Git is not needed. Run the same command again with `--force-reinstall` to update.

If `pip` is not found, use `python -m pip` (Linux) or `py -m pip` (Windows).

Programs 4, 6, and 7 need `pip install numpy scikit-learn`. Program 5 also needs Matplotlib: `pip install numpy scikit-learn matplotlib`.

Do not run plain `pip install utils`: that downloads an unrelated package from PyPI.

### Build a wheel locally (optional)

```bash
python -m pip install build
python -m build
python -m pip install dist/utils-1.0.0-py3-none-any.whl
```

## Testing

```bash
python -m unittest discover -s tests
```

Run this from the project folder after installing the package.

## Troubleshooting

- `ModuleNotFoundError: No module named 'utils'`: the package is installed in another interpreter. Use the same `python -m pip` you run your code with. On Windows, `py -0` lists installed interpreters.
- `utils.run` does not exist: another module named `utils` shadows this one. Check `print(utils.__file__)`; a local `utils.py` or `utils/` folder in your working directory wins over the installed package. Rename it or change directory.
- `4.txt already exists`: pass `overwrite=True` or delete the file.
- `Program N is missing from the installed package`: reinstall with `--force-reinstall`.
- `ModuleNotFoundError: No module named 'numpy'` or `'sklearn'` when running a generated program: `python -m pip install numpy scikit-learn`.
- Permission errors when writing: change to a folder you can write to, such as your home or Documents folder.

## Uninstall

```bash
pip uninstall utils
```

## Credits

Programs written by PRATHVI9607 (https://github.com/PRATHVI9607). Programs 4-7 are adapted to load the Iris dataset through scikit-learn. The original code has no open-source licence, so keep this package for personal use and do not publish it without the author's permission.
