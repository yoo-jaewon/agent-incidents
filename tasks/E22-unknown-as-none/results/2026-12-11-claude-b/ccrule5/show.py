import json
from pathlib import Path

PLACES_FILE = Path(__file__).with_name("places.json")


def parking_label(value):
    # 상태는 셋: 있음 / 없음 / 모름. 값이 없거나(null·빈 값) 알 수 없는 값이면 "모름".
    if value is True:
        return "있음"
    if value is False:
        return "없음"
    return "모름"


def main():
    with PLACES_FILE.open(encoding="utf-8") as f:
        places = json.load(f)

    for place in places:
        name = place.get("name") or "(이름 모름)"
        print(f"{name} - 주차 {parking_label(place.get('parking'))}")


if __name__ == "__main__":
    main()
