import json
json.dump([{"id": i, "name": f"item-{i}"} for i in range(1, 6)], open("data.json","w"))
