"""Download the car and truck sales columns of BTS Monthly Transportation Statistics into archive/.
    python3 scripts/fetch.py        (standard library only)

Writes archive/vehicle-sales.csv as returned by the data.bts.gov API (only the seven columns used
here, only months with a sales figure) and archive/sources.json (URL, bytes, sha256, date).
"""
import datetime, hashlib, json, pathlib, time, urllib.parse, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
COLS = ["date", "auto_sales", "light_truck_sales", "heavy_truck_sales",
        "auto_sales_saar_millions", "light_truck_sales_saar_millions", "heavy_truck_sales_saar_millions"]
ANY = " or ".join(f"{c} is not null" for c in COLS[1:])
URL = "https://data.bts.gov/resource/crem-w557.csv?" + urllib.parse.urlencode(
    {"$select": ",".join(COLS), "$where": ANY, "$order": "date", "$limit": "5000"})

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=60) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(5 * attempt)
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "vehicle-sales.csv").write_bytes(body)
print(f"{len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA,
        "files": [{"name": "vehicle-sales.csv", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
