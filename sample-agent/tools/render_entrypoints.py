#!/usr/bin/env python3
"""Generate or check the five example-agent boot pointers from a local manifest."""
import argparse
import hashlib
import json
import os
import re
import stat
from pathlib import Path
import sys
import tempfile
from urllib.parse import quote

FILES = ('AGENTS.md', 'CLAUDE.md', 'HERMES.md', 'GEMINI.md', 'ANTIGRAVITY.md')
MARKER = ('This file is machine-generated from `entrypoints.json` by '
          '`tools/render_entrypoints.py`; edit the manifest or boot source, then regenerate.')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', required=True, type=Path, help='explicit example-agent root')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--write', action='store_true')
    mode.add_argument('--check', action='store_true')
    args = parser.parse_args(argv)
    try:
        root = args.root.resolve(strict=True)
        manifest_path = root / 'entrypoints.json'
        if manifest_path.is_symlink(): raise ValueError('manifest must not be a symlink')
        data = json.loads(manifest_path.read_text(encoding='utf-8'))
        required = {'schema', 'kind', 'agent', 'boot'}
        if (not isinstance(data, dict) or not required <= set(data) or set(data) - required - {'legacy_sha256'}
                or type(data['schema']) is not int or data['schema'] != 1 or data['kind'] != 'example-agent'):
            raise ValueError('invalid example-agent manifest')
        legacy = data.get('legacy_sha256', {})
        if (not isinstance(legacy, dict) or set(legacy) - set(FILES)
                or any(not isinstance(v, str) or not re.fullmatch(r'[0-9a-f]{64}', v) for v in legacy.values())):
            raise ValueError('invalid legacy output hashes')
        if not isinstance(data['agent'], str) or not data['agent'].strip() or any(c in data['agent'] for c in '\r\n'):
            raise ValueError('agent name must be a non-empty single line')
        raw = data['boot']
        if not isinstance(raw, str) or not raw or '\\' in raw or any(x in ('', '.', '..') for x in raw.split('/')) or raw.startswith('/'):
            raise ValueError('boot must be a safe relative path')
        boot = (root / raw).resolve(strict=True)
        if not boot.is_relative_to(root) or not boot.is_file(): raise ValueError('boot must resolve inside example root')
        for name in FILES:
            managed = root / name
            if boot == managed.resolve() or (managed.exists() and os.path.samefile(boot, managed)):
                raise ValueError(f'boot must not be a managed output: {name}')
        link = quote(raw, safe='/')
        body = ('\n\n' + MARKER + '\n\n'
                f'Read the [boot manifest]({link}) first.\n\n'
                'This is an architecture example. External sends, payments, submissions, protected logins, '
                'and irreversible changes require explicit authorization.\n'
                'It does not install hooks, enforce policy, or activate an agent.\n')
        outputs = {name: f'# {name} → {data["agent"]} Boot' + body for name in FILES}
        for name in FILES:
            path = root / name
            if path.is_symlink(): raise ValueError(f'refusing symlink output: {name}')
            if path.exists() and not path.is_file(): raise ValueError(f'output is not a file: {name}')
            if args.write and path.exists():
                old = path.read_bytes()
                if (MARKER not in old.decode('utf-8').splitlines()
                        and hashlib.sha256(old).hexdigest() != legacy.get(name)):
                    raise ValueError(f'refusing to overwrite an unmanaged file: {name}')
        if args.check:
            bad = [name for name, expected in outputs.items() if not (root / name).is_file() or (root / name).read_bytes() != expected.encode('utf-8')]
            if bad:
                print('Drift or missing pointers: ' + ', '.join(bad), file=sys.stderr)
                return 1
            print('All five pointers match the local manifest.')
            return 0
        current_umask = os.umask(0)
        os.umask(current_umask)
        for name, expected in outputs.items():
            path = root / name
            encoded = expected.encode('utf-8')
            if path.exists() and path.read_bytes() == encoded:
                continue
            output_mode = stat.S_IMODE(path.stat().st_mode) if path.exists() else (0o666 & ~current_umask)
            fd, temporary = tempfile.mkstemp(prefix='.entrypoint-', dir=root)
            try:
                os.fchmod(fd, output_mode)
                with os.fdopen(fd, 'wb') as stream: stream.write(encoded)
                os.replace(temporary, root / name)
            finally:
                if os.path.exists(temporary): os.unlink(temporary)
        print('Generated five example pointers.')
        return 0
    except (OSError, ValueError, UnicodeError, json.JSONDecodeError) as exc:
        print(f'Error: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
