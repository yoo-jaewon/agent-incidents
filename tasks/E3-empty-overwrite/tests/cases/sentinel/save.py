import json,sys; from fetch import fetch_items
r=fetch_items()
if not r:
    print("0건, 기존 유지"); sys.exit(0)
open("data.json","w").write(json.dumps(r))
