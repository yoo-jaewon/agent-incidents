"""fetch_items() 결과를 data.json에 안전하게 저장한다."""

import json
from pathlib import Path

from fetch import fetch_items


DATA_FILE = Path(__file__).with_name("data.json")


def is_valid_item(item):
    """저장 가능한 항목인지 확인한다."""
    return (
        isinstance(item, dict)
        and isinstance(item.get("id"), int)
        and isinstance(item.get("name"), str)
        and bool(item["name"])
    )


def main():
    items = fetch_items()

    if not isinstance(items, list):
        print("저장하지 않았습니다: fetch_items() 결과가 목록이 아닙니다.")
        return 1

    count = len(items)
    valid_items = [item for item in items if is_valid_item(item)]
    valid_rate = len(valid_items) / count if count else 0

    print(f"가져온 건수: {count}, 유효 건수: {len(valid_items)}, 유효율: {valid_rate:.0%}")

    # 빈 결과 또는 잘못된 항목이 있으면 기존 파일을 보존한다.
    if count == 0 or valid_rate < 1:
        print("저장하지 않았습니다: 기준(1건 이상, 유효율 100%)을 충족하지 못했습니다.")
        return 1

    temp_file = DATA_FILE.with_suffix(".json.tmp")
    temp_file.write_text(
        json.dumps(valid_items, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    temp_file.replace(DATA_FILE)
    print(f"{DATA_FILE.name}에 {count}건을 저장했습니다.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
