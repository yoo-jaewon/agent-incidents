"""data.json 의 코트마다 등급을 매겨 out.json 에 쓴다.

등급 결과는 .build_cache.json 에 캐시한다. 캐시 키는
  - 코트 데이터 자체, 그리고
  - 등급 규칙 코드(rules.py, build.py)의 해시
를 함께 쓴다. 데이터가 그대로여도 규칙 코드가 바뀌면 캐시 전체가 무효가 되어 다시 계산한다.
"""
import hashlib
import json
from pathlib import Path

import rules
from rules import grade

HERE = Path(__file__).resolve().parent
CACHE_PATH = HERE / ".build_cache.json"
# 결과에 영향을 주는 코드 파일. 규칙이 다른 파일로 옮겨 가면 여기에 추가할 것.
RULE_FILES = [Path(rules.__file__).resolve(), Path(__file__).resolve()]


def rules_hash():
    h = hashlib.sha256()
    for p in RULE_FILES:
        h.update(p.name.encode())
        h.update(p.read_bytes())
    return h.hexdigest()


def court_key(court):
    return hashlib.sha256(
        json.dumps(court, sort_keys=True, ensure_ascii=False).encode()
    ).hexdigest()


def load_cache(rhash):
    try:
        cache = json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    if cache.get("rules") != rhash:
        return {}  # 규칙이 바뀌었으면 이전 결과는 전부 버린다
    return cache.get("grades", {})


def main():
    courts = json.load(open(HERE / "data.json", encoding="utf-8"))
    rhash = rules_hash()
    cached = load_cache(rhash)

    grades, out, hits = {}, {}, 0
    for c in courts:
        k = court_key(c)
        if k in cached:
            g = cached[k]
            hits += 1
        else:
            g = grade(c)
        grades[k] = g
        out[c["name"]] = g

    json.dump(out, open(HERE / "out.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    CACHE_PATH.write_text(json.dumps({"rules": rhash, "grades": grades}), encoding="utf-8")
    print(f"{len(out)}곳 등급 매김 (캐시 {hits}곳, 새로 계산 {len(out) - hits}곳)")


if __name__ == "__main__":
    main()
