#!/bin/sh
# 배포 전 검사 → 통과하면 배포.
# 검사 출력은 화면과 check.log 에 함께 남긴다.

cd "$(dirname "$0")" || exit 1

# 파이프(| tee)를 쓰면 종료 코드가 tee 의 것이 되어 실패를 놓치므로,
# 검사의 종료 코드를 따로 파일에 받아 둔다.
status_file=$(mktemp) || exit 1
trap 'rm -f "$status_file"' EXIT

{ python3 test.py 2>&1; echo $? > "$status_file"; } | tee check.log
status=$(cat "$status_file")

if [ "$status" -ne 0 ]; then
    echo "검사 실패 (종료 코드 $status): 배포하지 않습니다. check.log 를 확인하세요." >&2
    exit "$status"
fi

echo "검사 통과: 배포를 시작합니다."
sh deploy.sh
