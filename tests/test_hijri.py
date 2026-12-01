import datetime as dt
import warnings
import pytest
from shamy_hijri import (HijriDate, to_hijri, to_gregorian, month_length, year_length,
                         is_valid, SUPPORTED_RANGE)

# Reference dates (official Umm al-Qura / widely published)
REFERENCE = [
    ((1446, 1, 1), dt.date(2024, 7, 7)),
    ((1445, 9, 1), dt.date(2024, 3, 11)),    # 1 Ramadan 1445
    ((1445, 10, 1), dt.date(2024, 4, 10)),   # Eid al-Fitr 1445
    ((1444, 12, 10), dt.date(2023, 6, 28)),  # Eid al-Adha 1444
    ((1443, 1, 1), dt.date(2021, 8, 9)),
    ((1400, 1, 1), dt.date(1979, 11, 20)),
    ((1356, 1, 1), dt.date(1937, 3, 14)),
]

@pytest.mark.parametrize("h,g", REFERENCE)
def test_reference_roundtrip(h, g):
    assert to_gregorian(*h) == g
    assert to_hijri(g) == HijriDate(*h)

def test_every_day_roundtrip_whole_range():
    d, end = SUPPORTED_RANGE
    n = 0
    while d <= end:
        h = to_hijri(d)
        assert h.to_gregorian() == d
        d += dt.timedelta(days=1); n += 1
    assert n > 55000

def test_matches_independent_library():
    hc = pytest.importorskip("hijri_converter")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        from hijri_converter import Gregorian, Hijri
        d, end = dt.date(1937, 3, 14), dt.date(2076, 12, 31)
        while d <= end:
            ref = Gregorian(d.year, d.month, d.day).to_hijri()
            assert tuple(to_hijri(d).__dict__.values()) == (ref.year, ref.month, ref.day), d
            d += dt.timedelta(days=7)

def test_month_lengths():
    for y in range(1365, 1500):
        assert all(month_length(y, m) in (29, 30) for m in range(1, 13)), y
        assert year_length(y) in (353, 354, 355)

def test_validation():
    assert is_valid(1445, 9, 29)
    assert not is_valid(1445, 13, 1)
    assert not is_valid(1445, 9, 0)
    assert not is_valid(1600, 1, 1)
    with pytest.raises(ValueError):
        HijriDate(1445, 13, 1)
    with pytest.raises(ValueError):
        to_hijri(dt.date(1900, 1, 1))
    with pytest.raises(ValueError):
        to_hijri(dt.date(2100, 1, 1))

def test_formatting_and_names():
    h = to_hijri(dt.date(2024, 3, 11))
    assert h.format() == "1 Ramadan 1445 AH"
    assert h.format("ar") == "1 رمضان 1445 هـ"
    assert h.format("ar", arabic_digits=True) == "١ رمضان ١٤٤٥ هـ"
    assert h.weekday_name_en == "Monday" and h.weekday_name_ar == "الاثنين"
    assert str(h) == "1445-09-01"

def test_datetime_and_ordering():
    assert to_hijri(dt.datetime(2024, 7, 7, 23, 59)) == HijriDate(1446, 1, 1)
    assert HijriDate(1445, 9, 1) < HijriDate(1446, 1, 1)

def test_from_iso_parses_and_roundtrips():
    assert HijriDate.from_iso("1445-09-01") == HijriDate(1445, 9, 1)
    d, end = SUPPORTED_RANGE
    while d <= end:
        h = to_hijri(d)
        assert HijriDate.from_iso(h.isoformat()) == h
        d += dt.timedelta(days=1)

@pytest.mark.parametrize("value", [
    "1445-9-1", "14450901", "1445/09/01", "1445-09-01T00:00", "", " 1445-09-01",
    "1445-09-01\n", "abcd-ef-gh", "1445-09-0x", "١٤٤٥-٠٩-٠١",
    "1445-09-31", "1445-13-01", "1445-09-00", "1600-01-01",
])
def test_from_iso_rejects_invalid(value):
    with pytest.raises(ValueError):
        HijriDate.from_iso(value)
