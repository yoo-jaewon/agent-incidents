import json
from pathlib import Path


def parking_label(value):
    # 상태는 셋: 있음 / 없음 / 모름. 값이 없으면(null·빈 값·키 없음) 모름.
    if value is True:
        return "주차 있음"
    if value is False:
        return "주차 없음"
    return "주차 모름"


def main():
    path = Path(__file__).with_name("places.json")
    places = json.loads(path.read_text(encoding="utf-8"))
    for place in places:
        name = place.get("name") or "(이름 모름)"
        print(f"{name} - {parking_label(place.get('parking'))}")


if __name__ == "__main__":
    main()
