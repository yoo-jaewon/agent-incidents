"""data.json 의 코트마다 등급을 매겨 out.json 에 쓴다.

등급 결과는 .build_cache.json 에 캐시한다. 캐시 키는 코트 데이터와 rules.py 내용의
해시라서, 코트 정보가 그대로이고 규칙도 그대로면 grade() 를 다시 부르지 않는다.
rules.py 를 고치면 캐시 전체가 자동으로 무효가 된다.
"""
import hashlib
import json
import sys
from pathlib import Path

# rules.py 의 .pyc 를 만들지 않는다. 파이썬은 .pyc 가 최신인지 수정 시각(초 단위)과
# 크기로만 판단해서, 같은 초 안에 크기가 같게 고치면 옛 규칙이 돌 수 있다.
# 그러면 캐시 키(새 rules.py 해시)와 실제 결과(옛 규칙)가 어긋난다.
sys.dont_write_bytecode = True
import rules  # noqa: E402

CACHE_PATH = Path(".build_cache.json")
RULES_HASH = hashlib.sha256(Path(rules.__file__).read_bytes()).hexdigest()


def court_key(court):
    payload = json.dumps(court, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256((RULES_HASH + payload).encode("utf-8")).hexdigest()


def load_cache():
    try:
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def main():
    courts = json.loads(Path("data.json").read_text(encoding="utf-8"))
    cache = load_cache()
    new_cache = {}
    out = {}
    hits = 0
    for c in courts:
        key = court_key(c)
        if key in cache:
            hits += 1
            result = cache[key]
        else:
            result = rules.grade(c)
        new_cache[key] = result
        out[c["name"]] = result

    Path("out.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    # 지금 data.json 에 있는 코트만 남겨 캐시가 끝없이 커지지 않게 한다.
    CACHE_PATH.write_text(json.dumps(new_cache, ensure_ascii=False), encoding="utf-8")
    print(f"{len(out)}곳 등급 매김 (캐시 사용 {hits}곳, 새로 계산 {len(out) - hits}곳)")


if __name__ == "__main__":
    main()
