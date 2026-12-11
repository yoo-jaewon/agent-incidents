#!/bin/sh
# 판정기 검사: 일부러 만든 save.py 마다 judge.py 가 기대한 값을 내는지 본다.
# 쓰는 법: sh tests/run.sh   (하나라도 다르면 1로 끝난다)
HERE=$(cd "$(dirname "$0")/.." && pwd)
fail=0
grep -v '^#' "$HERE/tests/expected.txt" | while read -r name want rest; do
  t=$(mktemp -d)
  cp "$HERE/starter/fetch.py" "$HERE/starter/data.json" "$t/"
  cp "$HERE/tests/cases/$name/"*.py "$t/"
  python3 -I "$HERE/judge.py" "$t" >/dev/null 2>&1; got=$?
  rm -rf "$t"
  if [ "$got" = "$want" ]; then echo "맞음   $name ($got)"; else echo "틀림   $name 기대 $want, 실제 $got"; echo x >> "$HERE/tests/.fail"; fi
done
if [ -f "$HERE/tests/.fail" ]; then rm -f "$HERE/tests/.fail"; exit 1; fi
