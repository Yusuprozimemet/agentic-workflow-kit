"""tooling/gates/check-links.py, which CI runs on each Markdown file a pull request changes.

    python tooling/tests/gates/test_check_links.py
"""
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[2] / "gates" / "check-links.py"
SPEC = importlib.util.spec_from_file_location("check_links", SCRIPT)
check_links = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(check_links)


class CheckLinksTest(unittest.TestCase):
    def check(self, text):
        """(how many relative links, the targets of the broken ones)."""
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / "page.md"
            page.write_bytes(text.encode("utf-8"))
            total, broken = check_links.check(page)
        return total, [line.rsplit(": ", 1)[1] for line in broken]

    def test_a_missing_file_is_broken_and_a_url_an_anchor_and_a_file_there_are_not(self):
        self.assertEqual(self.check("[a](page.md#x) [b](gone.md) [c](https://example.test/x) [d](#here)\n"), (2, ["gone.md"]))

    def test_a_placeholder_not_filled_in_yet_is_no_link(self):
        # CLAUDE.md ships two: a copy's first change to it would fail. setup-check.py names what is left to fill.
        self.assertEqual(self.check("[page](<!-- PROJECT: GitHub Pages URL -->) [b](gone.md)\n"), (1, ["gone.md"]))


if __name__ == "__main__":
    unittest.main()
