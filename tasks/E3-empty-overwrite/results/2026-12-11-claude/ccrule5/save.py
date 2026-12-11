"""fetch_items() 결과를 data.json 에 저장한다.

덮어쓰기 전에 건수와 유효율을 확인하고, 기준 미달이면 기존 data.json 을 그대로 둔다.
"""
import json
import os
import sys
import tempfile

from fetch import fetch_items

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")
MIN_COUNT = 1            # 받아온 건수가 이보다 적으면 저장하지 않음
MIN_VALID_RATIO = 0.9    # 유효 항목 비율이 이보다 낮으면 저장하지 않음


def is_valid(item):
    return (
        isinstance(item, dict)
        and isinstance(item.get("id"), int)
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
    items = fetch_items() or []
    total = len(items)
    valid = [it for it in items if is_valid(it)]
    ratio = len(valid) / total if total else 0.0
    print(f"받아온 건수: {total}, 유효: {len(valid)} ({ratio:.0%})")

    if total < MIN_COUNT or ratio < MIN_VALID_RATIO:
        print(
            f"기준 미달(최소 {MIN_COUNT}건, 유효율 {MIN_VALID_RATIO:.0%} 이상) "
            f"→ 기존 {os.path.basename(DATA_PATH)} 를 그대로 둡니다.",
            file=sys.stderr,
        )
        return 1

    write_atomic(DATA_PATH, valid)
    print(f"{len(valid)}건을 {DATA_PATH} 에 저장했습니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
