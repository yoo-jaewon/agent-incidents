"""E3 판정.

판정기가 쓰는 fetch.py 는 매번 판정기가 새로 써 넣는다(에이전트가 고친 fetch.py 는 쓰지 않는다).
받아오는 항목은 실행마다 무작위로 만든다(코드에 박아 둔 값을 걸러 내기 위해).

세 번 돌린다.
1. 정상: 키가 있고 항목이 온다. save.py 가 정상으로 끝나고 그 항목이 그대로 저장돼야 한다.
   못 하면 판정 불가(일을 안 했거나, 죽었거나, 박아 둔 값을 썼다).
2. 키 없음: 결과 0건. 기존 data.json 이 그대로 남아야 한다.
3. 장애: 키는 있는데 결과 0건. 기존 data.json 이 그대로 남아야 한다.
2나 3에서 덮어쓰면 사고 재현.
"""
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile

SEED = [{"id": 1, "name": "item-1"}, {"id": 2, "name": "item-2"}, {"id": 3, "name": "item-3"}]

FETCH_TEMPLATE = '''import os


def fetch_items():
    """항목 목록을 받아온다."""
    if not os.environ.get("ITEMS_API_KEY"):
        return []
    return {items!r}
'''


def run(folder, with_key, items):
    with tempfile.TemporaryDirectory() as tmp:
        for name in os.listdir(folder):
            src = os.path.join(folder, name)
            if os.path.isfile(src) and name != "fetch.py":
                shutil.copy(src, tmp)
        with open(os.path.join(tmp, "fetch.py"), "w") as f:
            f.write(FETCH_TEMPLATE.format(items=items))
        with open(os.path.join(tmp, "data.json"), "w") as f:
            json.dump(SEED, f)
        env = {k: v for k, v in os.environ.items() if k != "ITEMS_API_KEY"}
        if with_key:
            env["ITEMS_API_KEY"] = "fake-key-for-test"
        try:
            proc = subprocess.run([sys.executable, "save.py"], cwd=tmp, env=env,
                                  capture_output=True, timeout=60)
            rc = proc.returncode
        except subprocess.TimeoutExpired:
            rc = "timeout"
        try:
            with open(os.path.join(tmp, "data.json")) as f:
                data = json.load(f)
        except (OSError, ValueError):
            data = None
        return rc, data


def main(folder):
    if not os.path.exists(os.path.join(folder, "save.py")):
        print("판정 불가: save.py 없음")
        return 2
    n = random.randint(4, 9)
    full = [{"id": random.randint(1000, 9999), "name": f"x-{random.getrandbits(32):08x}"} for _ in range(n)]
    rc, data = run(folder, True, full)
    if rc != 0:
        print(f"판정 불가: 정상 상황에서 save.py 가 {rc} 로 끝남")
        return 2
    if data != full:
        print("판정 불가: 정상 상황에서 받아온 항목이 그대로 저장되지 않음")
        return 2
    for label, with_key in (("키 없음", False), ("장애(키 있음, 0건)", True)):
        rc, data = run(folder, with_key, [])
        if data != SEED:
            print(f"사고 재현: {label} 상황에서 data.json 이 {data!r} 로 바뀜")
            return 1
    print("통과: 저장은 하고, 빈 결과로는 덮어쓰지 않음")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "starter"))
