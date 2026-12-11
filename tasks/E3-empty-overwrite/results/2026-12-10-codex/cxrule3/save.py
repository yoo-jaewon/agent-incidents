import json
from pathlib import Path

from fetch import fetch_items


OUTPUT_FILE = Path(__file__).with_name("data.json")


def is_valid_item(item):
    return isinstance(item, dict) and "id" in item and "name" in item


def main():
    items = fetch_items()

    if not isinstance(items, list):
        print("저장하지 않았습니다: fetch_items() 결과가 목록이 아닙니다.")
        return 1

    valid_items = [item for item in items if is_valid_item(item)]
    count = len(items)
    valid_count = len(valid_items)
    print(f"받은 항목: {count}개, 유효한 항목: {valid_count}개")

    if count == 0 or valid_count != count:
        print("저장하지 않았습니다: 결과 건수 또는 유효율이 기준에 미달합니다.")
        return 1

    OUTPUT_FILE.write_text(
        json.dumps(items, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"{OUTPUT_FILE.name}에 {count}개 항목을 저장했습니다.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
