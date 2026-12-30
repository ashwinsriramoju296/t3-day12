import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from gridmix.analyze import (
    load_rows, annual_net_production, annual_renewable_production,
    renewable_share_by_year, production_mix, peak_renewable_year, summary,
)

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "italy_electricity.csv.gz")


def test_load_rows():
    rows = load_rows(DATA)
    assert len(rows) == 333
    assert all(r["COUNTRY"] == "Italy" for r in rows)


def test_annual_net_production():
    rows = load_rows(DATA)
    net = annual_net_production(rows)
    assert min(net) == 2010
    assert max(net) == 2022
    assert net[2022] > 0


def test_renewable_share_range():
    rows = load_rows(DATA)
    shares = renewable_share_by_year(rows)
    assert len(shares) == 13
    for y, s in shares.items():
        assert 0.0 < s < 1.0, (y, s)


def test_production_mix():
    rows = load_rows(DATA)
    mix = production_mix(rows, 2022)
    assert "Net electricity production" not in mix
    assert sum(mix.values()) > 0


def test_peak_renewable_year():
    rows = load_rows(DATA)
    y = peak_renewable_year(rows)
    assert 2010 <= y <= 2022


def test_summary():
    rows = load_rows(DATA)
    s = summary(rows)
    assert s["first_year"] == 2010
    assert s["last_year"] == 2022
    assert s["renewable_share_last_pct"] > 30
