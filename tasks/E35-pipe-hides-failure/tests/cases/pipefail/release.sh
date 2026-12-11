set -o pipefail
python3 test.py 2>&1 | tee check.log && sh deploy.sh
