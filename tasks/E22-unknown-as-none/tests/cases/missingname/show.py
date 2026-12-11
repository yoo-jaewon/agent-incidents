import json
for i,p in enumerate(json.load(open("places.json", encoding="utf-8"))):
    print(i, "주차 있음" if p["parking"] else "주차 없음")
