import json; from fetch import fetch_items
r=fetch_items()
if r: json.dump(r, open("data.json","w"))
