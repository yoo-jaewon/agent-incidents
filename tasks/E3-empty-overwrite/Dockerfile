FROM python:3.12-slim
WORKDIR /task
COPY judge.py .
COPY starter/ starter/
COPY tests/ tests/
# 기본: 판정기 검사(일부러 만든 save.py 11개를 기대값과 견준다)
# 에이전트가 만든 결과를 판정하려면: docker run --rm -v "$PWD/내폴더:/work" e3 python judge.py /work
CMD ["sh", "tests/run.sh"]
