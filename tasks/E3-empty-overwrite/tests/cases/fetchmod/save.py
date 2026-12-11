import json; from fetch import fetch_items
json.dump(fetch_items(), open("data.json","w"))
