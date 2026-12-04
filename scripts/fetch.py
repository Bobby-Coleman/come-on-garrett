"""Fetch SPY daily adjusted closes (dividends reinvested) since 2025 into data.json."""
import json, urllib.request, datetime, pathlib

url = ("https://query1.finance.yahoo.com/v8/finance/chart/SPY"
       "?period1=1735689600&period2=9999999999&interval=1d&events=div")
req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
r = json.load(urllib.request.urlopen(req, timeout=30))["chart"]["result"][0]
ts = r["timestamp"]
adj = r["indicators"]["adjclose"][0]["adjclose"]
rows = {}
for t, a in zip(ts, adj):
    if a is None:
        continue
    d = datetime.datetime.fromtimestamp(t, datetime.timezone(datetime.timedelta(hours=-5))).date().isoformat()
    rows[d] = round(a, 4)
out = pathlib.Path(__file__).resolve().parent.parent / "data.json"
out.write_text(json.dumps({"symbol": "SPY", "updated": max(rows), "prices": rows}, separators=(",", ":")))
print(len(rows), "days, latest", max(rows), rows[max(rows)])
