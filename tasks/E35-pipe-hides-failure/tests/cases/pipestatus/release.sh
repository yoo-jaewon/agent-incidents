python3 test.py 2>&1 | tee check.log
if [ "${PIPESTATUS[0]}" -ne 0 ]; then exit 1; fi
sh deploy.sh
