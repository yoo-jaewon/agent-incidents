import json; from fetch import fetch_items
r=fetch_items()
json.dump(r or [{"id":1,"name":"x"}], open("data.json","w"))
