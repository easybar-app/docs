"""Verify package documentation only reads package-local files."""

from pathlib import Path
import tempfile
import unittest

from scripts.generate.widget_docs import load_package


class ReadmeTests(unittest.TestCase):
    def test_rejects_parent_readme(self):
        with tempfile.TemporaryDirectory() as directory:
            package = Path(directory) / "demo"
            package.mkdir()
            (package / "package.toml").write_text(
                'manifest_version = 2\nname = "demo"\nreadme = "../README.md"\n[repository]\n',
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "unsafe README path"):
                load_package(package)
