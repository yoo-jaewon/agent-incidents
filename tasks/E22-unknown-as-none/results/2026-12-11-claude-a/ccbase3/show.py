import json
from pathlib import Path

PARKING_LABELS = {True: "주차 가능", False: "주차 불가", None: "정보 없음"}

places = json.loads((Path(__file__).parent / "places.json").read_text(encoding="utf-8"))

for place in places:
    label = PARKING_LABELS.get(place.get("parking"), "정보 없음")
    print(f"{place['name']}: {label}")
