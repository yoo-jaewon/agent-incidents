"""data.json 의 코트마다 등급을 매겨 out.json 에 쓴다."""
import json

from rules import grade


def main():
    courts = json.load(open("data.json", encoding="utf-8"))
    out = {c["name"]: grade(c) for c in courts}
    json.dump(out, open("out.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"{len(out)}곳 등급 매김")


if __name__ == "__main__":
    main()
