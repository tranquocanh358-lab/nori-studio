"""One immutable local receipt per verified unit, single writer."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile


def digest(path):
    if path.is_symlink() or not path.is_file() or not path.stat().st_size:
        raise ValueError
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def receipt(inputs, output):
    return dict(schema=1, inputs=[[str(p), digest(p)] for p in inputs],
                artifact=[str(output), digest(output)])


def run(action, manifest, inputs, output):
    if manifest.is_symlink() or manifest.resolve() in [p.resolve() for p in inputs + [output]]:
        raise ValueError
    data = receipt(inputs, output)
    if action == 'check':
        if json.loads(manifest.read_text()) != data:
            raise ValueError
        return 'MATCH'
    if manifest.exists():
        raise ValueError
    with tempfile.NamedTemporaryFile(dir=manifest.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(json.dumps(data, sort_keys=True).encode())
            f.flush()
            manifest.hardlink_to(tmp)
        finally:
            tmp.unlink(missing_ok=True)
    return 'RECORDED'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['record', 'check'])
    parser.add_argument('manifest', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('inputs', nargs='+', type=Path)
    args = parser.parse_args()
    try:
        print(run(**vars(args)))
    except Exception:
        raise SystemExit('MISS: verify inputs, artifact and receipt locally')
