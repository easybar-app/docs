"""Exercise cleanup in a disposable documentation checkout."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class CleanTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.parent = Path(temporary.name)
        self.root = self.parent / "docs"
        self.script = self.root / "scripts/maintenance/clean.py"
        self.script.parent.mkdir(parents=True)
        shutil.copyfile(Path(__file__).resolve().parents[1] / "scripts/maintenance/clean.py", self.script)

    def test_preserves_caller_and_tracked_reference(self):
        reference = self.root / "content/products/easybar/configuration/reference.md"
        reference.parent.mkdir(parents=True)
        reference.touch()
        (self.parent / ".build").mkdir()
        (self.root / ".build").mkdir()

        subprocess.run([sys.executable, self.script], cwd=self.parent, check=True)

        self.assertTrue(reference.exists())
        self.assertTrue((self.parent / ".build").exists())
        self.assertFalse((self.root / ".build").exists())

    def test_rejects_linked_parent_before_cleanup(self):
        (self.root / "content").symlink_to(self.parent, target_is_directory=True)
        (self.root / ".site").mkdir()
        result = subprocess.run([sys.executable, self.script], cwd=self.root, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn(b"directory symlink", result.stderr)
        self.assertTrue((self.root / ".site").is_dir())
