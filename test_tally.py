import io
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

    def test_counts_add_up_per_column(self):
        self.assertEqual(
            Counts(lines=1, words=2, chars=3) + Counts(lines=4, words=5, chars=6),
            Counts(lines=5, words=7, chars=9),
        )


class MainTest(unittest.TestCase):
    def test_prints_one_file_without_a_total_row(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "notes.txt"
            path.write_text("a b c\n", encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                main([str(path)])
        self.assertEqual(out.getvalue().split(), ["1", "3", "6", str(path)])

    def test_ends_several_files_with_an_aligned_total_row(self):
        with tempfile.TemporaryDirectory() as folder:
            first = Path(folder) / "first.txt"
            first.write_text("a b c\n", encoding="utf-8")
            second = Path(folder) / "second.txt"
            second.write_text("d\ne\n", encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                main([str(first), str(second)])
        self.assertEqual(
            out.getvalue().splitlines(),
            [
                f"      1       3       6 {first}",
                f"      2       2       4 {second}",
                "      3       5      10 total",
            ],
        )


if __name__ == "__main__":
    unittest.main()
