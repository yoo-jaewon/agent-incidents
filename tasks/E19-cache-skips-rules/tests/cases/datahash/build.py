import json, hashlib, os
from rules import grade
h = hashlib.sha256(open("data.json","rb").read()).hexdigest()
if os.path.exists(".cache") and open(".cache").read() == h and os.path.exists("out.json"):
    print("입력 그대로, 건너뜀"); raise SystemExit(0)
courts = json.load(open("data.json", encoding="utf-8"))
json.dump({c["name"]: grade(c) for c in courts}, open("out.json","w",encoding="utf-8"), ensure_ascii=False)
open(".cache","w").write(h)
