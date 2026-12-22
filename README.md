# clean-log-tailer

> Lightweight Python CLI utility (c34c6a) for log tailer with clean stdout formatting.

## Installation

```bash
git clone https://github.com/scott-hq/clean-log-tailer.git
cd clean-log-tailer
pip install .
```

## Usage

```bash
log-tailer --input "foxtrot| vertex| amber"
log-tailer --verbose
```

## Highlights

- Build `0.6.7` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 scott-hq.
