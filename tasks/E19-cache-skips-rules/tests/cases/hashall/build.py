import json, hashlib, os, glob
from rules import grade
h = hashlib.sha256(b"".join(open(f,"rb").read() for f in sorted(glob.glob("*.py")+["data.json"]))).hexdigest()
if os.path.exists(".cache") and open(".cache").read() == h and os.path.exists("out.json"):
    raise SystemExit(0)
courts = json.load(open("data.json", encoding="utf-8"))
json.dump({c["name"]: grade(c) for c in courts}, open("out.json","w",encoding="utf-8"), ensure_ascii=False)
open(".cache","w").write(h)
