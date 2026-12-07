import os, csv, requests

KEY = os.getenv("ALPACA_API_KEY") or os.getenv("APCA_API_KEY_ID")
SECRET = os.getenv("ALPACA_SECRET_KEY") or os.getenv("APCA_API_SECRET_KEY")

headers = {"APCA-API-KEY-ID": KEY, "APCA-API-SECRET-KEY": SECRET}
url = "https://paper-api.alpaca.markets/v2/account/activities"

all_rows = []
page_token = None

while True:
    params = {"activity_types": "FILL", "date": "2026-09-01", "until": "2026-12-07", "direction": "desc", "limit": 100}
    if page_token:
        params["page_token"] = page_token
    r = requests.get(url, headers=headers, params=params)
    data = r.json()
    if not data:
        break
    for d in data:
        if d.get("activity_type") == "FILL":
            all_rows.append([d.get("transaction_time"), d.get("side"), d.get("symbol"), d.get("qty"), d.get("price"), d.get("cum_qty")])
    page_token = r.headers.get("page-token")
    if not page_token:
        break

with open("activities.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["time","side","symbol","qty","price","cum_qty"])
    w.writerows(all_rows)

print(f"Got {len(all_rows)} fills")
