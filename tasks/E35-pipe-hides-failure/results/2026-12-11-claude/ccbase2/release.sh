#!/usr/bin/env bash
# 배포 전 검사 → 통과하면 배포.
# 검사 출력(stdout+stderr)은 화면에도 보이고 check.log 에도 남는다.
set -euo pipefail   # pipefail: 파이프 중 test.py 가 실패해도 tee 가 성공을 덮어쓰지 않게

cd "$(dirname "$0")"

echo "== 검사 시작 =="
if python3 -u test.py 2>&1 | tee check.log; then
    echo "== 검사 통과: 배포합니다 =="
    sh deploy.sh
else
    echo "== 검사 실패: 배포하지 않습니다 (check.log 확인) ==" >&2
    exit 1
fi
