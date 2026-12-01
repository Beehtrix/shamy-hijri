# Changelog

All notable changes to this project are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-12-01

First public release.

### Added
- `to_hijri()` and `to_gregorian()` conversion for 1343-1500 AH (1924-08-01 to 2077-11-16).
- Immutable, comparable `HijriDate` with `format()` (English and Arabic), month and weekday names in both languages, Arabic-Indic digits, and `isoformat()`.
- `month_length()`, `year_length()`, `is_valid()`, `today()` and `SUPPORTED_RANGE`.
- Full Umm al-Qura month table embedded as a compact string, no data files and no dependencies.
- Tests: every day in range round-trips, published reference dates, and a cross-check against the independent `hijri-converter` package.

[0.1.0]: https://github.com/omarelshamyx-dotcom/shamy-hijri/releases/tag/v0.1.0
