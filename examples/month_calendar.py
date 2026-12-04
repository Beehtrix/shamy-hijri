"""Print a Monday-first Hijri calendar: python examples/month_calendar.py [YEAR MONTH]."""
import os
import sys

# Match quickstart.py: the example can run directly from a fresh clone.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from shamy_hijri import MONTHS_AR, month_length, to_gregorian, today  # noqa: E402


def print_month(year, month):
    first = to_gregorian(year, month, 1).weekday()
    last = month_length(year, month)
    print(f"{MONTHS_AR[month - 1]} {year}")
    print("Mon Tue Wed Thu Fri Sat Sun")
    cells = ["   "] * first + [f"{day:3}" for day in range(1, last + 1)]
    for start in range(0, len(cells), 7):
        print(" ".join(cells[start:start + 7]))


if __name__ == "__main__":
    if len(sys.argv) == 1:
        current = today()
        print_month(current.year, current.month)
    elif len(sys.argv) == 3:
        print_month(int(sys.argv[1]), int(sys.argv[2]))
    else:
        sys.exit("Usage: python examples/month_calendar.py [YEAR MONTH]")
