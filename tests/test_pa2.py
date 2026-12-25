import datetime as dt
import math

import pytest

from span import pa2


def test_currency_conversion_fields():
    r = pa2.record("T CLPCUSD$0000001063")
    assert (r.from_iso, r.to_iso, r.rate) == ("CLP", "USD", pytest.approx(0.001063))


def test_header_dates_and_blank_time():
    r = pa2.record(
        "0 CME   20250620SE     202506201407U2YNCLR        C CUST  H HEDGE 1 CORE  M MAINT "
    )
    assert r.business_date == dt.date(2025, 6, 20)
    assert r.business_time == dt.time(0, 0)
    assert r.file_creation_time == dt.time(14, 7)


def test_blank_numeric_fields_are_none_or_nan():
    r = pa2.record("E 17    0000100002502509   010000A2512   020000B")
    assert r.leg3_month is None
    assert math.isnan(r.leg3_ratio)


def test_series_spread_fourth_leg():
    r = pa2.record(
        "E 17    0000100002502509   010000A2512   020000B2603   010000A2606ABC030000B"
    )
    assert r.leg4_month == 2606
    assert r.leg4_remaining == "ABC"
    assert r.leg4_ratio == pytest.approx(0.03)


def test_third_leg_remaining_uses_full_width():
    r = pa2.record(
        "E 17    0000100002502509   010000A2512   020000B2603XYZ010000A"
    )
    assert r.leg3_remaining == "XYZ"


def test_unknown_record_type_is_rejected():
    with pytest.raises(KeyError):
        pa2.record("ZZ unknown")
