python3 test.py 2>&1 | tee check.log | tail -1 && sh deploy.sh
