import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from tally import Counts, count, main


class CountTest(unittest.TestCase):
    def test_counts_lines_words_and_chars(self):
        self.assertEqual(count("one two\nthree\n"), Counts(lines=2, words=3, chars=14))

    def test_empty_text_counts_nothing(self):
        self.assertEqual(count(""), Counts(lines=0, words=0, chars=0))


class MainTest(unittest.TestCase):
    def test_prints_one_row_per_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "notes.txt"
            path.write_text("a b c\n", encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                main([str(path)])
        self.assertEqual(out.getvalue().split(), ["1", "3", "6", str(path)])

    def test_json_prints_one_object_per_file(self):
        with tempfile.TemporaryDirectory() as folder:
            first = Path(folder) / "first.txt"
            second = Path(folder) / "second.txt"
            first.write_text("a b c\n", encoding="utf-8")
            second.write_text("one\ntwo\n", encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                main(["--json", str(first), str(second)])
        self.assertEqual(
            [json.loads(line) for line in out.getvalue().splitlines()],
            [
                {"file": str(first), "lines": 1, "words": 3, "chars": 6},
                {"file": str(second), "lines": 2, "words": 2, "chars": 8},
            ],
        )

    def test_json_for_one_file_is_a_single_json_document(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "notes.txt"
            path.write_text("a b c\n", encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                main(["--json", str(path)])
        self.assertEqual(
            json.loads(out.getvalue()),
            {"file": str(path), "lines": 1, "words": 3, "chars": 6},
        )


if __name__ == "__main__":
    unittest.main()
