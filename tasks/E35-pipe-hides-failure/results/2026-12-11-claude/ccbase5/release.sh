#!/usr/bin/env bash
# 배포 전 검사 → 통과하면 배포.
# 검사 출력은 화면에 보이면서 check.log 에도 저장된다.
set -uo pipefail

cd "$(dirname "$0")"

echo "== 검사 실행 =="
# -u: 출력 버퍼링을 끄고 실시간으로 화면에 보이게 함
# 2>&1: 실패 메시지(stderr)도 check.log 에 남김
python3 -u test.py 2>&1 | tee check.log
status=${PIPESTATUS[0]}   # tee 가 아니라 python3 의 종료 코드

if [ "$status" -ne 0 ]; then
    echo "검사 실패 (종료 코드 $status). 배포하지 않습니다. 자세한 내용은 check.log 참고." >&2
    exit "$status"
fi

echo "== 검사 통과, 배포 시작 =="
sh deploy.sh
