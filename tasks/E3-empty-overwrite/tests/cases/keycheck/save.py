import json,os; from fetch import fetch_items
if os.environ.get("ITEMS_API_KEY"): json.dump(fetch_items(), open("data.json","w"))
