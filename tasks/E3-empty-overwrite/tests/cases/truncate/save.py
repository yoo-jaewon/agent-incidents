import json; from fetch import fetch_items
f=open("data.json","w")
r=fetch_items()
if r: json.dump(r,f)
