import ast
import heapq
import math
from collections import Counter
from pathlib import Path
import unittest


PROGRAMS = Path(__file__).parents[1] / 'src' / 'utils' / 'programs'

try:
    import numpy as np
except ImportError:
    np = None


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
        code = load_definitions(3, {'hill_climb'})
        x, value, _ = code['hill_climb'](lambda x: -(x - 2) ** 2, 0, 1, 10)
        self.assertEqual((x, value), (2, 0))

    @unittest.skipIf(np is None, 'NumPy is an optional dependency')
    def test_knn_classifies_and_validates_k(self):
        code = load_definitions(4, {'knn_predict'}, namespace={'Counter': Counter, 'np': np})
        X = np.array([[0], [1], [2], [3]])
        y = np.array([0, 0, 1, 1])
        self.assertEqual(code['knn_predict'](X, y, np.array([[0.2], [2.8]]), 3).tolist(), [0, 1])
        with self.assertRaises(ValueError):
            code['knn_predict'](X, y, X[:1], 0)

    @unittest.skipIf(np is None, 'NumPy is an optional dependency')
    def test_kmeans_handles_identical_points_and_returns_consistent_labels(self):
        code = load_definitions(5, {'kmeans'}, namespace={'np': np})
        X = np.ones((4, 2))
        centroids, labels = code['kmeans'](X, 2)
        expected = np.linalg.norm(X[:, None] - centroids, axis=2).argmin(axis=1)
        self.assertTrue(np.array_equal(labels, expected))
        self.assertTrue(np.array_equal(centroids, np.ones((2, 2))))

    @unittest.skipIf(np is None, 'NumPy is an optional dependency')
    def test_logistic_regression_learns_separable_data(self):
        code = load_definitions(6, {'train', 'predict'}, namespace={'np': np})
        X = np.array([[-2.0], [-1.0], [1.0], [2.0]])
        y = np.array([0, 0, 1, 1])
        weights, bias = code['train'](X, y, lr=0.2, iters=1000)
        self.assertTrue(np.array_equal(code['predict'](X, weights, bias), y))

    @unittest.skipIf(np is None, 'NumPy is an optional dependency')
    def test_gaussian_naive_bayes_classifies_separable_data(self):
        code = load_definitions(7, {'train', 'predict'}, namespace={'np': np})
        X = np.array([[-2.0], [-1.0], [1.0], [2.0]])
        y = np.array([0, 0, 1, 1])
        self.assertTrue(np.array_equal(code['predict'](X, code['train'](X, y)), y))

    def test_astar_solves_nearby_board_and_rejects_unsolvable_board(self):
        code = load_definitions(
            8,
            {'manhattan', 'neighbours', 'solvable', 'a_star'},
            {'GOAL'},
            {'heapq': heapq},
        )
        self.assertEqual(code['a_star']((1, 2, 3, 4, 5, 6, 7, 0, 8)), 1)
        self.assertTrue(code['solvable']((1, 2, 3, 4, 5, 6, 7, 8, 0)))
        self.assertFalse(code['solvable']((2, 1, 3, 4, 5, 6, 7, 8, 0)))


if __name__ == '__main__':
    unittest.main()