"""Local artifact integrity verification; no model execution."""
import hashlib
import hmac
import re

__version__ = "0.3.1"

def fingerprint(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()

def verify(path, expected):
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
        raise ValueError("Expected a 64-character SHA-256 hex digest")
    return hmac.compare_digest(fingerprint(path), expected.lower())

