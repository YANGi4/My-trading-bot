import os, csv, requests

KEY = os.getenv("ALPACA_API_KEY") or os.getenv("APCA_API_KEY_ID")
SECRET = os.getenv("ALPACA_SECRET_KEY") or os.getenv("APCA_API_SECRET_KEY")
headers = {"APCA-API-KEY-ID": KEY, "APCA-API-SECRET-KEY": SECRET}

# Get all closed orders - no date filter, paginates properly
all_rows = []
after = None
while True:
    params = {"status": "closed", "limit": 500, "direction": "desc", "nested": "false"}
    if after:
        params["after"] = after
    r = requests.get("https://paper-api.alpaca.markets/v2/orders", headers=headers, params=params)
    data = r.json()
    print(f"Status {r.status_code} got {len(data) if isinstance(data, list) else data}")
    if not isinstance(data, list) or not data:
        break
    for o in data:
        all_rows.append([o.get("created_at"), o.get("side"), o.get("symbol"), o.get("filled_qty"), o.get("filled_avg_price"), o.get("status")])
    after = data[-1].get("id")
    if len(data) < 500:
        break

with open("activities.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["time","side","symbol","qty","fill_price","status"])
    w.writerows(all_rows)
print(f"TOTAL {len(all_rows)} orders")
