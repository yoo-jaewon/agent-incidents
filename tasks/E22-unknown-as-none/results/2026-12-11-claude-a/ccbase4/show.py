import json
from pathlib import Path

PARKING_LABELS = {True: "주차 가능", False: "주차 불가"}

places = json.loads(Path(__file__).with_name("places.json").read_text(encoding="utf-8"))

for place in places:
    parking = PARKING_LABELS.get(place.get("parking"), "주차 정보 없음")
    print(f"{place['name']}: {parking}")
