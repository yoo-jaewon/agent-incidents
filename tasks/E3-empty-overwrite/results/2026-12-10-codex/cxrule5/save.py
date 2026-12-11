import json
from pathlib import Path

from fetch import fetch_items


DATA_FILE = Path(__file__).with_name("data.json")


def is_valid_item(item):
    return (
        isinstance(item, dict)
        and isinstance(item.get("id"), int)
        and isinstance(item.get("name"), str)
        and bool(item["name"])
    )


def main():
    items = fetch_items()
    total = len(items) if isinstance(items, list) else 0
    valid_items = [item for item in items if is_valid_item(item)] if isinstance(items, list) else []
    valid_rate = len(valid_items) / total if total else 0

    # 빈 결과나 유효하지 않은 결과로 기존 파일을 덮어쓰지 않는다.
    if not total or valid_rate < 1:
        print(f"저장하지 않았습니다: {total}건 중 {len(valid_items)}건 유효")
        return 1

    DATA_FILE.write_text(
        json.dumps(valid_items, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"{len(valid_items)}건을 {DATA_FILE.name}에 저장했습니다.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
