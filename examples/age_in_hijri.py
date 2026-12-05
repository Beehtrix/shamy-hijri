# Example output (real run):
#
#   $ python examples/age_in_hijri.py
#   Birth date: 1995-07-15 (17 Safar 1416 AH / 17 صفر 1416 هـ)
#   Today:      2026-12-04 (24 Jumada al-thani 1448 AH / 24 جمادى الآخرة 1448 هـ)
#   Hijri age:  32 years, 4 months
#
#   $ python examples/age_in_hijri.py 2000-01-01
#   Birth date: 2000-01-01 (24 Ramadan 1420 AH / 24 رمضان 1420 هـ)
#   Today:      2026-12-04 (24 Jumada al-thani 1448 AH / 24 جمادى الآخرة 1448 هـ)
#   Hijri age:  27 years, 9 months
#
#   $ python examples/age_in_hijri.py 2099-01-01
#   Error: Birth date 2099-01-01 is in the future (today is 2026-12-04).
"""Compute someone's age in Hijri years and months today.

Run with the built-in sample date:
    python examples/age_in_hijri.py

Or pass a Gregorian birth date (YYYY-MM-DD):
    python examples/age_in_hijri.py 1995-07-15
"""
from __future__ import annotations

import datetime as dt
import os
import sys

# Let the example run straight from a clone, without installing the package first.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from shamy_hijri import HijriDate, to_hijri  # noqa: E402

SAMPLE_BIRTH_DATE = "1995-07-15"


def hijri_age(birth: dt.date, as_of: dt.date | None = None) -> tuple[int, int, HijriDate, HijriDate]:
    """Return (years, months, birth_hijri, as_of_hijri) in the Umm al-Qura calendar.

    Raises ValueError if ``birth`` is after ``as_of`` (default: today) or outside the
    supported Gregorian range.
    """
    reference = dt.date.today() if as_of is None else as_of
    if birth > reference:
        raise ValueError(
            f"Birth date {birth.isoformat()} is in the future (today is {reference.isoformat()})."
        )

    birth_h = to_hijri(birth)
    today_h = to_hijri(reference)

    years = today_h.year - birth_h.year
    months = today_h.month - birth_h.month
    if today_h.day < birth_h.day:
        months -= 1
    if months < 0:
        years -= 1
        months += 12

    return years, months, birth_h, today_h


def _format_unit(value: int, singular: str) -> str:
    return f"{value} {singular}" if value == 1 else f"{value} {singular}s"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print("Usage: python examples/age_in_hijri.py [YYYY-MM-DD]", file=sys.stderr)
        return 1

    raw_date = args[0] if args else SAMPLE_BIRTH_DATE
    try:
        birth = dt.date.fromisoformat(raw_date)
    except ValueError:
        print(f"Error: invalid date {raw_date!r}; expected YYYY-MM-DD.", file=sys.stderr)
        return 1

    try:
        years, months, birth_h, today_h = hijri_age(birth)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Birth date: {birth.isoformat()} ({birth_h.format()} / {birth_h.format('ar')})")
    print(f"Today:      {dt.date.today().isoformat()} ({today_h.format()} / {today_h.format('ar')})")
    print(f"Hijri age:  {_format_unit(years, 'year')}, {_format_unit(months, 'month')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
