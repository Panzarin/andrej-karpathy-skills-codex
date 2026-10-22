#!/usr/bin/env python3
"""Install authored local profiles without downloading or changing project files."""

import argparse
import hashlib
import os
from pathlib import Path
import shutil
from datetime import datetime, timezone

BEGIN = '<!-- karpathy-dev-infra:begin -->'
END = '<!-- karpathy-dev-infra:end -->'
SKILLS = ('karpathy-guidelines', 'karpathy-infra')


def file_map(root):
    if not root.is_dir() or root.is_symlink():
        raise ValueError(f'Not a regular skill directory: {root}')
    result = {}
    for path in sorted(root.rglob('*')):
        if path.is_symlink():
            raise ValueError(f'Symlink is not accepted: {path}')
        if path.is_file():
            result[str(path.relative_to(root))] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def install(source, codex_home, dry_run=False):
    source = source.resolve()
    codex_home = codex_home.expanduser().absolute()
    guidance = source / 'GLOBAL-AGENTS.md'
    body = guidance.read_text(encoding='utf-8').strip()
    if BEGIN in body or END in body:
        raise ValueError('Source guidance must not include managed-block markers')
    block = f'{BEGIN}\n{body}\n{END}\n'
    agents = codex_home / 'AGENTS.md'
    if agents.is_symlink():
        raise ValueError(f'Refusing to modify a symlink: {agents}')
    existing = agents.read_text(encoding='utf-8') if agents.exists() else ''
    if BEGIN in existing or END in existing:
        if existing.count(BEGIN) != 1 or existing.count(END) != 1:
            raise ValueError('Malformed or duplicate managed guidance blocks')
        start = existing.index(BEGIN)
        finish = existing.index(END) + len(END)
        if existing[start:finish] != block.rstrip('\n'):
            raise ValueError('Existing managed guidance differs; review before updating')
        updated = existing
    else:
        updated = existing + ('\n\n' if existing else '') + block

    copies = []
    expected = {}
    for name in SKILLS:
        skill = source / '.agents' / 'skills' / name
        expected[name] = file_map(skill)
        if 'SKILL.md' not in expected[name]:
            raise ValueError(f'Missing SKILL.md for {name}')
        destination = codex_home / 'skills' / name
        if destination.exists() or destination.is_symlink():
            if file_map(destination) != expected[name]:
                raise ValueError(f'Existing skill differs; refusing to overwrite: {destination}')
        else:
            copies.append((skill, destination))

    for _, destination in copies:
        print(f'Install: {destination}')
    if updated != existing:
        print(f'Add persistent profile guidance: {agents}')
    elif not copies:
        print('Already installed; no changes needed.')
    if dry_run:
        print('Dry run; no files changed.')
        return

    codex_home.mkdir(parents=True, exist_ok=True)
    if updated != existing and agents.exists():
        stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
        backup = codex_home / 'backups' / 'karpathy-profiles' / stamp / 'AGENTS.md'
        backup.parent.mkdir(parents=True, exist_ok=False)
        shutil.copy2(agents, backup)
        print(f'Backup: {backup}')
    for skill, destination in copies:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copytree(skill, destination)
    if updated != existing:
        with agents.open('w' if agents.exists() else 'x', encoding='utf-8') as output:
            output.write(updated)

    for name in SKILLS:
        if file_map(codex_home / 'skills' / name) != expected[name]:
            raise RuntimeError(f'Installed content mismatch: {name}')
    if agents.read_text(encoding='utf-8') != updated:
        raise RuntimeError('Persistent guidance verification failed')
    print('Verified: both skills and persistent guidance match the reviewed source.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--codex-home', type=Path, default=Path(os.environ.get('CODEX_HOME') or Path.home() / '.codex'))
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    try:
        install(args.source, args.codex_home, args.dry_run)
    except (OSError, ValueError, RuntimeError) as exc:
        parser.exit(1, f'Installation stopped: {exc}\n')


if __name__ == '__main__':
    main()
