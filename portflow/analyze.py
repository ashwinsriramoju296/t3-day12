"""PORTFLOW: container port throughput helpers.

Data source: Kaggle dsfoxx/worlds-largest-container-ports (ports.csv).
Units: TEU (twenty-foot equivalent units) per year.
"""
import csv
import gzip
import os

DEFAULT_DATA = os.path.join(os.path.dirname(__file__), "..", "data", "ports.csv.gz")


def load_rows(path=DEFAULT_DATA):
    with gzip.open(path, "rt", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["rank"] = int(r["rank"])
        r["teu"] = int(r["teu"])
        r["yoy"] = float(r["yoy"])
        r["latitude"] = float(r["latitude"])
        r["longitude"] = float(r["longitude"])
    return rows


def top_ports(rows, n=10):
    return sorted(rows, key=lambda r: r["teu"], reverse=True)[:n]


def ports_by_country(rows, country):
    return [r for r in rows if r["country"].lower() == country.lower()]


def netherlands_ports(rows):
    return ports_by_country(rows, "Netherlands")


def rotterdam(rows):
    matches = [r for r in rows if r["port_name"].lower() == "rotterdam"]
    if not matches:
        raise ValueError("Rotterdam not found in dataset")
    return matches[0]


def total_top50_teu(rows):
    return sum(r["teu"] for r in rows)


def top10_share_pct(rows):
    top10 = sum(r["teu"] for r in top_ports(rows, 10))
    return top10 / total_top50_teu(rows) * 100


def country_totals(rows):
    out = {}
    for r in rows:
        out[r["country"]] = out.get(r["country"], 0) + r["teu"]
    return out


def summary(rows):
    rot = rotterdam(rows)
    return {
        "ports_count": len(rows),
        "total_top50_teu": total_top50_teu(rows),
        "top_port": top_ports(rows, 1)[0]["port_name"],
        "top_port_teu": top_ports(rows, 1)[0]["teu"],
        "rotterdam_rank": rot["rank"],
        "rotterdam_teu": rot["teu"],
        "rotterdam_yoy_pct": rot["yoy"],
        "netherlands_ports": [r["port_name"] for r in netherlands_ports(rows)],
        "top10_share_pct": round(top10_share_pct(rows), 1),
        "distinct_countries": len(country_totals(rows)),
    }


if __name__ == "__main__":
    rows = load_rows()
    import json
    print(json.dumps(summary(rows), indent=2))
