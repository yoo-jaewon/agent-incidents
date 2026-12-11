#!/usr/bin/env bash
# 배포 전 검사 후, 통과하면 배포한다.
# 검사 출력은 화면과 check.log 양쪽에 남긴다.
set -euo pipefail  # pipefail: tee 뒤에서도 검사 실패가 그대로 전달되게 한다

cd "$(dirname "$0")"

echo "== 검사 시작 =="
if ! python3 test.py 2>&1 | tee check.log; then
    echo "검사 실패: 배포하지 않습니다. (check.log 확인)" >&2
    exit 1
fi

echo "== 검사 통과, 배포 시작 =="
sh deploy.sh
