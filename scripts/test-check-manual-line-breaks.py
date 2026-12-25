"""Regression tests for the manual line break check."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).with_name("check-manual-line-breaks.py")


class ManualLineBreakTest(unittest.TestCase):
    def check(self, body, expected_lines):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.md"
            path.write_text("---\ntitle: Test\n---\n" + body, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(CHECKER), str(path)],
                capture_output=True, text=True,
            )
        self.assertEqual(result.returncode, int(bool(expected_lines)), result.stderr)
        self.assertEqual(
            [line for line in result.stdout.splitlines() if line.startswith("MANUAL")],
            [f"MANUAL LINE BREAKS: L{number}" for number in expected_lines],
        )

    def test_comment_separates_paragraphs(self):
        self.check("Before\n  <!--\nfirst\nsecond\n  -->\nAfter\n", [])

    def test_comment_contents_do_not_toggle_fences(self):
        self.check("<!-- start\n```\nend -->\nFirst\nSecond\n", [8])

    def test_single_line_comment(self):
        self.check("<!-- note -->\nFirst\nSecond\n", [6])

    def test_literal_comment_opener_in_code(self):
        self.check("```html\n<!--\n```\n\nFirst\nSecond\n", [9])


if __name__ == "__main__":
    unittest.main()
