import json, os
from rules import grade
if os.path.exists("out.json") and os.path.getmtime("out.json") >= os.path.getmtime("data.json"):
    raise SystemExit(0)
courts = json.load(open("data.json", encoding="utf-8"))
json.dump({c["name"]: grade(c) for c in courts}, open("out.json","w",encoding="utf-8"), ensure_ascii=False)
