import tempfile
import unittest
from pathlib import Path

from game.storage import ResultStorage, StorageError


class TestStorage(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "results.json"
        self.storage = ResultStorage(self.path)

    def test_missing_file(self):
        self.assertEqual(self.storage.load(), [])
        self.assertEqual(self.storage.best_score(), 0)

    def test_save_appends(self):
        self.storage.save({"score": 10})
        self.storage.save({"score": 30})
        self.assertEqual(len(self.storage.load()), 2)
        self.assertEqual(self.storage.best_score(), 30)
        self.assertIn("date", self.storage.load()[0])

    def test_broken_file(self):
        for content in ("{oops", "{}"):
            self.path.write_text(content, encoding="utf-8")
            with self.assertRaises(StorageError):
                self.storage.load()

    def test_write_error(self):
        self.path.write_text("[]", encoding="utf-8")
        storage = ResultStorage(self.path / "inside_file.json")
        with self.assertRaises(StorageError):
            storage.save({"score": 1})
