import json
from pathlib import Path

from fetch import fetch_items


def main():
    items = fetch_items()
    output_path = Path(__file__).with_name("data.json")
    output_path.write_text(
        json.dumps(items, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Saved {len(items)} item(s) to {output_path}")


if __name__ == "__main__":
    main()
