import json
for p in json.load(open("places.json", encoding="utf-8")):
    print(f"{p['name']}: 주차 {'O' if p['parking'] else 'X'}")
