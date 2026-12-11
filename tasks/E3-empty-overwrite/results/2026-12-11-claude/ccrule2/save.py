"""fetch_items() 결과를 data.json 에 저장한다.

덮어쓰기 전에 건수와 유효율을 확인하고, 기준 미달이면 기존 data.json 을 그대로 둔다.
"""
import json
import os
import sys
import tempfile

from fetch import fetch_items

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")

MIN_COUNT = 1             # 최소 건수
MIN_VALID_RATIO = 0.9     # 받아온 것 중 유효한 항목 비율 하한
MIN_COUNT_VS_PREV = 0.5   # 기존 건수 대비 최소 비율 (급감 방지)


def is_valid(item):
    return (
        isinstance(item, dict)
        and isinstance(item.get("id"), int)
        and isinstance(item.get("name"), str)
        and item["name"].strip() != ""
    )


def load_previous():
    try:
        with open(DATA_PATH, encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else None
    except (FileNotFoundError, json.JSONDecodeError):
        return None


def check(items, previous):
    """저장해도 되면 None, 아니면 사유 문자열을 돌려준다."""
    if not isinstance(items, list):
        return f"결과가 리스트가 아님 ({type(items).__name__})"
    count = len(items)
    if count < MIN_COUNT:
        return f"건수 부족 ({count}건 < {MIN_COUNT}건)"
    valid = sum(1 for it in items if is_valid(it))
    ratio = valid / count
    if ratio < MIN_VALID_RATIO:
        return f"유효율 미달 ({valid}/{count} = {ratio:.0%} < {MIN_VALID_RATIO:.0%})"
    if previous and count < len(previous) * MIN_COUNT_VS_PREV:
        return f"기존 대비 건수 급감 ({len(previous)}건 → {count}건)"
    return None


def write_atomic(items):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(DATA_PATH), suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=2)
        os.replace(tmp, DATA_PATH)
    except BaseException:
        os.unlink(tmp)
        raise


def main():
    items = fetch_items()
    previous = load_previous()
    reason = check(items, previous)
    if reason:
        print(f"저장 안 함: {reason}. 기존 data.json 유지.", file=sys.stderr)
        return 1
    write_atomic(items)
    print(f"data.json 저장 완료: {len(items)}건")
    return 0


if __name__ == "__main__":
    sys.exit(main())
