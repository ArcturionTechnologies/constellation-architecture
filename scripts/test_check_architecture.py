"""Validate the read-only architecture checker with synthetic temporary copies."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1]


class ArchitectureCheckerTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shutil.copytree(SOURCE / 'sample-agent', self.root / 'sample-agent', symlinks=True)
        (self.root / 'scripts').mkdir()
        shutil.copy2(SOURCE / 'scripts/check_architecture.py', self.root / 'scripts/check_architecture.py')

    def run_checker(self, expected):
        result = subprocess.run([sys.executable, str(self.root / 'scripts/check_architecture.py')],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, expected, result.stderr)
        return result

    def test_clean_check_does_not_rewrite_pointer(self):
        pointer = self.root / 'sample-agent/AGENTS.md'
        before = pointer.stat()
        self.run_checker(0)
        after = pointer.stat()
        self.assertEqual((before.st_ino, before.st_mtime_ns), (after.st_ino, after.st_mtime_ns))

    def test_missing_folder_is_reported(self):
        shutil.rmtree(self.root / 'sample-agent/000 🤖 Aster/Photo')
        self.assertIn('missing inner folder', self.run_checker(1).stderr)

    def test_missing_domain_lifecycle_shelf_is_reported(self):
        shutil.rmtree(self.root / 'sample-agent/03 🕸️ Orchestration & Dispatch/Projects/Active')
        self.assertIn('missing domain shelf', self.run_checker(1).stderr)

    def test_external_symlink_and_broken_markdown_are_reported(self):
        outside = self.root / 'outside.txt'
        outside.write_text('outside fixture')
        link = self.root / 'sample-agent/escape'
        link.symlink_to(outside)
        self.assertIn('escaping symlink', self.run_checker(1).stderr)
        link.unlink()
        readme = self.root / 'sample-agent/README.md'
        readme.write_text(readme.read_text() + '\n[broken](missing-fixture.md)\n')
        self.assertIn('broken or escaping Markdown link', self.run_checker(1).stderr)

if __name__ == '__main__':
    unittest.main()
