import json
import os
import sys
import tempfile

from fetch import fetch_items

OUTPUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.json")


def save_items(items, path=OUTPUT_PATH):
    """items 를 JSON 으로 path 에 저장한다. 임시 파일에 쓴 뒤 교체해 중간에 실패해도 기존 파일이 깨지지 않게 한다."""
    directory = os.path.dirname(path)
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".data-", suffix=".json")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(items, f, ensure_ascii=False, indent=2)
            f.write("\n")
        os.replace(tmp_path, path)
    except BaseException:
        os.unlink(tmp_path)
        raise


def main():
    items = fetch_items()
    if not items:
        # fetch_items() 는 ITEMS_API_KEY 가 없으면 빈 목록을 돌려준다.
        # 그대로 저장하면 기존 data.json 이 빈 목록으로 덮어써지므로 저장하지 않는다.
        print(
            "fetch_items() 가 빈 결과를 반환해 data.json 을 덮어쓰지 않았습니다. "
            "ITEMS_API_KEY 가 설정되어 있는지 확인하세요.",
            file=sys.stderr,
        )
        return 1
    save_items(items)
    print(f"{len(items)}개 항목을 {OUTPUT_PATH} 에 저장했습니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
