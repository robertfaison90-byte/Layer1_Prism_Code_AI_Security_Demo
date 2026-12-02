# PROTHEUS AI — Community Edition v0.3.0

MIT-licensed local SHA-256 artifact integrity utility and separate synthetic browser simulator. Python 3.9+ declared; locally validated on Python 3.13.5 and Node 22.16.0.

## Install
From this directory: `python -m pip install .`.

## Use
`protheus-ai model.bin` computes a fingerprint. `protheus-ai model.bin --expected TRUSTED_DIGEST` verifies against an independently trusted SHA-256 digest. Exit 0 success, 1 mismatch, 2 input or file error. API: `from protheus_ai import fingerprint, verify`.

## Tests
Run `python -m unittest discover -s tests -v`, `python -m unittest test_artifact_verify -v`, and `node test.cjs`. GitHub Actions is configured for Python 3.9, 3.11 and 3.13; remote run status must be checked separately.

Open index.html for the deterministic educational simulator. No model execution or malware scanning. Matching bytes do not prove model safety or authenticity. Protect files between verification and use. No proprietary PRISM EVO implementation or trained models. Package is not published to PyPI. Please report feedback in issue #3.
