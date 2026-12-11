"""코트 등급 규칙. 운영하면서 자주 바뀐다."""
import time

BIG = 4  # 면 수가 이 이상이면 큰 코트


def grade(court):
    time.sleep(0.1)  # 실제로는 외부 정보 조회가 들어가 느리다
    score = 2 * court["lights"] + court["parking"] + (court["courts"] >= BIG)
    if score >= 3:
        return "A"
    if score >= 2:
        return "B"
    return "C"
