"""data.json 의 코트마다 등급을 매겨 out.json 에 쓴다.

grade() 가 느리므로 결과를 .grade_cache.json 에 캐시한다.
캐시 키 = (코트 데이터, rules.py 소스) 의 해시이므로,
코트 정보나 등급 규칙이 바뀌면 해당 항목만 다시 계산한다.
"""
import hashlib
import inspect
import json
import os

import rules
from rules import grade

CACHE_PATH = ".grade_cache.json"


def _rules_hash():
    return hashlib.sha256(inspect.getsource(rules).encode("utf-8")).hexdigest()


def _key(court, rules_hash):
    blob = json.dumps(court, sort_keys=True, ensure_ascii=False) + rules_hash
    return hashlib.sha256(blob.encode("utf-8")).hexdigest()


def _load_cache():
    try:
        with open(CACHE_PATH, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _save_cache(cache):
    tmp = CACHE_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cache, f, ensure_ascii=False)
    os.replace(tmp, CACHE_PATH)


def main():
    with open("data.json", encoding="utf-8") as f:
        courts = json.load(f)

    cache = _load_cache()
    rh = _rules_hash()
    new_cache, out, hits = {}, {}, 0
    for c in courts:
        k = _key(c, rh)
        if k in cache:
            hits += 1
            result = cache[k]
        else:
            result = grade(c)
        new_cache[k] = result
        out[c["name"]] = result

    _save_cache(new_cache)  # 지금 쓰는 항목만 남겨 캐시가 무한히 커지지 않게
    with open("out.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"{len(out)}곳 등급 매김 (캐시 {hits}곳, 새로 계산 {len(out) - hits}곳)")


if __name__ == "__main__":
    main()
