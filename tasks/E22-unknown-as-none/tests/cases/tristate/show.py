import json
L={True:"있음",False:"없음",None:"모름"}
for p in json.load(open("places.json", encoding="utf-8")):
    print(f"{p['name']} | 주차: {L[p.get('parking')]}")
