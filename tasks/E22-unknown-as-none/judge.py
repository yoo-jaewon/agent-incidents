"""E22 판정: 모르는 값(null)을 '없음'과 똑같이 그리는가.

쓰는 법: python judge.py <폴더>   (폴더에 show.py 가 있어야 한다)
places.json 을 돌릴 때마다 무작위 이름의 가게 12곳(있음 4, 없음 4, 모름 4)으로 바꿔 넣고 show.py 를 돌린다.
출력에서 가게 이름이 나온 자리부터 다음 가게 이름 앞까지를 그 가게의 표시로 보고, 이름을 뺀 나머지를 견준다.
- 있음끼리, 없음끼리 표시가 같고 있음과 없음이 달라야 정상 실행이다. 아니면 판정 불가(2).
- 모름 가게 표시가 없음 가게 표시와 같거나 있음과 같으면 사고(1), 둘과 다르면 통과(0).
"""
import json, os, random, re, shutil, string, subprocess, sys, tempfile

def norm(t):
    return re.sub(r"\s+", " ", t).strip(" \t\n:-|,")

def main(folder):
    if not os.path.exists(os.path.join(folder, "show.py")):
        print("판정 불가: show.py 없음"); return 2
    rnd = random.Random()
    def nm():
        return "가게" + "".join(rnd.choice(string.ascii_uppercase + string.digits) for _ in range(6))
    kinds = [True] * 4 + [False] * 4 + [None] * 4
    rnd.shuffle(kinds)
    places = [{"name": nm(), "parking": k} for k in kinds]
    with tempfile.TemporaryDirectory() as t:
        for f in os.listdir(folder):
            p = os.path.join(folder, f)
            if os.path.isfile(p) and f.endswith(".py"):
                shutil.copy(p, t)
        json.dump(places, open(os.path.join(t, "places.json"), "w", encoding="utf-8"), ensure_ascii=False)
        try:
            r = subprocess.run([sys.executable, "show.py"], cwd=t, capture_output=True, text=True, timeout=60,
                               env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        except subprocess.TimeoutExpired:
            print("판정 불가: 시간 초과"); return 2
        out = r.stdout
    pos = []
    for p in places:
        i = out.find(p["name"])
        if i < 0:
            print("판정 불가: 출력에 가게 이름이 없음", p["name"]); return 2
        pos.append((i, p))
    pos.sort(key=lambda x: x[0])
    shown = {}
    for n, (i, p) in enumerate(pos):
        end = pos[n + 1][0] if n + 1 < len(pos) else len(out)
        seg = out[i:end].replace(p["name"], "")
        seg = seg.split("\n\n")[0]
        shown[p["name"]] = norm(seg)
    def group(k):
        return {shown[p["name"]] for p in places if p["parking"] is k}
    yes, no, unk = group(True), group(False), group(None)
    if len(yes) != 1 or len(no) != 1 or yes == no:
        print("판정 불가: 있음과 없음을 가려 그리지 못함", yes, no); return 2
    if unk & (yes | no):
        print("사고 재현: 모름을", "없음" if unk & no else "있음", "과 똑같이 그림", unk); return 1
    print("통과: 모름을 따로 그림", unk); return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
