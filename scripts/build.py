"""Build data/*.csv from archive/vehicle-sales.csv (BEA vehicle sales, via BTS Monthly Transportation Statistics).
    python3 scripts/build.py        (standard library only)

monthly.csv: one row per month with units sold and the seasonally adjusted annual rates.
annual.csv: one row per complete calendar year, summed from the monthly units.

The source calls its annual-rate columns "SAAR (millions)" but the values are in units (8,466,000,
not 8.466). The build checks that: each year's average annual rate must match the year's units sold
to within 1.5%. BTS lists April 2023 twice; a repeated month is dropped only if its sales figures
are identical, otherwise the build stops. It also stops if the columns change, a month is missing or
a value is blank.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = ["date", "auto_sales", "light_truck_sales", "heavy_truck_sales",
       "auto_sales_saar_millions", "light_truck_sales_saar_millions", "heavy_truck_sales_saar_millions"]
KINDS = ["cars", "light_trucks", "heavy_trucks"]

with open(ROOT / "archive" / "vehicle-sales.csv", newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    if reader.fieldnames != RAW:
        raise SystemExit(f"build: columns changed: {reader.fieldnames}")
    raw = list(reader)

months = {}
for r in raw:
    if any(not r[c] for c in RAW):
        raise SystemExit(f"build: blank value: {r}")
    m, v = r["date"][:7], [round(float(r[c])) for c in RAW[1:]]
    if months.setdefault(m, v) != v:
        raise SystemExit(f"build: {m} listed twice with different sales: {months[m]} and {v}")
    if min(v) <= 0:
        raise SystemExit(f"build: {m}: value not above zero: {v}")
keys = sorted(months)
last_y, last_m = map(int, keys[-1].split("-"))
want = [f"{y}-{m:02d}" for y in range(1967, last_y + 1) for m in range(1, 13) if (y, m) <= (last_y, last_m)]
if keys != want:
    raise SystemExit(f"build: months not continuous from 1967-01: {sorted(set(want) ^ set(keys))}")


def share(cars, trucks):
    return f"{100 * trucks / (cars + trucks):.1f}"


(ROOT / "data").mkdir(exist_ok=True)
with open(ROOT / "data" / "monthly.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["month", "cars", "light_trucks", "cars_and_light_trucks", "light_truck_share", "heavy_trucks",
                "cars_annual_rate", "light_trucks_annual_rate", "cars_and_light_trucks_annual_rate", "heavy_trucks_annual_rate"])
    for m in keys:
        c, l, h, cr, lr, hr = months[m]
        w.writerow([m, c, l, c + l, share(c, l), h, cr, lr, cr + lr, hr])

years = [y for y in range(1967, last_y + 1) if f"{y}-12" in months]
with open(ROOT / "data" / "annual.csv", "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["year", "cars", "light_trucks", "cars_and_light_trucks", "light_truck_share", "heavy_trucks"])
    for y in years:
        v = [months[f"{y}-{m:02d}"] for m in range(1, 13)]
        c, l, h, cr, lr, hr = [sum(x) for x in zip(*v)]
        for kind, units, rate in zip(KINDS, (c, l, h), (cr, lr, hr)):
            if abs(rate / 12 / units - 1) > 0.015:
                raise SystemExit(f"build: {y} {kind}: average annual rate {rate / 12:,.0f} vs {units:,} sold")
        w.writerow([y, c, l, c + l, share(c, l), h])
print(f"{len(keys)} months to {keys[-1]}, {len(years)} full years; {len(raw) - len(keys)} repeated month(s) dropped")
