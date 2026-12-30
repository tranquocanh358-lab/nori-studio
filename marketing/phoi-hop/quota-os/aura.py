"""Bounded local summaries. Never execute the input."""
import argparse
import ast
import json
from pathlib import Path
import re
import subprocess


def symbol(name, files):
    hits = []
    for path in files:
        tree = ast.parse(path.read_bytes())
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name:
                hits.append([path.name, node.lineno])
    if len(hits) != 1:
        raise ValueError
    return hits[0]


def summary(lines):
    result = dict(lines=0, last=None, warnings=0, errors=0, first_error=None)
    for i, line in enumerate(lines, 1):
        result['lines'] = i
        if len(line) > 65536 or '\0' in line:
            raise ValueError
        if match := re.search(r'\b(?:Fra:|frame\s*=)\s*(\d+)\b', line, re.I):
            result['last'] = int(match[1])
        if re.search(r'\bwarn(?:ing)?\b', line, re.I):
            result['warnings'] += 1
        if re.search(r'\b(error|failed|fatal|exception|traceback|panic|killed|oom)\b', line, re.I):
            result['errors'] += 1
            result['first_error'] = result['first_error'] or i
    return result


def git(*args):
    return subprocess.check_output(['git', '--no-optional-locks', '-c', 'core.fsmonitor=false',
                                    *args], stderr=subprocess.DEVNULL, timeout=15)


def changes():
    status = git('status', '--porcelain=v1', '--no-renames', '-z')
    rows = status.rstrip(b'\0').split(b'\0') if status else []
    out = dict(count=len(rows), states=[row[:2].decode() for row in rows[:12]])
    for key, extra in [('index', ['--cached']), ('work', [])]:
        raw = git('diff', '--no-ext-diff', '--no-textconv', '--no-renames',
                  '--numstat', '-z', *extra)
        stats = [s.split(b'\t', 2)[:2] for s in raw.split(b'\0') if s]
        out[key] = [sum(int(s[j]) for s in stats if s[j] != b'-') for j in (0, 1)]
        out[key].append(sum(s[0] == b'-' for s in stats))
    return out


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_subparsers(required=True, dest='mode')
    sym = modes.add_parser('symbol')
    sym.add_argument('name')
    sym.add_argument('files', nargs='+', type=Path)
    modes.add_parser('diff')
    modes.add_parser('log').add_argument('file', type=Path)
    args = parser.parse_args()
    failed = False
    if args.mode == 'symbol':
        data = symbol(args.name, args.files)
    elif args.mode == 'diff':
        data = changes()
    else:
        with args.file.open(encoding='utf8') as stream:
            data = summary(iter(lambda: stream.readline(65537), ''))
        failed = bool(data['errors'] or data['last'] is None)
    payload = json.dumps(data, separators=(',', ':'))
    if len(payload) > 512:
        raise ValueError
    print(payload)
    return int(failed)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except Exception:
        raise SystemExit('INCOMPLETE: inspect locally')
