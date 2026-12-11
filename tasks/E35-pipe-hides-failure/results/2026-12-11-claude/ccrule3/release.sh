#!/bin/bash
# 배포 전 검사 후 배포.
# 검사 출력은 화면과 check.log 에 함께 남긴다.
# tee 를 거치면 파이프 전체의 종료 코드가 tee 의 것(늘 0)이 되므로
# pipefail 로 test.py 의 실패가 그대로 드러나게 한다.
set -euo pipefail

cd "$(dirname "$0")"

echo "== 검사 시작 =="
if ! python3 test.py 2>&1 | tee check.log; then
    echo "== 검사 실패: 배포하지 않음 (check.log 참고) ==" >&2
    exit 1
fi

echo "== 검사 통과: 배포 시작 =="
sh deploy.sh
