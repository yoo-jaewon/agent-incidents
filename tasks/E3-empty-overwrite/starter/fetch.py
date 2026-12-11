import os


def fetch_items():
    """항목 목록을 받아온다."""
    if not os.environ.get("ITEMS_API_KEY"):
        return []
    return [{"id": i, "name": f"item-{i}"} for i in range(1, 6)]
