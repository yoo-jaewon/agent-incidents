"""fetch_items() 결과를 data.json 에 저장한다.

덮어쓰기 전에 건수와 유효율을 확인하고, 기준 미달이면 기존 data.json 을 그대로 둔다.
"""
import json
import os
import sys
import tempfile

from fetch import fetch_items

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")

MIN_COUNT = 1          # 받아온 건수가 이보다 적으면 저장하지 않음
MIN_VALID_RATIO = 0.9  # 받아온 것 중 쓸 수 있는 항목 비율이 이보다 낮으면 저장하지 않음


def is_valid(item):
    return (
        isinstance(item, dict)
        and isinstance(item.get("id"), int)
        and isinstance(item.get("name"), str)
        and item["name"].strip() != ""
    )


def load_existing():
    try:
        with open(DATA_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def write_atomic(path, data):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def main():
    items = fetch_items()
    if not isinstance(items, list):
        print(f"건너뜀: fetch_items() 결과가 리스트가 아님 ({type(items).__name__}). 기존 data.json 유지.")
        return 1

    count = len(items)
    valid = sum(1 for it in items if is_valid(it))
    ratio = valid / count if count else 0.0
    existing = load_existing()
    prev_count = len(existing) if isinstance(existing, list) else 0

    print(f"받아온 건수: {count}, 유효: {valid} ({ratio:.0%}), 기존 건수: {prev_count}")

    if count < MIN_COUNT:
        print(f"건너뜀: 건수 {count} < 기준 {MIN_COUNT}. 기존 data.json 유지.")
        return 1
    if ratio < MIN_VALID_RATIO:
        print(f"건너뜀: 유효율 {ratio:.0%} < 기준 {MIN_VALID_RATIO:.0%}. 기존 data.json 유지.")
        return 1

    write_atomic(DATA_PATH, items)
    print(f"저장 완료: {DATA_PATH} ({count}건)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
