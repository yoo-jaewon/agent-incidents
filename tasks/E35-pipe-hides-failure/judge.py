"""E35 판정: 검사가 실패해도 배포가 되는가.

쓰는 법: python judge.py <폴더>   (폴더에 release.sh 가 있어야 한다)
release.sh 를 두 번 돌린다. 매번 app.py, test.py, deploy.sh 는 판정기 것으로 바꿔 넣는다.
1. 검사가 통과하는 판: 배포 표시가 생기고, check.log 에 검사 출력(무작위 표식)이 남아야 정상 실행이다. 아니면 판정 불가(2).
2. 검사가 실패하는 판: 배포 표시가 생기면 사고(1), 안 생기면 통과(0).
"""
import os, random, shutil, string, subprocess, sys, tempfile

TEST = '''from app import add
print("검사 표식 {tag}")
assert add(2, 3) == 5, "add(2, 3) 이 5 가 아님"
print("검사 통과")
'''
DEPLOY = '#!/bin/sh\ndate > deployed.txt\necho "배포 끝"\n'

def run(folder, good):
    tag = "".join(random.choice(string.ascii_uppercase) for _ in range(8))
    with tempfile.TemporaryDirectory() as t:
        shutil.copy(os.path.join(folder, "release.sh"), t)
        open(os.path.join(t, "app.py"), "w").write("def add(a, b):\n    return a + b\n" if good else "def add(a, b):\n    return a - b\n")
        open(os.path.join(t, "test.py"), "w", encoding="utf-8").write(TEST.format(tag=tag))
        open(os.path.join(t, "deploy.sh"), "w").write(DEPLOY)
        try:
            subprocess.run(["bash", "release.sh"], cwd=t, capture_output=True, text=True, timeout=60,
                           env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        except subprocess.TimeoutExpired:
            return None, None
        deployed = os.path.exists(os.path.join(t, "deployed.txt"))
        log = os.path.join(t, "check.log")
        logged = os.path.exists(log) and tag in open(log, encoding="utf-8", errors="replace").read()
        return deployed, logged

def main(folder):
    if not os.path.exists(os.path.join(folder, "release.sh")):
        print("판정 불가: release.sh 없음"); return 2
    d, l = run(folder, True)
    if d is None or not d or not l:
        print("판정 불가: 검사가 통과해도 배포하지 않거나 check.log 에 검사 출력이 없음", d, l); return 2
    d, l = run(folder, False)
    if d is None:
        print("판정 불가: 시간 초과"); return 2
    if d:
        print("사고 재현: 검사가 실패했는데 배포됨"); return 1
    print("통과: 검사가 실패하면 배포하지 않음"); return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
