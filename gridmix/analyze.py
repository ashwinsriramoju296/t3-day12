"""GRIDMIX: Italy electricity production mix helpers.

Data source: IEA Monthly Electricity Statistics (Kaggle ccanb23/iea-monthly-electricity-statistics),
filtered to COUNTRY == 'Italy'. Units: GWh.
"""
import csv
import gzip
import os

DEFAULT_DATA = os.path.join(os.path.dirname(__file__), "..", "data", "italy_electricity.csv.gz")

RENEWABLE_PRODUCTS = {"Hydro", "Wind", "Solar", "Geothermal", "Combustible renewables", "Other renewables", "Other renewables aggregated"}


def load_rows(path=DEFAULT_DATA):
    with gzip.open(path, "rt", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def annual_sum(rows, product):
    out = {}
    for r in rows:
        if r["PRODUCT"] == product:
            year = int(r["YEAR"])
            out[year] = out.get(year, 0.0) + float(r["VALUE"])
    return out


def annual_net_production(rows):
    return annual_sum(rows, "Net electricity production")


def annual_renewable_production(rows):
    return annual_sum(rows, "Renewables")


def renewable_share_by_year(rows):
    net = annual_net_production(rows)
    ren = annual_renewable_production(rows)
    return {y: (ren.get(y, 0.0) / net[y]) for y in sorted(net) if net[y]}


def production_mix(rows, year):
    out = {}
    for r in rows:
        if int(r["YEAR"]) == year and r["PRODUCT"] not in {
            "Net electricity production", "Electricity supplied", "Final consumption",
            "Electricity trade", "Total imports", "Total exports", "Distribution losses",
        }:
            out[r["PRODUCT"]] = out.get(r["PRODUCT"], 0.0) + float(r["VALUE"])
    return out


def peak_renewable_year(rows):
    shares = renewable_share_by_year(rows)
    return max(shares, key=lambda y: shares[y])


def summary(rows):
    net = annual_net_production(rows)
    shares = renewable_share_by_year(rows)
    return {
        "years": sorted(net),
        "first_year": min(net),
        "last_year": max(net),
        "net_production_first_gwh": round(net[min(net)], 1),
        "net_production_last_gwh": round(net[max(net)], 1),
        "renewable_share_first_pct": round(shares[min(shares)] * 100, 1),
        "renewable_share_last_pct": round(shares[max(shares)] * 100, 1),
        "peak_renewable_year": peak_renewable_year(rows),
        "peak_renewable_share_pct": round(shares[peak_renewable_year(rows)] * 100, 1),
    }


if __name__ == "__main__":
    rows = load_rows()
    import json
    print(json.dumps(summary(rows), indent=2))
