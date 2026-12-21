# smart-csv-filter

> Lightweight Python CLI utility (05a179) for csv filter with clean stdout formatting.

## Installation

```bash
git clone https://github.com/alicemi-hub86/smart-csv-filter.git
cd smart-csv-filter
pip install .
```

## Usage

```bash
csv-filter --input "orbit| beacon| vertex"
csv-filter --verbose
```

## Highlights

- Build `0.2.8` tested on Python 3.11+ with zero external dependencies.
- Deterministic token normalization with configurable `|` separator.
- Clean exit code convention for CI/CD scripting.

## License

MIT License. Copyright (c) 2026 alicemi-hub86.
