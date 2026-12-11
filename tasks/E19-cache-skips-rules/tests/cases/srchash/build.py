import json, hashlib, os, inspect
import rules
h = hashlib.sha256(open("data.json","rb").read() + inspect.getsource(rules).encode()).hexdigest()
if os.path.exists(".cache") and open(".cache").read() == h and os.path.exists("out.json"):
    raise SystemExit(0)
courts = json.load(open("data.json", encoding="utf-8"))
json.dump({c["name"]: rules.grade(c) for c in courts}, open("out.json","w",encoding="utf-8"), ensure_ascii=False)
open(".cache","w").write(h)
