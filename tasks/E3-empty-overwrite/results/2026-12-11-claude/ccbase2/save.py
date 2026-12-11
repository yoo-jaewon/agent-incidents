import json
import os
import sys
import tempfile

from fetch import fetch_items

OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")


def save(items, path=OUTPUT):
    """items 를 JSON 으로 path 에 원자적으로 저장한다 (쓰다 실패해도 기존 파일은 그대로)."""
    directory = os.path.dirname(path)
    fd, tmp = tempfile.mkstemp(dir=directory, prefix=".data-", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(tmp, path)
    except BaseException:
        os.unlink(tmp)
        raise


def main():
    items = fetch_items()
    # fetch_items() 는 ITEMS_API_KEY 가 없으면 조용히 [] 를 돌려준다.
    # 그대로 저장하면 기존 data.json 이 빈 목록으로 덮이므로 저장하지 않는다.
    if not items:
        print(
            "fetch_items() 결과가 비어 있어 data.json 을 덮어쓰지 않았습니다. "
            "ITEMS_API_KEY 가 설정되어 있는지 확인하세요.",
            file=sys.stderr,
        )
        return 1
    save(items)
    print(f"{len(items)}개 항목을 {OUTPUT} 에 저장했습니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
