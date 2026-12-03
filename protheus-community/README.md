# PROTHEUS AI — Community Edition v0.3.1

MIT-licensed local SHA-256 artifact integrity utility and separate synthetic browser simulator. Python 3.11+ required; CI targets Python 3.11–3.14 and Node 22. Previous local validation used Python 3.13.5 and Node 22.16.0.

## Install
Prerequisites: Python 3.11+ with pip, Node.js 22 for JavaScript tests, and a modern browser. From the repository root:

```bash
cd protheus-community
python -m pip install .
```

On systems where Python is invoked as `python3` or `py`, substitute that command consistently.

## Use
`protheus-ai model.bin` computes a fingerprint. `protheus-ai model.bin --expected TRUSTED_DIGEST` verifies against an independently trusted SHA-256 digest. Exit 0 success, 1 mismatch, 2 input or file error. API: `from protheus_ai import fingerprint, verify`.

## Tests
From `protheus-community`, run:

```bash
python -m unittest discover -s tests -v
python -m unittest test_artifact_verify -v
node test.cjs
```

The JavaScript suite expects `10 scenario cases passed`. It tests assessment logic, not actual browser rendering. GitHub Actions is configured for Python 3.11, 3.12, 3.13 and 3.14 on Ubuntu 24.04, with fail-fast disabled; remote run status must be checked separately.

Open index.html for the deterministic educational simulator. No model execution or malware scanning. Matching bytes do not prove model safety or authenticity. Protect files between verification and use. No proprietary PRISM EVO implementation or trained models. Package is not published to PyPI. Please report feedback in issue #3.
