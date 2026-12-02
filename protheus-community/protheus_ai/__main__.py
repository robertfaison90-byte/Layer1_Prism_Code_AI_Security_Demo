import argparse
from . import fingerprint, verify

def main():
    parser = argparse.ArgumentParser(description="PROTHEUS AI artifact integrity")
    parser.add_argument("artifact")
    parser.add_argument("--expected", help="Trusted SHA-256 digest")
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
