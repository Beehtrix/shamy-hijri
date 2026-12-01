"""Small tour of shamy-hijri. Run: python examples/quickstart.py"""
import datetime as dt

from shamy_hijri import HijriDate, month_length, to_gregorian, to_hijri

d = dt.date(2024, 3, 11)
h = to_hijri(d)
print(f"{d} is {h} ({h.format()}) / {h.format('ar', arabic_digits=True)}")
print("weekday:", h.weekday_name_en, "/", h.weekday_name_ar)
print("back to Gregorian:", to_gregorian(h.year, h.month, h.day))
print("Ramadan 1445 length:", month_length(1445, 9), "days")

# Every day of the supported range round-trips.
start, end = dt.date(1924, 8, 1), dt.date(2077, 11, 16)
day, checked = start, 0
while day <= end:
    assert to_hijri(day).to_gregorian() == day
    day += dt.timedelta(days=1)
    checked += 1
print(f"round-tripped {checked} days from {start} to {end}")
print("today:", HijriDate.from_gregorian(dt.date.today()).format("ar"))
