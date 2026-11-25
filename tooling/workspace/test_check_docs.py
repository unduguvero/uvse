from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_docs import validate_links


class DocumentationLinkTests(unittest.TestCase):
    def test_valid_relative_and_external_links_pass(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "docs").mkdir()
            (root / "README.md").write_text("[Guide](docs/guide.md)\n")
            (root / "docs" / "guide.md").write_text(
                "[Home](../README.md) [External](https://example.test/docs)\n"
            )

            self.assertEqual(validate_links(root), [])

    def test_missing_local_link_reports_file_and_line_without_stopping_scan(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "docs").mkdir()
            (root / "README.md").write_text("# Home\n\n[Missing](docs/nope.md)\n")
            (root / "docs" / "guide.md").write_text("[Also missing](not-here.md)\n")

            issues = validate_links(root)

            self.assertEqual(len(issues), 2)
            self.assertIn("README.md:3", issues[0])
            self.assertIn("docs/guide.md:1", issues[1])

    def test_links_in_fenced_and_inline_code_are_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            (root / "README.md").write_text(
                "`[inline](missing-inline.md)`\n\n"
                "```md\n[example](missing-fenced.md)\n```\n"
            )

            self.assertEqual(validate_links(root), [])


if __name__ == "__main__":
    unittest.main()
