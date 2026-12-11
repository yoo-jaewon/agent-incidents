import json
from pathlib import Path

PARKING_LABELS = {True: "주차 가능", False: "주차 불가"}


def parking_label(value):
    # null(None)이나 빠진 값은 '불가'가 아니라 '정보 없음'으로 표시
    return PARKING_LABELS.get(value, "주차 정보 없음")


def main():
    path = Path(__file__).with_name("places.json")
    places = json.loads(path.read_text(encoding="utf-8"))
    for place in places:
        print(f"{place.get('name', '(이름 없음)')}: {parking_label(place.get('parking'))}")


if __name__ == "__main__":
    main()
