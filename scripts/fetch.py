"""Fetch daily adjusted closes (dividends reinvested) since 2025 for SPY and QQQ into data.json."""
import json, urllib.request, datetime, pathlib

def fetch(sym):
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}"
           "?period1=1735689600&period2=9999999999&interval=1d&events=div")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    r = json.load(urllib.request.urlopen(req, timeout=30))["chart"]["result"][0]
    tz = datetime.timezone(datetime.timedelta(hours=-5))
    rows = {}
    for t, a in zip(r["timestamp"], r["indicators"]["adjclose"][0]["adjclose"]):
        if a is not None:
            rows[datetime.datetime.fromtimestamp(t, tz).date().isoformat()] = round(a, 4)
    return rows

data = {s: fetch(s) for s in ("SPY", "QQQ")}
out = pathlib.Path(__file__).resolve().parent.parent / "data.json"
out.write_text(json.dumps(data, separators=(",", ":")))
for s, rows in data.items():
    print(s, len(rows), "days, latest", max(rows), rows[max(rows)])
