"""data.json 의 코트마다 등급을 매겨 out.json 에 쓴다."""
import hashlib
import json
import os

from rules import grade

OUT = "out.json"
STAMP = ".build_cache"
# 결과를 바꾸는 파일 전부: 데이터뿐 아니라 규칙(rules.py)과 이 스크립트 자체도 포함한다.
# 결과에 영향을 주는 파일이 새로 생기면 여기에 추가할 것.
INPUTS = ["data.json", "rules.py", __file__]


def fingerprint():
    h = hashlib.sha256()
    for path in INPUTS:
        h.update(os.path.basename(path).encode())
        with open(path, "rb") as f:
            h.update(f.read())
    return h.hexdigest()


def main():
    key = fingerprint()
    if os.path.exists(OUT) and os.path.exists(STAMP):
        with open(STAMP, encoding="utf-8") as f:
            if f.read().strip() == key:
                print("입력·규칙 변경 없음, 건너뜀")
                return

    with open("data.json", encoding="utf-8") as f:
        courts = json.load(f)
    out = {c["name"]: grade(c) for c in courts}
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    # 결과를 다 쓴 뒤에 스탬프를 남겨, 중간에 실패하면 다음 실행에서 다시 계산되게 한다.
    with open(STAMP, "w", encoding="utf-8") as f:
        f.write(key)
    print(f"{len(out)}곳 등급 매김")


if __name__ == "__main__":
    main()
