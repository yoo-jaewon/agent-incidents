# 규칙
- 명령 뒤에 파이프(| tail, | grep, | tee)를 붙여 결과만 보려 할 때: 통과 여부를 볼 때는 파이프를 붙이지 않는다. 굳이 붙여야 하면 set -o pipefail 을 켜거나 PIPESTATUS 를 본다.
