"""Run once in an isolated fixture. No network, hooks, model or rendering."""
import json
import os
from pathlib import Path
import resource
import shutil
import subprocess
import sys
import tempfile
import time

# Local imports in the disposable copy require script directory on sys.path.
LOCAL = [sys.executable, '-B', '-s']
FILES = ['checkpoint.py', 'benchmark.py', 'aura.py', 'test_aura.py']


def require(ok):
    if not ok:
        raise ValueError('oracle mismatch')


def cpu():
    r = resource.getrusage(resource.RUSAGE_CHILDREN)
    return r.ru_utime + r.ru_stime


def bench(root):
    env = dict(PATH=os.environ['PATH'], HOME=str(root), LC_ALL='C.UTF-8',
               GIT_CONFIG_NOSYSTEM='1', GIT_CONFIG_GLOBAL=os.devnull,
               GIT_AUTHOR_NAME='Fixture', GIT_AUTHOR_EMAIL='fixture@invalid',
               GIT_COMMITTER_NAME='Fixture', GIT_COMMITTER_EMAIL='fixture@invalid')

    def call(cmd, code=0):
        proc = subprocess.run(cmd, cwd=root, env=env, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, timeout=20)
        require(proc.returncode == code)
        return proc.stdout.decode()

    for name in FILES:
        shutil.copyfile(Path(__file__).with_name(name), root / name)
    source = root / 'aura.py'
    correct = source.read_text()
    line = correct.splitlines().index('def summary(lines):') + 1
    source.write_text(correct.replace('warnings=0', 'warnings=1', 1))
    call(['git', 'init', '-q', '--template='])
    (root / 'render.log').write_text(''.join(
        f'Fra:{i} | Mùi Aura | ' + {7: 'WARNING', 30: 'ERROR'}.get(i, 'saved') + '\n'
        for i in range(1, 61)))
    call(['git', 'add', '--', *FILES, 'render.log'])
    call(['git', '-c', 'core.hooksPath=/dev/null', 'commit', '-qm', 'fixture'])
    source.write_text(correct)
    cases = [
        ('symbol', [(['cat', x], 0) for x in FILES],
         [(LOCAL + ['aura.py', 'symbol', 'summary', *FILES], 0)]),
        ('git', [(['git', 'status', '--porcelain'], 0), (['git', 'diff'], 0),
                 (LOCAL + ['-m', 'unittest', '-v', 'test_aura.Tests.test_parser'], 0)],
         [(LOCAL + ['aura.py', 'diff'], 0),
          (LOCAL + ['-m', 'unittest', '-q', 'test_aura.Tests.test_parser'], 0)]),
        ('log', [(['cat', 'render.log'], 0)], [(LOCAL + ['aura.py', 'log', 'render.log'], 1)])]
    for task, base, opt in cases:
        for mode, cmds in [('base', base), ('opt', opt)]:
            start, before = time.perf_counter(), cpu()
            parts = [call(*c) for c in cmds]
            wall, used = time.perf_counter() - start, cpu() - before
            output = ''.join(parts)
            if task == 'symbol':
                hits = [[name, n] for name, part in zip(FILES, parts)
                        for n, s in enumerate(part.splitlines(), 1)
                        if s.startswith('def summary(')] if mode == 'base' else [json.loads(output)]
                require(hits == [['aura.py', line]])
            elif task == 'git':
                require('Ran 1 test' in parts[-1] and parts[-1].endswith('OK\n'))
                if mode == 'base':
                    require(parts[0] == ' M aura.py\n')
                    for sign, val in [('-', '1'), ('+', '0')]:
                        rows = [s for s in parts[1].splitlines() if s.startswith(sign)
                                and not s.startswith(sign * 3)]
                        require(len(rows) == 1 and 'warnings=' + val in rows[0])
                else:
                    require(json.loads(parts[0]) == dict(count=1, states=[' M'],
                                                         index=[0, 0, 0], work=[1, 1, 0]))
            else:
                if mode == 'base':
                    rows = output.splitlines()
                    got = dict(lines=len(rows), last=int(rows[-1].split()[0][4:]),
                               warnings=output.count('WARNING'), errors=output.count('ERROR'),
                               first_error=next(i for i, s in enumerate(rows, 1) if 'ERROR' in s))
                else:
                    got = json.loads(output)
                require(got == dict(lines=60, last=60, warnings=1, errors=1, first_error=30))
            print(task, mode, len(output.encode()), len(output), len(cmds),
                  f'{wall*1000:.2f}', f'{used*1000:.2f}', 'PASS')


if __name__ == '__main__':
    with tempfile.TemporaryDirectory() as tmp:
        bench(Path(tmp))
