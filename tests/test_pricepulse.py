import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from pricepulse.analyze import (
    load_rows, spot_price_series, demand_series, monthly_average_spot_price,
    peak_demand_day, renewable_share_by_day, average_renewable_share, summary,
)

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "spain_energy_market.csv")


def test_load_rows():
    rows = load_rows(DATA)
    assert len(rows) == 40212


def test_spot_price_series():
    rows = load_rows(DATA)
    s = spot_price_series(rows)
    assert len(s) == 1826
    assert all(v > 0 for _, v in s)


def test_demand_series():
    rows = load_rows(DATA)
    s = demand_series(rows)
    assert len(s) == 1825
    assert all(v > 0 for _, v in s)


def test_monthly_average_spot_price():
    rows = load_rows(DATA)
    m = monthly_average_spot_price(rows)
    assert len(m) >= 60
    assert all(v > 0 for v in m.values())


def test_peak_demand_day():
    rows = load_rows(DATA)
    dt, val = peak_demand_day(rows)
    assert val > 30000
    assert dt.startswith("20")


def test_renewable_share_range():
    rows = load_rows(DATA)
    shares = renewable_share_by_day(rows)
    assert len(shares) > 1000
    for d, s in list(shares.items())[:100]:
        assert 0.0 <= s <= 1.0, (d, s)


def test_average_renewable_share():
    rows = load_rows(DATA)
    s = average_renewable_share(rows)
    assert 0.0 < s < 1.0


def test_summary():
    rows = load_rows(DATA)
    s = summary(rows)
    assert s["spot_price_rows"] == 1826
    assert s["months_covered"] >= 60
    assert s["avg_renewable_share_pct"] > 0
