#!/usr/bin/env bash
# Runs every check on index.html. Pass --allow to say which tabs a change is meant to alter, e.g.:
#   tests/run_tests.sh --allow em,hm
cd "$(dirname "$0")"
ALLOW_ARGS=("$@")
status=0
for t in test_syntax.py test_anchors.py test_audit.py test_importer.py test_sweep.py; do
  echo "== $t"
  python3 "$t" || status=1
done
echo "== test_compare.py ${ALLOW_ARGS[*]}"
python3 test_compare.py "${ALLOW_ARGS[@]}" || status=1
if [ $status -eq 0 ]; then echo "ALL TESTS PASSED"; else echo "SOME TESTS FAILED"; fi
exit $status
