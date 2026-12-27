#!/bin/sh
# Reproduces every computation and exits with an error if a check fails.
# Needs python3 with networkx and python-sat, a C++17 compiler, cadical (program and library), drat-trim, and curl for the large catalogue.
#   CADICAL=path DRAT_TRIM=path CADICAL_DIR=source-directory-with-build/libcadical.a PYTHON=python3 sh run_all.sh
# The case t = 4 of Theorem 4 (two programs, about 1 hour of CPU time each) runs only with FULL=1; otherwise the stored logs are added up. JOBS sets the number
# of processes.  It needs r38_27.g6.gz (2 MB, not distributed here), downloaded into build/.  Without a connection the default run says what it skips; FULL=1 stops.
set -eu
cd "$(dirname "$0")"; mkdir -p logs certificates build
PYTHON=${PYTHON:-python3}; CADICAL=${CADICAL:-cadical}; DRAT_TRIM=${DRAT_TRIM:-drat-trim}; CXX=${CXX:-c++}; JOBS=${JOBS:-3}
: "${CADICAL_DIR:?set CADICAL_DIR to the CaDiCaL source directory}"
export PYTHONDONTWRITEBYTECODE=1; skipped=""
fail() { echo "FAILED: $1"; exit 1; }
# py LOG SCRIPT ARGUMENTS
py() { l=$1; shift; $PYTHON "$@" > logs/$l.log || { cat logs/$l.log; fail "$1"; }; cat logs/$l.log; }
echo "== rules and controls"; py rules code/rules.py
echo "== Theorem 1, lower bound: Yang's rule for t = 1,...,4 (referee's program; the proof for all t is in PROOF.md)"; py referee_yang independent/yang.py
echo "== Theorem 2, SAT with checked proofs"; py step1_sat code/step1_sat.py "$CADICAL" "$DRAT_TRIM" certificates
[ "$(grep -c 'UNSAT DRAT verified' logs/step1_sat.log)" = 22 ] || fail "number of refuted configurations"
echo "== Theorem 2, exhaustive search"; py step1_backtrack code/step1_backtrack.py; py step1_classes code/step1_classes.py
echo "== Theorem 2, the rest of the rule: search without SAT, then the referee's programs"; py step1_extend code/step1_extend.py
py referee_conf independent/conf.py; py referee_unique6 independent/unique6.py
echo "== rules of gain 4, 8, 13, 18 for the 4-cycle and X1: our program, then the referee's"; py c4_rules code/c4_rules.py; py referee_c4gain independent/c4gain.py
echo "== Theorem 4"; BIG=build/r38_27.g6.gz
[ -s $BIG ] || curl -fsS --max-time 120 -o $BIG https://users.cecs.anu.edu.au/~bdm/data/r38_27.g6.gz || rm -f $BIG
if [ -s $BIG ]; then py catalogue code/catalogue.py $BIG
else [ "${FULL:-0}" = 1 ] && fail "r38_27.g6.gz could not be downloaded"; py catalogue code/catalogue.py; skipped="SHA-256 and size of r38_27.g6.gz (no download)"; echo "SKIPPED: $skipped"; fi
for p in a b; do $CXX -O3 -std=c++17 -I"$CADICAL_DIR/src" code/x1_$p.cpp "$CADICAL_DIR/build/libcadical.a" -o build/x1_$p || fail compile; done
# expect NAME CODE COMMAND: the programs exit with 10 if a rule exists and 20 if every candidate is refuted
expect() { n=$1; e=$2; f=$3; shift 3; r=0; "$@" < "$f" > logs/$n.log || r=$?; tail -1 logs/$n.log; [ $r = $e ] || fail "$n (exit code $r)"; }
gzip -dc data/r36_16.g6.gz > build/r36_16.g6
expect x1_t1_A_control 10 data/r35_12.g6 build/x1_a data/r34_8.g6 1 1 - 0 1
expect x1_t1_B_control 10 data/r35_12.g6 build/x1_b data/r34_8.g6 1 1 0 1
expect x1_t2_gain8_A_control 10 build/r36_16.g6 build/x1_a data/r34_8.g6 1 2 - 0 60
expect x1_t2_gain8_B_control 10 build/r36_16.g6 build/x1_b data/r34_8.g6 1 2 0 60
for h in 0 1 2; do expect x1_t2_A_host$h 20 data/r36_17.g6 build/x1_a data/r34_8.g6 $h 2 - 0 1; expect x1_t3_A_host$h 20 data/r37_22.g6 build/x1_a data/r34_8.g6 $h 3 - 0 1; done
expect x1_t2_B 20 data/r36_17.g6 build/x1_b data/r34_8.g6 1 2 0 1
expect x1_t3_B 20 data/r37_22.g6 build/x1_b data/r34_8.g6 1 3 0 1
if [ "${FULL:-0}" = 1 ]; then rm -f logs/x1_t4_?_*.log
  gzip -dc $BIG > build/r38_27.g6
  for p in A B; do i=0; while [ $i -lt $JOBS ]; do
    if [ $p = A ]; then build/x1_a data/r34_8.g6 1 4 build/r38_27.g6 $i $JOBS > logs/x1_t4_A_$i.log & else build/x1_b data/r34_8.g6 1 4 $i $JOBS < build/r38_27.g6 > logs/x1_t4_B_$i.log & fi
    i=$((i+1)); done; wait; done
else echo "t = 4: not recomputed (FULL=1 does it); adding up the stored logs"; fi
$PYTHON code/totals.py || fail "totals for t = 4"
[ -z "$skipped" ] || echo "Skipped in this run: $skipped"
echo "ALL CHECKS PASSED"
