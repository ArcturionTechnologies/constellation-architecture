"""Exercise the example renderer using only invented temporary workspaces."""
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest

GENERATOR = Path(__file__).with_name('render_entrypoints.py').resolve()
FILES = ('AGENTS.md', 'CLAUDE.md', 'HERMES.md', 'GEMINI.md', 'ANTIGRAVITY.md')


class RendererTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / 'Boot').mkdir()
        (self.root / 'Boot' / 'home.md').write_text('Fictional boot.\n')
        self.manifest = self.root / 'entrypoints.json'
        self.data = {'schema': 1, 'kind': 'example-agent', 'agent': 'Example', 'boot': 'Boot/home.md'}
        self.save()

    def save(self):
        self.manifest.write_text(json.dumps(self.data), encoding='utf-8')

    def run_tool(self, mode, expected):
        result = subprocess.run([sys.executable, str(GENERATOR), '--root', str(self.root), mode],
                                capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, expected, result.stderr)
        return result

    def test_drift_detected_and_regenerated_with_sibling_parity(self):
        self.run_tool('--write', 0)
        first = (self.root / FILES[0]).read_text()
        (self.root / FILES[0]).write_text(first + 'drift\n')
        self.run_tool('--check', 1)
        self.run_tool('--write', 0)
        self.run_tool('--check', 0)
        bodies = [(self.root / name).read_bytes().split(b'\n', 1)[1] for name in FILES]
        self.assertTrue(all(body == bodies[0] for body in bodies))

    def test_unchanged_write_preserves_inode_mtime_and_mode(self):
        self.run_tool('--write', 0)
        path = self.root / FILES[0]
        path.chmod(0o640)
        before = path.stat()
        self.run_tool('--write', 0)
        after = path.stat()
        self.assertEqual((before.st_ino, before.st_mtime_ns, stat.S_IMODE(before.st_mode)),
                         (after.st_ino, after.st_mtime_ns, stat.S_IMODE(after.st_mode)))
        self.data['agent'] = 'Another Example'
        self.save()
        self.run_tool('--write', 0)
        self.assertEqual(stat.S_IMODE(path.stat().st_mode), 0o640)

    def test_fresh_file_respects_umask(self):
        if os.name != 'posix': self.skipTest('POSIX permission test')
        def restrict(): os.umask(0o027)
        result = subprocess.run([sys.executable, str(GENERATOR), '--root', str(self.root), '--write'],
                                capture_output=True, text=True, preexec_fn=restrict, timeout=10)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(stat.S_IMODE((self.root / FILES[0]).stat().st_mode), 0o640)

    def test_handwritten_phrase_does_not_authorize_overwrite(self):
        path = self.root / FILES[0]
        original = 'Handwritten rule: never replace with machine-generated policies.\n'
        path.write_text(original)
        self.run_tool('--write', 2)
        self.assertEqual(path.read_text(), original)
        self.assertFalse((self.root / FILES[1]).exists())

    def test_only_matching_legacy_hash_permits_migration(self):
        path = self.root / FILES[0]
        path.write_text('Synthetic legacy text\n')
        self.data['legacy_sha256'] = {FILES[0]: hashlib.sha256(path.read_bytes()).hexdigest()}
        self.save()
        self.run_tool('--write', 0)
        self.run_tool('--check', 0)
        path.write_text('Different handwritten content\n')
        self.run_tool('--write', 2)
        self.assertEqual(path.read_text(), 'Different handwritten content\n')

    def test_traversal_and_external_boot_symlink_are_rejected(self):
        self.data['boot'] = '../outside.md'
        self.save()
        self.run_tool('--write', 2)
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / 'home.md'
            target.write_text('outside')
            (self.root / 'Boot' / 'outside.md').symlink_to(target)
            self.data['boot'] = 'Boot/outside.md'
            self.save()
            self.run_tool('--check', 2)
            self.assertEqual(target.read_text(), 'outside')

    def test_symlink_output_refused_without_changing_target(self):
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / 'human.md'
            target.write_text('keep')
            (self.root / FILES[0]).symlink_to(target)
            self.run_tool('--write', 2)
            self.run_tool('--check', 2)
            self.assertEqual(target.read_text(), 'keep')

    def test_boot_cannot_be_managed_output_or_alias(self):
        self.run_tool('--write', 0)
        for boot in (FILES[0], 'Boot/pointer.md'):
            if boot != FILES[0]: (self.root / boot).symlink_to(self.root / FILES[0])
            self.data['boot'] = boot
            self.save()
            self.run_tool('--check', 2)
            self.run_tool('--write', 2)
        if hasattr(os, 'link'):
            os.link(self.root / FILES[0], self.root / 'Boot/hardlink.md')
            self.data['boot'] = 'Boot/hardlink.md'
            self.save()
            self.run_tool('--write', 2)


if __name__ == '__main__':
    unittest.main()
