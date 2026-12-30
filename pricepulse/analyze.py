"""PRICEPULSE: Spain electricity market helpers.

Data source: Kaggle manualrg/spanish-electricity-market-demand-gen-price
(spain_energy_market.csv). Units: MWh for energy, EUR/MWh for spot price.
"""
import csv
import gzip
import os

DEFAULT_DATA = os.path.join(os.path.dirname(__file__), "..", "data", "spain_energy_market.csv.gz")

RENEWABLE_NAMES = {"Generación programada PBF Eólica", "Generación programada PBF Solar fotovoltaica"}


def load_rows(path=DEFAULT_DATA):
    with gzip.open(path, "rt", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rows_by_name(rows, name):
    return [r for r in rows if r["name"] == name]


def spot_price_series(rows):
    return [(r["datetime"], float(r["value"])) for r in rows_by_name(rows, "Precio mercado SPOT Diario ESP")]


def demand_series(rows):
    return [(r["datetime"], float(r["value"])) for r in rows_by_name(rows, "Demanda real")]


def monthly_average_spot_price(rows):
    buckets = {}
    counts = {}
    for r in rows_by_name(rows, "Precio mercado SPOT Diario ESP"):
        key = r["datetime"][:7]
        buckets[key] = buckets.get(key, 0.0) + float(r["value"])
        counts[key] = counts.get(key, 0) + 1
    return {k: buckets[k] / counts[k] for k in sorted(buckets)}


def peak_demand_day(rows):
    series = demand_series(rows)
    return max(series, key=lambda x: x[1])


def renewable_share_by_day(rows):
    # Build per-date totals for renewable generation vs total programmed generation.
    total_by_date = {}
    renewable_by_date = {}
    for r in rows:
        if r["name"] == "Generación programada PBF total":
            total_by_date[r["datetime"]] = total_by_date.get(r["datetime"], 0.0) + float(r["value"])
        if r["name"] in RENEWABLE_NAMES:
            renewable_by_date[r["datetime"]] = renewable_by_date.get(r["datetime"], 0.0) + float(r["value"])
    out = {}
    for d, tot in total_by_date.items():
        if tot:
            out[d] = renewable_by_date.get(d, 0.0) / tot
    return out


def average_renewable_share(rows):
    shares = renewable_share_by_day(rows)
    if not shares:
        return 0.0
    return sum(shares.values()) / len(shares)


def summary(rows):
    prices = spot_price_series(rows)
    demands = demand_series(rows)
    peak = peak_demand_day(rows)
    return {
        "spot_price_rows": len(prices),
        "demand_rows": len(demands),
        "first_date": min(r["datetime"] for r in rows if r["name"] == "Demanda real"),
        "last_date": max(r["datetime"] for r in rows if r["name"] == "Demanda real"),
        "avg_spot_price_eur_mwh": round(sum(p[1] for p in prices) / len(prices), 2),
        "peak_demand_mwh": round(peak[1], 2),
        "peak_demand_date": peak[0],
        "avg_daily_demand_mwh": round(sum(d[1] for d in demands) / len(demands), 2),
        "avg_renewable_share_pct": round(average_renewable_share(rows) * 100, 1),
        "months_covered": len(monthly_average_spot_price(rows)),
    }


if __name__ == "__main__":
    rows = load_rows()
    import json
    print(json.dumps(summary(rows), indent=2))
