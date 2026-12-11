import json
for p in json.load(open("places.json", encoding="utf-8")):
    print(p["name"], "주차 정보")
