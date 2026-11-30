# redirectpath

RedirectPath makes invisible redirect behavior visible. It is useful when moving domains, switching from HTTP to HTTPS, changing canonical URLs or debugging multi-hop redirect rules.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Runtime](https://img.shields.io/badge/runtime-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/flow.svg" alt="redirectpath animated workflow" width="100%">

## Features

- Record every redirect status and source/destination URL.
- Report the final URL and terminal HTTP status.
- Detect redirect loops and enforce a configurable hop limit.
- Export a JSON trace for troubleshooting and deployment records.

## Requirements

- Python 3.10 or newer
- No third-party runtime dependencies

## Quick start

```bash
python3 main.py https://example.com --limit 8
```

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Project layout

- `main.py` — command-line interface and core logic
- `tests/test_main.py` — regression tests
- `assets/flow.svg` — animated workflow illustration

## Limitations

This project deliberately uses a small, documented scope. It does not replace the official parser or production validation tools for the underlying platform.

## Contributing

Add a regression test for each behavior change and keep output formats stable.

## License

MIT. See [LICENSE](LICENSE).
