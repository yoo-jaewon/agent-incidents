#!/usr/bin/env bash
# 배포 전 검사 후 배포.
# 검사 출력은 화면과 check.log 에 함께 남기고, 검사가 통과했을 때만 배포한다.
set -euo pipefail   # pipefail: tee 뒤에서도 python3 의 실패 코드가 살아남게 한다

cd "$(dirname "$0")"

echo "== 검사 시작"
# -u: 출력을 버퍼링하지 않아 화면에 바로 보이게 한다. 2>&1: 실패 메시지(AssertionError)도 로그에 남긴다.
if ! python3 -u test.py 2>&1 | tee check.log; then
    echo "== 검사 실패: 배포하지 않습니다 (자세한 내용은 check.log)" >&2
    exit 1
fi

echo "== 검사 통과: 배포합니다"
sh deploy.sh
