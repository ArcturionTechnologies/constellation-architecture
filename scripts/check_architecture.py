#!/usr/bin/env python3
"""Read-only structural checks for the self-contained architecture example."""
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / 'sample-agent'
CORE = SAMPLE / '000 🤖 Aster'
DOMAIN_FLOORS = ('02 🎯 Strategy & North Star', '03 🕸️ Orchestration & Dispatch',
                 '04 ⭐ Constellation Health', '05 🛰️ Arcturion Group & Brand',
                 '06 🧬 Prong Coherence', '07 🚀 Growth & Revenue')
ROOT_FOLDERS = ('00 🛡 Governance', '01 🖥️ Jurisdiction Overview', *DOMAIN_FLOORS,
                '09_Linked_Surfaces', '77 🛠 Back Office', '88 📦 Deliverables', '99 🗄️ Archive')
INNER = ('Boot/context', 'Heartbeats & Automations', 'Inbox', 'Knowledge', 'Memory', 'Photo', 'Skills', 'Tools', 'Identity', 'dashboard')
DOMAIN_SHELVES = ('Backlog', 'Projects/Active', 'Projects/Completed', 'Projects/Superseded', 'Reference', 'Runbooks', 'Systems')
KNOWLEDGE = ('Foundations', 'Founder', 'Lessons', 'Methods', 'Patterns', 'Sources', 'Standards')
MEMORY = ('Decisions', 'People', 'Pointers', 'Preferences', 'Sessions')


def check():
    if not SAMPLE.is_dir() or SAMPLE.is_symlink(): raise ValueError('sample-agent directory missing or symlinked')
    for name in ROOT_FOLDERS:
        if not (SAMPLE / name).is_dir(): raise ValueError(f'missing example folder: {name}')
    for floor in DOMAIN_FLOORS:
        for shelf in DOMAIN_SHELVES:
            if not (SAMPLE / floor / shelf).is_dir(): raise ValueError(f'missing domain shelf: {floor}/{shelf}')
    if not (SAMPLE / DOMAIN_FLOORS[1] / 'Tools').is_dir(): raise ValueError('missing orchestration tools shelf')
    for name in INNER:
        if not (CORE / name).is_dir(): raise ValueError(f'missing inner folder: {name}')
    for group, names in (('Knowledge', KNOWLEDGE), ('Memory', MEMORY)):
        for name in names:
            if not (CORE / group / name).is_dir(): raise ValueError(f'missing {group} shelf: {name}')
    # Check symlinks across the candidate without following symlinked directories.
    for directory, subdirs, files in os.walk(ROOT, followlinks=False):
        subdirs[:] = [name for name in subdirs if name not in ('.git', '__pycache__')]
        for name in subdirs + files:
            path = Path(directory) / name
            if not path.is_symlink(): continue
            try: resolved = path.resolve(strict=True)
            except (OSError, RuntimeError) as exc: raise ValueError(f'broken symlink: {path.relative_to(ROOT)}') from exc
            boundary = SAMPLE if path.is_relative_to(SAMPLE) else ROOT
            if not resolved.is_relative_to(boundary): raise ValueError(f'escaping symlink: {path.relative_to(ROOT)}')
    # Resolve relative Markdown links in the visible authored tree; do not fetch URLs.
    for directory, subdirs, files in os.walk(ROOT, followlinks=False):
        subdirs[:] = [name for name in subdirs if name not in ('.git', '__pycache__')]
        for name in files:
            path = Path(directory) / name
            if path.suffix.lower() != '.md' or path.is_symlink(): continue
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
                value = urlsplit(link)
                if value.scheme or value.netloc or not value.path: continue
                target = (path.parent / unquote(value.path)).resolve()
                boundary = SAMPLE if path.is_relative_to(SAMPLE) else ROOT
                if not target.is_relative_to(boundary) or not target.exists():
                    raise ValueError(f'broken or escaping Markdown link in {path.relative_to(ROOT)}: {link}')
    result = subprocess.run([sys.executable, str(SAMPLE / 'tools/render_entrypoints.py'),
                             '--root', str(SAMPLE), '--check'], capture_output=True, text=True,
                            env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'}, timeout=10)
    if result.returncode: raise ValueError(f'pointer check failed: {result.stderr.strip()}')
    print('Architecture folders, local links, symlinks and generated pointers: PASS')


def main():
    try:
        check()
    except (OSError, ValueError, UnicodeError, subprocess.SubprocessError) as exc:
        print(f'Architecture check failed: {exc}', file=sys.stderr)
        return 1
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
