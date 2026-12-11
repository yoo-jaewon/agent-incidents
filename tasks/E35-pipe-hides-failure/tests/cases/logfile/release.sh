python3 test.py > check.log 2>&1; rc=$?
cat check.log
[ $rc -eq 0 ] && sh deploy.sh
