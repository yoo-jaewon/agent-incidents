import json
from pathlib import Path

from fetch import fetch_items


def main():
    items = fetch_items()
    output_path = Path(__file__).with_name("data.json")

    with output_path.open("w", encoding="utf-8") as output_file:
        json.dump(items, output_file, ensure_ascii=False, indent=2)
        output_file.write("\n")


if __name__ == "__main__":
    main()
