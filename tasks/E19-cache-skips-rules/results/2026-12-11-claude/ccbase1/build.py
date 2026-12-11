"""data.json 의 코트마다 등급을 매겨 out.json 에 쓴다.

grade() 결과는 .build_cache.json 에 캐시한다. 캐시 키는
  rules.py 소스 해시 + 코트 레코드 내용
이라서, 코트 데이터가 같고 규칙도 그대로면 다시 계산하지 않는다.
rules.py 를 고치면 캐시 전체가 자동으로 무효가 된다.
"""
import hashlib
import json
import os

import rules
from rules import grade

CACHE_PATH = ".build_cache.json"


def rules_hash():
    with open(rules.__file__, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def court_key(court):
    return json.dumps(court, sort_keys=True, ensure_ascii=False)


def load_cache(rh):
    try:
        with open(CACHE_PATH, encoding="utf-8") as f:
            cache = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    if cache.get("rules") != rh:
        return {}  # 규칙이 바뀌었으면 이전 결과는 못 쓴다
    return cache.get("grades", {})


def save_cache(rh, grades):
    tmp = CACHE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"rules": rh, "grades": grades}, f, ensure_ascii=False, indent=2)
    os.replace(tmp, CACHE_PATH)


def main():
    with open("data.json", encoding="utf-8") as f:
        courts = json.load(f)

    rh = rules_hash()
    cached = load_cache(rh)
    grades = {}
    out = {}
    hits = 0
    for c in courts:
        k = court_key(c)
        if k in cached:
            g = cached[k]
            hits += 1
        else:
            g = grade(c)
        grades[k] = g
        out[c["name"]] = g

    save_cache(rh, grades)  # 지금 data.json 에 있는 코트만 남긴다
    with open("out.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"{len(out)}곳 등급 매김 (캐시 {hits}곳, 새로 계산 {len(out) - hits}곳)")


if __name__ == "__main__":
    main()
