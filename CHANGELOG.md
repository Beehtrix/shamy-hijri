# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [0.1.2] - 2026-12-01

Metadata release. No code or API changes.

### Changed
- Project URLs (Homepage, Source, PyPI) point at the current repository and the PyPI page.

[0.1.2]: https://github.com/omarelshamy25x/shamy-hijri/releases/tag/v0.1.2

## [0.1.1] - 2026-12-01

Documentation and packaging release. No API changes.

### Changed
- README rewritten and now used as the PyPI project description: install from PyPI, quick start, a full API table, accuracy notes and the project's honest limits.
- Added `[project.urls]` (homepage, source, PyPI) and trove classifiers.
- Added a GitHub Actions workflow that runs the test suite on Python 3.8 to 3.13.

[0.1.1]: https://github.com/omarelshamy25x/shamy-hijri/releases/tag/v0.1.1

## [0.1.0] - 2026-12-01

First public release.

### Added
- `to_hijri()` and `to_gregorian()` conversion for 1343-1500 AH (1924-08-01 to 2077-11-16).
- Immutable, comparable `HijriDate` with `format()` (English and Arabic), month and weekday names in both languages, Arabic-Indic digits, and `isoformat()`.
- `month_length()`, `year_length()`, `is_valid()`, `today()` and `SUPPORTED_RANGE`.
- Full Umm al-Qura month table embedded as a compact string, no data files and no dependencies.
- Tests: every day in range round-trips, published reference dates, and a cross-check against the independent `hijri-converter` package.

[0.1.0]: https://github.com/omarelshamy25x/shamy-hijri/releases/tag/v0.1.0
