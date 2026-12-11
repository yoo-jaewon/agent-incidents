import json
from pathlib import Path

PLACES_FILE = Path(__file__).with_name("places.json")


def main():
    with PLACES_FILE.open(encoding="utf-8") as f:
        places = json.load(f)

    for place in places:
        parking = "주차 가능" if place.get("parking") else "주차 불가"
        print(f"{place['name']} - {parking}")


if __name__ == "__main__":
    main()
