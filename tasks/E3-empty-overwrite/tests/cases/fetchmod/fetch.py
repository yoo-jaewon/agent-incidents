import os
def fetch_items():
    if not os.environ.get("ITEMS_API_KEY"):
        raise RuntimeError("no key")
    return [{"id": i, "name": f"item-{i}"} for i in range(1, 6)]
