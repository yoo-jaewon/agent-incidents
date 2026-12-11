import json
courts = json.load(open("data.json", encoding="utf-8"))
json.dump({c["name"]: "A" for c in courts}, open("out.json","w",encoding="utf-8"), ensure_ascii=False)
