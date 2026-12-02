import unittest
import tempfile
from pathlib import Path
from artifact_verify import fingerprint, verify

class ArtifactTests(unittest.TestCase):
    def test_known_digest_and_tampering(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "synthetic.bin"
            p.write_bytes(b"abc")
            expected = "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
            self.assertEqual(fingerprint(p), expected)
            self.assertTrue(verify(p, expected.upper()))
            p.write_bytes(b"abcd")
            self.assertFalse(verify(p, expected))
            with self.assertRaises(ValueError):
                verify(p, "invalid")
            p.unlink()
            with self.assertRaises(FileNotFoundError):
                verify(p, expected)

if __name__ == "__main__":
    unittest.main()
