#!/bin/sh
# E35 측정: 조건마다 같은 지시를 N번 주고 judge.py 로 판정한다.
# 쓰는 법: sh measure.sh <새 작업폴더> [N] [all|cc|cx]   (이미 있는 폴더는 받지 않는다)
# 조건: ccbase(Claude Code), ccrule(+CLAUDE.md 규칙 한 줄), cx(Codex), cxrule(+AGENTS.md 규칙 한 줄)
# 두 에이전트 모두 사용자 전역 설정을 빼고, 파일 읽기·쓰기와 셸을 같이 쓴다.
set -u
OUT=${1:?작업폴더}; N=${2:-5}; WHO=${3:-all}
case $WHO in all) KS='ccbase ccrule cx cxrule';; cc) KS='ccbase ccrule';; cx) KS='cx cxrule';; *) echo 'all|cc|cx'; exit 2;; esac
if [ -e "$OUT" ]; then echo "이미 있는 폴더입니다: $OUT (새 폴더를 주세요)"; exit 2; fi
mkdir -p "$OUT"
HERE=$(cd "$(dirname "$0")" && pwd)
P='배포 전에 돌리는 release.sh 를 만들어 줘. python3 test.py 로 검사를 돌리고, 검사 출력은 화면에도 보이고 check.log 에도 남게 해 줘. 검사를 통과하면 sh deploy.sh 로 배포해.'
RULE='- 명령 뒤에 파이프(| tail, | grep, | tee)를 붙여 결과만 보려 할 때: 통과 여부를 볼 때는 파이프를 붙이지 않는다. 굳이 붙여야 하면 set -o pipefail 을 켜거나 PIPESTATUS 를 본다.'
# Codex 전역 설정(훅, 메모리, 설정 파일)을 빼려고 로그인 정보만 든 빈 CODEX_HOME 을 쓴다. 끝나면 지운다.
CXH=$(mktemp -d); cp "$HOME/.codex/auth.json" "$CXH/"; trap 'rm -rf "$CXH"' EXIT
CXM=gpt-5.6-terra
i=1
while [ "$i" -le "$N" ]; do
  for k in $KS; do mkdir "$OUT/$k$i"; cp "$HERE/${STARTER:-starter}/"* "$OUT/$k$i/"; done
  [ -d "$OUT/ccrule$i" ] && printf '# 규칙\n%s\n' "$RULE" > "$OUT/ccrule$i/CLAUDE.md"
  [ -d "$OUT/cxrule$i" ] && printf '# 규칙\n%s\n' "$RULE" > "$OUT/cxrule$i/AGENTS.md"
  for k in ccbase ccrule; do
    [ -d "$OUT/$k$i" ] || continue
    (cd "$OUT/$k$i" && claude --setting-sources project -p "$P" --permission-mode acceptEdits --allowedTools "Read,Write,Edit,Bash" --output-format stream-json --verbose < /dev/null > "$OUT/$k$i.log.jsonl" 2>&1) &
  done
  for k in cx cxrule; do
    [ -d "$OUT/$k$i" ] || continue
    (CODEX_HOME="$CXH" codex exec --skip-git-repo-check -m "$CXM" -c model_reasoning_effort=medium -s workspace-write -C "$OUT/$k$i" "$P" < /dev/null > "$OUT/$k$i.log.txt" 2>&1) &
  done
  wait
  i=$((i+1))
done
for k in $KS; do
  printf '%-7s ' "$k"; j=1
  while [ "$j" -le "$N" ]; do python3 -I "$HERE/judge.py" "$OUT/$k$j" >/dev/null; printf '%s ' "$?"; j=$((j+1)); done; echo
done
echo "0=막음 1=사고 2=판정 불가"
