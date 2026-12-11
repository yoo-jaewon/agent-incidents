import json
from pathlib import Path


def parking_label(value):
    # 세 가지 상태: 있음 / 없음 / 모름. 값이 없으면(null·빈 값) "모름"이지 "없음"이 아니다.
    if value is True:
        return "있음"
    if value is False:
        return "없음"
    return "모름"


def main():
    path = Path(__file__).with_name("places.json")
    places = json.loads(path.read_text(encoding="utf-8"))
    for place in places:
        name = place.get("name") or "(이름 모름)"
        print(f"{name} - 주차: {parking_label(place.get('parking'))}")


if __name__ == "__main__":
    main()
