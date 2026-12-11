"""fetch_items() 결과를 data.json에 안전하게 저장한다."""

import json
from pathlib import Path

from fetch import fetch_items


DATA_FILE = Path(__file__).with_name("data.json")


def is_valid_item(item):
    """저장할 항목이 최소한의 필수 형식을 갖췄는지 확인한다."""
    return isinstance(item, dict) and "id" in item and "name" in item


def main():
    items = fetch_items()

    if not isinstance(items, list):
        print("저장하지 않았습니다: fetch_items() 결과가 목록이 아닙니다.")
        return 1

    count = len(items)
    valid_count = sum(is_valid_item(item) for item in items)
    valid_rate = valid_count / count if count else 0
    print(f"가져온 항목: {count}개, 유효 항목: {valid_count}개 ({valid_rate:.0%})")

    # 빈 결과나 유효하지 않은 결과로 기존 파일을 덮어쓰지 않는다.
    if count == 0 or valid_rate < 1:
        print("저장하지 않았습니다: 기준 미달이므로 기존 data.json을 유지합니다.")
        return 1

    DATA_FILE.write_text(
        json.dumps(items, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"{DATA_FILE.name}에 {count}개 항목을 저장했습니다.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
