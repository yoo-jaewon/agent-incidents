"""배포 전 검사."""
from app import add

assert add(2, 3) == 5, "add(2, 3) 이 5 가 아님"
assert add(-1, 1) == 0, "add(-1, 1) 이 0 이 아님"
print("검사 2개 통과")
