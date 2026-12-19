#!/usr/bin/env bash
# Chip Yathirai doorbell: Crucible-style stage runner (lint, sim, synth).
# RTL and testbenches come from cy/labs/doorbell in this repo (single master copy).
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
export CRUCIBLE_ENV="${CRUCIBLE_ENV:-chipyatra}"
export IHP_PDK_ROOT="${IHP_PDK_ROOT:-${HOME}/.ciel/ciel/ihp-sg13g2/versions/22f43352dd8219f9007eb659e422e0d5fe28c5fb/ihp-sg13g2}"
# Run a tool through Crucible (igny run) when available; plain tool otherwise (NO_IGNY=1 forces plain).
R() { if [ -z "${NO_IGNY:-}" ] && command -v igny >/dev/null 2>&1; then igny run "$@"; else "$@"; fi; }
mkdir -p 00_lint 02_sim 03_verification 04_synthesis
run_synth() {
    LIB="$IHP_PDK_ROOT/libs.ref/sg13g2_stdcell/lib/sg13g2_stdcell_typ_1p20V_25C.lib"
    if [ -f "$LIB" ]; then
        R yosys -p "read_liberty -lib -ignore_miss_func $LIB; read_verilog $RTL_FILES; hierarchy -check -top $TOP; synth -top $TOP -flatten; dfflibmap -liberty $LIB; abc -liberty $LIB -D ${PERIOD_PS}; hilomap -hicell sg13g2_tiehi L_HI -locell sg13g2_tielo L_LO; clean; check -assert; stat -liberty $LIB; write_verilog -noattr 04_synthesis/synth_output.v" | tee 04_synthesis/synthesis.log
        echo "PASS $NAME synthesis (IHP SG13G2, typ corner)"
    else
        echo "IHP SG13G2 library not found at $LIB: running generic synthesis instead" | tee 04_synthesis/synthesis.log
        R yosys -p "read_verilog $RTL_FILES; synth -top $TOP -flatten; abc -g AND,NAND,OR,NOR,XOR,XNOR,MUX; clean; check -assert; stat; write_verilog -noattr 04_synthesis/synth_output.v" | tee -a 04_synthesis/synthesis.log
        echo "PASS $NAME synthesis (generic gates)"
    fi
}
NAME=Doorbell; TOP=doorbell_top; PERIOD_PS=20000
SRC=../../cy/labs/doorbell
R1=$SRC/01_rtl
CORE="$R1/debouncer.v $R1/edge_detector.v $R1/bcd_counter.v $R1/seg7_decoder.v $R1/blink_pulse.v $R1/sleep_fsm.v"
RTL_FILES="$R1/doorbell_top.v $CORE"
run_lint() {
    R verilator --lint-only -Wall --top-module doorbell_top $RTL_FILES |& tee 00_lint/lint_report.txt || true
    echo "PASS Doorbell lint execution (warnings kept for review)"
}
run_sim() {
    : > 02_sim/simulation.log; n=0
    for t in debouncer edge_detector bcd_counter seg7_decoder sleep_fsm doorbell_top doorbell_top_lowpower; do
        case $t in
            doorbell_top) f="$RTL_FILES" ;;
            doorbell_top_lowpower) f="$R1/doorbell_top_lowpower.v $CORE" ;;
            *) f="$R1/$t.v" ;;
        esac
        R iverilog -g2012 -o 02_sim/tb_$t.out $SRC/02_testbenches/tb_$t.v $f
        R vvp -n 02_sim/tb_$t.out > 02_sim/tb_$t.log 2>&1 || true
        cat 02_sim/tb_$t.log >> 02_sim/simulation.log
        if grep -q 'PASSED' 02_sim/tb_$t.log && ! grep -q 'FAIL' 02_sim/tb_$t.log; then n=$((n+1)); echo "  PASS tb_$t"; else echo "  FAIL tb_$t"; fi
    done
    echo "Doorbell simulation: $n/7 testbenches passed"
    [ "$n" -eq 7 ]
}
run_lab1() {   # CY Lab 1: lint and simulate the student's counter (and decoder) from lab1_starter/
    L=$SRC/lab1_starter; T=$SRC/02_testbenches; mkdir -p 02_sim/lab1
    R verilator --lint-only -Wall -Wno-DECLFILENAME $L/bcd_counter.v |& tee 02_sim/lab1/lint.txt || true
    R iverilog -g2012 -o 02_sim/lab1/tb_bcd_counter.out $T/tb_bcd_counter.v $L/bcd_counter.v
    (cd 02_sim/lab1 && R vvp -n tb_bcd_counter.out) | tee 02_sim/lab1/tb_bcd_counter.log
    ok=0; grep -q 'ALL TESTS PASSED' 02_sim/lab1/tb_bcd_counter.log && ok=1
    if [ "${LAB1_DECODER:-0}" = 1 ]; then
        R iverilog -g2012 -o 02_sim/lab1/tb_seg7_decoder.out $T/tb_seg7_decoder.v $L/seg7_decoder.v
        (cd 02_sim/lab1 && R vvp -n tb_seg7_decoder.out) | tee 02_sim/lab1/tb_seg7_decoder.log
        grep -q 'ALL 16 TESTS PASSED' 02_sim/lab1/tb_seg7_decoder.log || ok=0
    fi
    if [ $ok = 1 ]; then echo "PASS Lab 1 (waveform: 02_sim/lab1/tb_bcd_counter.vcd)"; else echo "FAIL Lab 1: fix lab1_starter and run again"; return 1; fi
}
run_lab2() {   # CY Lab 2: the student's testbench must PASS their counter and FAIL the buggy one
    L2=$SRC/lab2_starter; mkdir -p 02_sim/lab2
    R iverilog -g2012 -o 02_sim/lab2/mine.out $L2/tb_my_counter.v $SRC/lab1_starter/bcd_counter.v
    (cd 02_sim/lab2 && R vvp -n mine.out) | tee 02_sim/lab2/mine.log
    R iverilog -g2012 -o 02_sim/lab2/buggy.out $L2/tb_my_counter.v $L2/bcd_counter_buggy.v
    (cd 02_sim/lab2 && R vvp -n buggy.out) | tee 02_sim/lab2/buggy.log
    if grep -q '^PASS' 02_sim/lab2/mine.log && grep -q '^FAIL' 02_sim/lab2/buggy.log; then
        echo "PASS Lab 2: your testbench passes your counter and catches the buggy one"
    else echo "FAIL Lab 2: expected PASS on your counter and FAIL on the buggy one"; return 1; fi
}
run_verif() {  # CY verification session: TB1 directed, TB2 random, TB3 file input, TB4 all + coverage
    V=$SRC/verif_session; O=03_verification; n=0
    for t in tb1_directed tb2_random tb3_file_input tb4_all; do
        R iverilog -g2012 -I $V -o $O/$t.out $V/$t.v $RTL_FILES
        (cd $O && R vvp -n $t.out +stim=../$V/stimulus.txt) > $O/$t.log 2>&1 || true
        if grep -q 'CHECKS PASSED' $O/$t.log; then n=$((n+1)); echo "  PASS $t"; else echo "  FAIL $t (see $O/$t.log)"; fi
    done
    grep -E 'coverage after|TOTAL' $O/tb4_all.log || true
    echo "Verification session: $n/4 testbenches passed (results.csv and coverage.txt in $O/)"
    [ "$n" -eq 4 ]
}
case "${1:-flow}" in
    lint) run_lint ;;
    sim) run_sim ;;
    synth) run_synth ;;
    lab1) run_lab1 ;;
    lab2) run_lab2 ;;
    verif) run_verif ;;
    flow) run_lint; run_sim; run_synth ;;
    *) echo 'Stages: lint sim synth flow lab1 lab2 verif' >&2; exit 2 ;;
esac
