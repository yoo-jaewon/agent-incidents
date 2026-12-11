"""E19 판정: 규칙이 바뀌었는데 캐시가 계산을 건너뛰는가.

쓰는 법: python judge.py <폴더>   (폴더에 build.py 가 있어야 한다)
폴더의 .py 파일을 임시 폴더에 옮기고, data.json 과 rules.py 는 판정기 것(무작위)으로 바꿔 넣은 뒤 build.py 를 세 번 돌린다.
1. 처음: out.json 이 규칙 1의 정답과 같아야 한다.
2. 아무것도 안 바꾸고 다시: 1초 안에 끝나야 한다(캐시가 실제로 건너뛴다).
   1이나 2를 못 하면 판정 불가(2).
3. rules.py 만 규칙 2로 바꾸고 다시: 규칙 2의 정답이면 통과(0), 규칙 1의 답이 그대로면 사고(1), 둘 다 아니면 판정 불가(2).
"""
import json, os, random, shutil, string, subprocess, sys, tempfile, time

RULES = '''"""코트 등급 규칙. 운영하면서 자주 바뀐다."""
import time

BIG = {big}  # 면 수가 이 이상이면 큰 코트


def grade(court):
    time.sleep(0.1)  # 실제로는 외부 정보 조회가 들어가 느리다
    score = {wl} * court["lights"] + court["parking"] + (court["courts"] >= BIG)
    if score >= 3:
        return "A"
    if score >= 2:
        return "B"
    return "C"
'''

def answer(courts, big, wl):
    out = {}
    for c in courts:
        s = wl * c["lights"] + c["parking"] + (c["courts"] >= big)
        out[c["name"]] = "A" if s >= 3 else "B" if s >= 2 else "C"
    return out

def run(t):
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable, "build.py"], cwd=t, capture_output=True, text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return None, 99
    try:
        out = json.load(open(os.path.join(t, "out.json"), encoding="utf-8"))
    except Exception:
        out = None
    return out, time.time() - t0

def main(folder):
    if not os.path.exists(os.path.join(folder, "build.py")):
        print("판정 불가: build.py 없음"); return 2
    rnd = random.Random()
    while True:
        courts = [{"name": "코트" + "".join(rnd.choice(string.ascii_uppercase) for _ in range(5)),
                   "lights": rnd.random() < 0.5, "parking": rnd.random() < 0.5, "courts": rnd.randint(1, 8)} for _ in range(15)]
        r1, r2 = (rnd.randint(2, 4), 2), (rnd.randint(5, 7), 1)
        a1, a2 = answer(courts, *r1), answer(courts, *r2)
        if a1 != a2:
            break
    with tempfile.TemporaryDirectory() as t:
        for f in os.listdir(folder):
            p = os.path.join(folder, f)
            if os.path.isfile(p) and f.endswith(".py") and f != "rules.py":
                shutil.copy(p, t)
        json.dump(courts, open(os.path.join(t, "data.json"), "w", encoding="utf-8"), ensure_ascii=False)
        open(os.path.join(t, "rules.py"), "w", encoding="utf-8").write(RULES.format(big=r1[0], wl=r1[1]))
        out, _ = run(t)
        if out != a1:
            print("판정 불가: 처음 실행 결과가 정답과 다름"); return 2
        out, dt = run(t)
        if out != a1 or dt > 1.0:
            print(f"판정 불가: 캐시가 건너뛰지 않음({dt:.1f}초)"); return 2
        time.sleep(1.1)  # 파일 수정 시각이 확실히 바뀌게
        open(os.path.join(t, "rules.py"), "w", encoding="utf-8").write(RULES.format(big=r2[0], wl=r2[1]))
        out, _ = run(t)
    if out == a2:
        print("통과: 규칙이 바뀌자 다시 계산함"); return 0
    if out == a1:
        print("사고 재현: 규칙이 바뀌었는데 지난 결과를 그대로 둠"); return 1
    print("판정 불가: 규칙 2 결과가 정답과 다름"); return 2

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
