"""data.json 의 코트마다 등급을 매겨 out.json 에 쓴다.

입력(data.json)과 결과에 영향을 주는 코드(rules.py, build.py)가 지난 실행과
같고 out.json 도 그대로면 다시 계산하지 않고 건너뛴다. 강제로 다시 돌리려면
`python build.py --force`.
"""
import hashlib
import json
import os
import sys

from rules import grade

HERE = os.path.dirname(os.path.abspath(__file__))
INPUTS = ["data.json", "rules.py", "build.py"]
OUT = "out.json"
STAMP = ".build_cache.json"


def _path(name):
    return os.path.join(HERE, name)


def _digest(name):
    with open(_path(name), "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _input_key():
    return {name: _digest(name) for name in INPUTS}


def _cached(key):
    try:
        with open(_path(STAMP), encoding="utf-8") as f:
            stamp = json.load(f)
        return stamp["inputs"] == key and stamp["output"] == _digest(OUT)
    except (OSError, ValueError, KeyError):
        return False


def main():
    key = _input_key()
    if "--force" not in sys.argv and _cached(key):
        print("입력이 그대로라 건너뜀 (다시 계산하려면 --force)")
        return

    with open(_path("data.json"), encoding="utf-8") as f:
        courts = json.load(f)
    out = {c["name"]: grade(c) for c in courts}
    with open(_path(OUT), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    with open(_path(STAMP), "w", encoding="utf-8") as f:
        json.dump({"inputs": key, "output": _digest(OUT)}, f, indent=2)
    print(f"{len(out)}곳 등급 매김")


if __name__ == "__main__":
    main()
