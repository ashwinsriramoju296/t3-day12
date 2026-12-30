import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from portflow.analyze import (
    load_rows, top_ports, netherlands_ports, rotterdam, total_top50_teu,
    top10_share_pct, country_totals, summary,
)

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "ports.csv.gz")


def test_load_rows():
    rows = load_rows(DATA)
    assert len(rows) == 50
    assert all(isinstance(r["teu"], int) for r in rows)


def test_top_ports():
    rows = load_rows(DATA)
    top = top_ports(rows, 5)
    assert len(top) == 5
    assert top[0]["port_name"] == "Shanghai"
    assert top[0]["teu"] > top[-1]["teu"]


def test_netherlands_ports():
    rows = load_rows(DATA)
    nl = netherlands_ports(rows)
    assert len(nl) >= 1
    assert any(r["port_name"] == "Rotterdam" for r in nl)


def test_rotterdam():
    rows = load_rows(DATA)
    r = rotterdam(rows)
    assert r["country"] == "Netherlands"
    assert r["teu"] == 14200000
    assert r["rank"] == 11


def test_total_top50_teu():
    rows = load_rows(DATA)
    total = total_top50_teu(rows)
    assert total > 500000000


def test_top10_share_pct():
    rows = load_rows(DATA)
    share = top10_share_pct(rows)
    assert 40 < share < 80


def test_country_totals():
    rows = load_rows(DATA)
    totals = country_totals(rows)
    assert "Netherlands" in totals
    assert totals["China"] > totals["Netherlands"]


def test_summary():
    rows = load_rows(DATA)
    s = summary(rows)
    assert s["ports_count"] == 50
    assert s["rotterdam_teu"] == 14200000
    assert s["top10_share_pct"] > 40
