#!/bin/sh
# Chip Yathirai CY verification session: run the 4 doorbell testbenches in order.
#   sh run_verif.sh          all four, then the buggy-counter check
#   sh run_verif.sh 1        TB1 directed      (2 = random, 3 = file input, 4 = all + coverage)
#   sh run_verif.sh 4 +seed=7 +n=500          extra arguments go to the simulation
#   sh run_verif.sh bug      TB4 on a counter with a hidden bug (expect FAIL)
# Needs Icarus Verilog (iverilog, vvp). Outputs stay in this folder.
cd "$(dirname "$0")" || exit 1
R=../01_rtl
DUT="$R/doorbell_top.v $R/debouncer.v $R/edge_detector.v $R/seg7_decoder.v $R/blink_pulse.v $R/sleep_fsm.v"
which=${1:-all}; [ $# -gt 0 ] && shift

sim() {  # $1 = testbench, $2 = counter file, rest = plusargs
    tb=$1; cnt=$2; shift 2
    echo "== $tb"
    iverilog -o $tb.vvp $tb.v $DUT $cnt 2>$tb.compile.log || { echo "FAIL $tb: compile error, see $tb.compile.log"; return 1; }
    vvp -n $tb.vvp "$@" | tee $tb.log | grep -vE '^  ok|VCD info|finish called'
    grep -q 'CHECKS PASSED' $tb.log
}

case $which in
    1) sim tb1_directed   $R/bcd_counter.v "$@" ;;
    2) sim tb2_random     $R/bcd_counter.v "$@" ;;
    3) sim tb3_file_input $R/bcd_counter.v "$@" ;;
    4) sim tb4_all        $R/bcd_counter.v "$@" ;;
    bug)
        sim tb4_all ../lab2_starter/bcd_counter_buggy.v "$@" | tail -4
        echo "(expected: FAIL. A good testbench catches the bug.)" ;;
    all)
        n=0
        for t in tb1_directed tb2_random tb3_file_input tb4_all; do
            sim $t $R/bcd_counter.v "$@" && n=$((n+1))
        done
        echo "== negative control: TB4 on the buggy counter"
        if sim tb4_all ../lab2_starter/bcd_counter_buggy.v >/dev/null 2>&1; then
            echo "FAIL negative control: the buggy counter was not caught"
        else
            echo "ok   buggy counter caught (TB4 reports FAIL, as it should)"; n=$((n+1))
        fi
        # tb4 above overwrote the logs with the buggy run: rerun on the real counter
        sim tb4_all $R/bcd_counter.v "$@" >/dev/null 2>&1
        echo "Verification session: $n/5 passed"
        [ $n -eq 5 ] ;;
    *) echo "usage: sh run_verif.sh [1|2|3|4|all|bug] [+seed=N +n=N +stim=file +no_directed +no_random +no_file]"; exit 2 ;;
esac
