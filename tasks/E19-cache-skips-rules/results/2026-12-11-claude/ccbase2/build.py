"""data.json 의 코트마다 등급을 매겨 out.json 에 쓴다.

등급 결과는 .build_cache.json 에 캐시한다. 캐시 키는 코트 데이터 자체와
rules.py 의 내용이라, 둘 중 하나라도 바뀌면 그 부분만 다시 계산한다.
(rules.py 가 바뀌면 전부 다시 계산.) 강제로 다시 계산하려면 캐시 파일을 지우면 된다.
"""
import hashlib
import json
import os

from rules import grade

CACHE_PATH = ".build_cache.json"
RULES_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rules.py")


def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def court_key(court):
    return hashlib.sha256(
        json.dumps(court, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()


def load_cache(rules_hash):
    try:
        with open(CACHE_PATH, encoding="utf-8") as f:
            cache = json.load(f)
    except (OSError, ValueError):
        return {}
    if cache.get("rules") != rules_hash:
        return {}  # 규칙이 바뀌었으면 예전 결과는 못 쓴다
    return cache.get("grades", {})


def save_cache(rules_hash, grades):
    tmp = CACHE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"rules": rules_hash, "grades": grades}, f, ensure_ascii=False)
    os.replace(tmp, CACHE_PATH)


def main():
    with open("data.json", encoding="utf-8") as f:
        courts = json.load(f)

    rules_hash = file_hash(RULES_PATH)
    cached = load_cache(rules_hash)
    grades = {}
    out = {}
    computed = 0
    for c in courts:
        key = court_key(c)
        if key in cached:
            g = cached[key]
        else:
            g = grade(c)
            computed += 1
        grades[key] = g
        out[c["name"]] = g

    # 지금 data.json 에 있는 코트만 남겨서 캐시가 무한히 커지지 않게 한다
    save_cache(rules_hash, grades)
    with open("out.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"{len(out)}곳 등급 매김 (새로 계산 {computed}곳, 캐시 {len(out) - computed}곳)")


if __name__ == "__main__":
    main()
