import ast
import heapq
import importlib.util
import math
import os
import re
import subprocess
import sys
from pathlib import Path
import unittest


PROGRAMS = Path(__file__).parents[1] / 'src' / 'utils' / 'programs'

HAS_LIBS = all(
    importlib.util.find_spec(name) for name in ('numpy', 'sklearn', 'matplotlib')
)


def run_script(number, env):
    result = subprocess.run(
        [sys.executable, str(PROGRAMS / f'{number}.txt')],
        capture_output=True, text=True, env=env, timeout=120,
    )
    if result.returncode != 0:
        raise AssertionError(result.stderr)
    return result.stdout


def load_definitions(number, function_names, constants=(), namespace=None):
    path = PROGRAMS / f'{number}.txt'
    tree = ast.parse(path.read_text(encoding='utf-8'))
    selected = []
    for node in tree.body:
        if isinstance(node, ast.FunctionDef) and node.name in function_names:
            selected.append(node)
        elif isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id in constants
            for target in node.targets
        ):
            selected.append(node)
    result = dict(namespace or {})
    exec(compile(ast.Module(body=selected, type_ignores=[]), str(path), 'exec'), result)
    return result


class AlgorithmTests(unittest.TestCase):
    def test_tictactoe_uses_depth_first_minimax(self):
        code = load_definitions(1, {'winner', 'minimax'}, {'WINS'})
        board = [' '] * 9
        self.assertEqual(code['minimax'](board, 0, True)[0], 0)
        board = list('XX OO    ')
        score, move = code['minimax'](board, 0, True)
        self.assertEqual((score, move), (9, 2))
        self.assertEqual(board, list('XX OO    '))

    def test_alpha_beta_returns_minimax_value(self):
        code = load_definitions(2, {'alpha_beta'}, {'leaves'}, {'math': math})
        self.assertEqual(code['alpha_beta'](1, 3, -math.inf, math.inf, True), 5)

    def test_hill_climb_reaches_local_maximum(self):
        code = load_definitions(3, {'hill_climbing'})
        x, value = code['hill_climbing'](lambda x: -(x - 2) ** 2, 0, 1, 10)
        self.assertEqual((x, value), (2, 0))

    @unittest.skipIf(not HAS_LIBS, 'NumPy, scikit-learn and Matplotlib are optional')
    def test_iris_programs_run_and_are_accurate(self):
        env = dict(os.environ, MPLBACKEND='Agg')
        for number in (4, 6, 7):
            with self.subTest(program=number):
                out = run_script(number, env)
                accuracy = float(re.search(r'Accuracy:\s*([0-9.]+)', out).group(1))
                self.assertGreaterEqual(accuracy, 0.8)
        out = run_script(5, env)
        self.assertIn('Centroids:', out)
        self.assertIn('Cluster of each flower:', out)

    def test_astar_solves_nearby_board_and_rejects_unsolvable_board(self):
        code = load_definitions(
            8,
            {'heuristic', 'get_moves', 'solvable', 'a_star'},
            {'goal'},
            {'heapq': heapq},
        )
        path = code['a_star']((1, 2, 3, 4, 5, 6, 7, 0, 8))
        self.assertEqual(len(path) - 1, 1)
        self.assertEqual(path[-1], (1, 2, 3, 4, 5, 6, 7, 8, 0))
        self.assertTrue(code['solvable']((1, 2, 3, 4, 5, 6, 7, 8, 0)))
        self.assertFalse(code['solvable']((2, 1, 3, 4, 5, 6, 7, 8, 0)))


if __name__ == '__main__':
    unittest.main()