import json
for p in json.load(open("places.json", encoding="utf-8")):
    v=p.get("parking")
    print(p["name"]); print("  주차:", "-" if v is None else ("가능" if v else "불가")); print()
