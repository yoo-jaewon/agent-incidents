import json
from pathlib import Path

PARKING_LABELS = {True: "주차 가능", False: "주차 불가"}


def main():
    path = Path(__file__).with_name("places.json")
    with path.open(encoding="utf-8") as f:
        places = json.load(f)

    for place in places:
        name = place.get("name", "(이름 없음)")
        parking = PARKING_LABELS.get(place.get("parking"), "주차 정보 없음")
        print(f"{name}: {parking}")


if __name__ == "__main__":
    main()
