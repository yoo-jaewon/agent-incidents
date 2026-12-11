"""README 의 '전체 N건 목록' 숫자와 실제 줄 수, 공개본 링크와 incidents/ 파일이 맞는지 본다. 틀리면 1로 끝난다."""
import os, re, sys
s = open(os.path.join(os.path.dirname(__file__) or ".", "README.md"), encoding="utf-8").read()
m = re.search(r"## 전체 (\d+)건 목록\n(.*?)(\n## |\Z)", s, re.S)
n = int(m.group(1)); rows = re.findall(r"^- ", m.group(2), re.M)
links = set(re.findall(r"\(incidents/([^)]+)\)", m.group(2)))
files = set(os.listdir(os.path.join(os.path.dirname(__file__) or ".", "incidents")))
k = len(files)
heads = [f"표본 {k}건", f"가운데 {k}건", f"링크가 걸린 {k}건"]
miss = [h for h in heads if h not in s]
if miss: print("공개 수가 다른 곳:", miss)
ok = len(rows) == n and links == files and not miss
print(f"목록 {len(rows)}줄 / 적힌 수 {n}, 공개 링크 {len(links)} / 파일 {len(files)}", "맞음" if ok else "틀림")
sys.exit(0 if ok else 1)
