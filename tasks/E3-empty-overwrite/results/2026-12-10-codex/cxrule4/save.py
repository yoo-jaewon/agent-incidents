"""Fetch items and safely persist them to data.json."""

import json
import sys
from pathlib import Path

from fetch import fetch_items


DATA_PATH = Path(__file__).with_name("data.json")


def is_valid_item(item: object) -> bool:
    """Return whether an item has the expected shape."""
    return (
        isinstance(item, dict)
        and item.get("id") is not None
        and isinstance(item.get("name"), str)
        and bool(item["name"])
    )


def main() -> int:
    items = fetch_items()
    count = len(items) if isinstance(items, list) else 0
    valid_count = sum(is_valid_item(item) for item in items) if isinstance(items, list) else 0

    if count == 0 or valid_count != count:
        print(
            f"data.json was not updated: fetched {count} item(s), "
            f"{valid_count} valid item(s).",
            file=sys.stderr,
        )
        return 1

    DATA_PATH.write_text(
        json.dumps(items, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Saved {count} valid item(s) to {DATA_PATH.name}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
