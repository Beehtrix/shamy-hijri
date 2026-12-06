"""Generate the README's Umm al-Qura Ramadan/Eid table: python examples/key_dates.py."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from shamy_hijri import to_gregorian  # noqa: E402


def main():
    print("| Hijri year (AH) | 1 Ramadan | 1 Shawwal (Eid al-Fitr) | 10 Dhu al-Hijjah (Eid al-Adha) |")
    print("| --- | --- | --- | --- |")
    for year in range(1445, 1451):
        dates = [to_gregorian(year, month, day).isoformat() for month, day in [(9, 1), (10, 1), (12, 10)]]
        print(f"| {year} | " + " | ".join(dates) + " |")


if __name__ == "__main__":
    main()
