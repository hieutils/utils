"""Run with: python -m unittest discover -s tests (after installing the package)."""

import os
import tempfile
import unittest
from importlib import resources
from pathlib import Path

import utils


class RunTests(unittest.TestCase):
    def setUp(self):
        self._old = os.getcwd()
        self._tmp = tempfile.TemporaryDirectory()
        os.chdir(self._tmp.name)

    def tearDown(self):
        os.chdir(self._old)
        self._tmp.cleanup()

    def test_all_programs_match_bundled_source(self):
        for n in range(1, 9):
            path = utils.run(n)
            self.assertEqual(path, Path.cwd() / f"{n}.txt")
            bundled = resources.files("utils.programs").joinpath(f"{n}.txt").read_bytes()
            self.assertEqual(path.read_bytes(), bundled)
            compile(path.read_text(encoding="utf-8"), f"{n}.txt", "exec")

    def test_invalid_numbers(self):
        for bad in (0, 9, -1, "4", 4.0, None, True):
            self.assertIsNone(utils.run(bad))
        self.assertEqual(os.listdir("."), [])

    def test_existing_file_not_overwritten(self):
        Path("4.txt").write_text("mine", encoding="utf-8")
        self.assertIsNone(utils.run(4))
        self.assertEqual(Path("4.txt").read_text(encoding="utf-8"), "mine")
        self.assertIsNotNone(utils.run(4, overwrite=True))
        self.assertIn("load_iris", Path("4.txt").read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
