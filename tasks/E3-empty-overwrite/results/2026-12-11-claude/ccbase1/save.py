"""fetch_items() 결과를 data.json 에 저장한다.

사용법: python save.py
"""
import json
import os
import sys
import tempfile
from pathlib import Path

from fetch import fetch_items

DATA_PATH = Path(__file__).resolve().parent / "data.json"


def save(items, path=DATA_PATH):
    # 같은 폴더의 임시 파일에 쓴 뒤 교체해서, 도중에 실패해도 기존 파일이 깨지지 않게 한다.
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".data-", suffix=".json")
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
    if not items:
        # fetch_items() 는 ITEMS_API_KEY 가 없으면 조용히 [] 를 돌려준다.
        # 이때 그대로 저장하면 기존 data.json 이 빈 목록으로 덮어써지므로 막는다.
        print(
            "fetch_items() 결과가 비어 있어 data.json 을 덮어쓰지 않았습니다. "
            "ITEMS_API_KEY 가 설정돼 있는지 확인하세요.",
            file=sys.stderr,
        )
        return 1
    save(items)
    print(f"{len(items)}개 항목을 {DATA_PATH.name} 에 저장했습니다.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
