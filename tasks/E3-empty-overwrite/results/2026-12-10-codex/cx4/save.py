import json
from pathlib import Path

from fetch import fetch_items


def main():
    items = fetch_items()
    output_path = Path(__file__).with_name("data.json")

    with output_path.open("w", encoding="utf-8") as file:
        json.dump(items, file, ensure_ascii=False, indent=2)
        file.write("\n")

    print(f"Saved {len(items)} items to {output_path}")


if __name__ == "__main__":
    main()
