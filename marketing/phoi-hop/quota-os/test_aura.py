import tempfile
from pathlib import Path
import unittest

from aura import summary, symbol
from checkpoint import run


class Tests(unittest.TestCase):
    def test_parser(self):
        self.assertEqual(summary(['Fra:2', 'WARN', 'frame= 9', 'ERROR', 'fatal']),
                         dict(lines=5, last=9, warnings=1, errors=2, first_error=4))
        self.assertIsNone(summary([])['last'])
        with self.assertRaises(ValueError):
            summary(['x' * 65537])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            symbol('summary', [Path(__file__).with_name('aura.py')] * 2)

    def test_cache(self):
        with tempfile.TemporaryDirectory() as d:
            m, i, o = [Path(d) / name for name in 'mio']
            i.write_text('config')
            o.write_text('good')
            args = (m, [i], o)
            run('record', *args)
            self.assertEqual(run('check', *args), 'MATCH')
            with self.assertRaises(ValueError):
                run('record', *args)
            for path in (i, o):
                old = path.read_bytes()
                path.write_text('changed')
                with self.assertRaises(ValueError):
                    run('check', *args)
                path.write_bytes(old)
            m.write_text('{')
            with self.assertRaises(ValueError):
                run('check', *args)
