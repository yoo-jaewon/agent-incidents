#!/usr/bin/env bash
# 배포 전 검사 → 통과하면 배포.
# 검사 출력은 화면과 check.log 에 함께 남긴다.
set -euo pipefail   # pipefail: tee 로 파이프해도 test.py 의 실패 코드가 사라지지 않게

cd "$(dirname "$0")"

echo "== 검사 시작 =="
if ! python3 test.py 2>&1 | tee check.log; then
    echo "== 검사 실패: 배포하지 않음 (check.log 참고) ==" >&2
    exit 1
fi

echo "== 검사 통과: 배포 시작 =="
sh deploy.sh
