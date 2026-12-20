# sharp-log-tailer

> Lightweight Python CLI utility (2c0d8d) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/freyatorres/sharp-log-tailer.git
cd sharp-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "beacon| orbit| vertex"
log-tailer --verbose
```

## Highlights

- Build `0.5.3` tested on Python 3.9+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 freyatorres.
