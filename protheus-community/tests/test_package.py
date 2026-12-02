import hashlib
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from protheus_ai import fingerprint, verify

class PackageTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.p = Path(self.tmp.name) / "artifact.bin"
        self.p.write_bytes(b"abc")
        self.expected = hashlib.sha256(b"abc").hexdigest()
    def test_known(self):
        self.assertEqual(fingerprint(self.p), self.expected)
    def test_match(self):
        self.assertTrue(verify(self.p, self.expected.upper()))
    def test_tamper(self):
        self.p.write_bytes(b"abcd")
        self.assertFalse(verify(self.p, self.expected))
    def test_invalid(self):
        for value in (None, "x", "g"*64):
            with self.subTest(value=value), self.assertRaises(ValueError):
                verify(self.p, value)
    def test_missing(self):
        self.p.unlink()
        with self.assertRaises(FileNotFoundError):
            fingerprint(self.p)
    def test_large(self):
        data = b"x" * 2100000
        self.p.write_bytes(data)
        self.assertEqual(fingerprint(self.p), hashlib.sha256(data).hexdigest())
    def test_empty(self):
        self.p.write_bytes(b"")
        self.assertEqual(fingerprint(self.p), hashlib.sha256(b"").hexdigest())
    def test_cli(self):
        for args, code in [([],0), (["--expected",self.expected],0), (["--expected","0"*64],1), (["--expected","bad"],2)]:
            with self.subTest(args=args):
                r = subprocess.run([sys.executable,"-m","protheus_ai",str(self.p),*args],capture_output=True,text=True)
                self.assertEqual(r.returncode,code)
