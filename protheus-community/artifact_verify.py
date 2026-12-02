"""PROTHEUS AI Community: local artifact verification (MIT)."""
import argparse
import hashlib
import hmac
import re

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

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artifact")
    parser.add_argument("--expected", help="Digest obtained from a trusted source")
    args = parser.parse_args()
    try:
        if args.expected is None:
            print(fingerprint(args.artifact))
            return 0
        ok = verify(args.artifact, args.expected)
        print("MATCH" if ok else "HOLD: digest mismatch")
        return 0 if ok else 1
    except (OSError, ValueError) as exc:
        print("HOLD:", exc)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
