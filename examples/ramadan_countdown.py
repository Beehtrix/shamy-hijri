"""Days until the next 1 Ramadan: python examples/ramadan_countdown.py."""
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from shamy_hijri import to_gregorian, to_hijri  # noqa: E402


def main(on=None):
    on = on if on is not None else dt.date.today()
    try:
        current = to_hijri(on)
        year = current.year + (current.month > 9 or (current.month == 9 and current.day > 1))
        if year > 1500:
            print("Next Ramadan is outside the supported range (through 1500 AH).")
            return 1
        first = to_gregorian(year, 9, 1)
    except ValueError as exc:
        print(str(exc))
        return 1
    print(f"Ramadan {year}: {first.isoformat()} ({(first - on).days} days left)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
