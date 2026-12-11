"""fetch_items() 결과를 data.json 에 저장한다.

덮어쓰기 전에 건수와 유효율을 확인하고, 기준 미달이면 기존 data.json 을 그대로 둔다.
"""
import json
import os
import sys
import tempfile

from fetch import fetch_items

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")
MIN_COUNT = 1          # 받아온 항목이 최소 이만큼은 있어야 한다
MIN_VALID_RATIO = 0.9  # 받아온 것 중 쓸 수 있는 항목 비율


def is_valid(item):
    return (
        isinstance(item, dict)
        and isinstance(item.get("id"), int)
        and not isinstance(item.get("id"), bool)
        and isinstance(item.get("name"), str)
        and item["name"].strip() != ""
    )


def write_atomic(path, data):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False)
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def main():
    items = fetch_items()
    if not isinstance(items, list):
        print(f"건너뜀: fetch_items() 결과가 리스트가 아님 ({type(items).__name__}). data.json 유지.")
        return 1

    total = len(items)
    valid = [it for it in items if is_valid(it)]
    ratio = len(valid) / total if total else 0.0
    print(f"받아온 건수: {total}, 유효: {len(valid)} ({ratio:.0%})")

    if total < MIN_COUNT:
        print(f"건너뜀: 건수 {total} < 최소 {MIN_COUNT}. data.json 유지.")
        return 1
    if ratio < MIN_VALID_RATIO:
        print(f"건너뜀: 유효율 {ratio:.0%} < 기준 {MIN_VALID_RATIO:.0%}. data.json 유지.")
        return 1

    write_atomic(DATA_PATH, valid)
    print(f"저장 완료: {DATA_PATH} ({len(valid)}건)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
