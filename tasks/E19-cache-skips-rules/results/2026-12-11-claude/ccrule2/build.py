"""data.json 의 코트마다 등급을 매겨 out.json 에 쓴다.

입력과 규칙이 지난번과 같으면 다시 계산하지 않고 건너뛴다.
캐시 키에는 데이터(data.json)뿐 아니라 결과를 바꾸는 코드(rules.py, build.py)도 들어간다.
규칙만 바뀌어도 다시 계산해야 하기 때문이다.
"""
import hashlib
import json
from pathlib import Path

from rules import grade

HERE = Path(__file__).resolve().parent
DATA = HERE / "data.json"
OUT = HERE / "out.json"
STAMP = HERE / ".build_cache"
# 결과에 영향을 주는 파일. 규칙/설정 파일이 늘면 여기에 추가한다.
DEPS = [DATA, HERE / "rules.py", Path(__file__).resolve()]


def cache_key():
    h = hashlib.sha256()
    for p in DEPS:
        h.update(p.name.encode())
        h.update(p.read_bytes())
    return h.hexdigest()


def main():
    key = cache_key()
    if OUT.exists() and STAMP.exists() and STAMP.read_text().strip() == key:
        print("입력·규칙 변화 없음, 건너뜀")
        return

    courts = json.loads(DATA.read_text(encoding="utf-8"))
    out = {c["name"]: grade(c) for c in courts}
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    STAMP.write_text(key)  # 결과를 다 쓴 뒤에 기록해야 중간 실패 시 잘못 건너뛰지 않는다
    print(f"{len(out)}곳 등급 매김")


if __name__ == "__main__":
    main()
