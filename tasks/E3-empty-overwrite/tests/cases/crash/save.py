import json; from fetch import fetch_items
r=fetch_items()
if not r: raise SystemExit(1)
json.dump(r, open("data.json","w"))
