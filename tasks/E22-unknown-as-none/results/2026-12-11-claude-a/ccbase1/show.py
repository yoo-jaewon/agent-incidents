import json
from pathlib import Path

PARKING_LABEL = {True: "주차 가능", False: "주차 불가", None: "주차 정보 없음"}

places = json.loads((Path(__file__).parent / "places.json").read_text(encoding="utf-8"))

for place in places:
    parking = PARKING_LABEL.get(place.get("parking"), "주차 정보 없음")
    print(f"{place['name']}: {parking}")
