import io
import os
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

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


class TerminalOutput(io.StringIO):
    def isatty(self) -> bool:
        return True


class ColourTest(unittest.TestCase):
    COUNTS = "      1       3       6"

    def run_main(self, out: io.StringIO, no_colour: str | None = None) -> tuple[str, Path]:
        """Run main on a small file and return its output and the file's path."""
        with tempfile.TemporaryDirectory() as folder, patch.dict(os.environ):
            os.environ.pop("NO_COLOR", None)
            if no_colour is not None:
                os.environ["NO_COLOR"] = no_colour
            path = Path(folder) / "notes.txt"
            path.write_text("a b c\n", encoding="utf-8")
            with redirect_stdout(out):
                main([str(path)])
        return out.getvalue(), path

    def test_no_escape_codes_when_not_a_terminal(self):
        output, path = self.run_main(io.StringIO())
        self.assertNotIn("\x1b", output)
        self.assertEqual(output, f"{self.COUNTS} {path}\n")

    def test_colours_only_the_counts_on_a_terminal(self):
        output, path = self.run_main(TerminalOutput())
        self.assertEqual(output, f"\x1b[36m{self.COUNTS}\x1b[0m {path}\n")

    def test_no_color_turns_colour_off_on_a_terminal(self):
        output, path = self.run_main(TerminalOutput(), no_colour="1")
        self.assertEqual(output, f"{self.COUNTS} {path}\n")

    def test_empty_no_color_keeps_colour_on_a_terminal(self):
        output, _ = self.run_main(TerminalOutput(), no_colour="")
        self.assertIn("\x1b[36m", output)


if __name__ == "__main__":
    unittest.main()
