#!/usr/bin/env bash
# Chip Yathirai CPU8: Crucible-style stage runner (lint, sim, verify, synth).
# RTL and testbenches come from fe/labs/cpu8 in this repo (single master copy).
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
NAME=CPU8; TOP=cpu8_core; PERIOD_PS=10000
SRC=../../fe/labs/cpu8
# Reference benches live in the mentor folder. Without it (student copy), verify uses the Lab 8 starter
# and the uvm stage uses the Lab 9 starter.
MENTOR=../../mentor/fe/cpu8
if [ -f "$MENTOR/lab8/tb_lab8.sv" ]; then LAB8_TB="$(cd "$MENTOR/lab8" && pwd)/tb_lab8.sv"; else LAB8_TB=starter/lab8/tb_lab8.sv; fi
if [ -f "$MENTOR/uvm/run.sh" ]; then UVM_DIR="$MENTOR/uvm"; else UVM_DIR="$SRC/starter/lab9"; fi
RTL_FILES="$SRC/rtl/cpu8_core.v"
run_lint() {
    R verilator --lint-only -Wall --top-module cpu8_top $SRC/rtl/*.v |& tee 00_lint/lint_report.txt
    echo "PASS CPU8 lint"
}
run_sim() {
    ( cd $SRC && R iverilog -g2012 -o "$OLDPWD/02_sim/cpu8_sim.out" tb/tb_cpu8.v rtl/*.v )
    ( cd $SRC && R vvp -n "$OLDPWD/02_sim/cpu8_sim.out" ) | tee 02_sim/simulation.log
    grep -q 'ALL TESTS PASSED' 02_sim/simulation.log
    ( cd $SRC && R vvp -n "$OLDPWD/02_sim/cpu8_sim.out" +inject_failure ) > 02_sim/negative_control.log 2>&1 || true
    if grep -q 'ALL TESTS PASSED' 02_sim/negative_control.log; then echo 'Injected failure incorrectly passed' >&2; return 1; fi
    echo "PASS CPU8 simulation (Fibonacci 0..14, illegal opcode) and negative control"
}
run_verify() {
    ( cd $SRC && R verilator --binary --timing --assert -Wno-fatal -Wno-lint --Mdir "$OLDPWD/03_verification/obj_lab8" --top-module tb_lab8 tb/common/cpu8_pkg.sv "$LAB8_TB" rtl/*.v tb/common/cpu8_sva.sv >/dev/null )
    ( cd $SRC && "$OLDPWD/03_verification/obj_lab8/Vtb_lab8" ) | tee 03_verification/lab8.log
    grep -q 'LAB 8: ALL TESTS PASSED' 03_verification/lab8.log
    echo "PASS CPU8 Lab 8 class-based testbench (with assertions)"
}
run_uvm() {
    ( cd "$UVM_DIR" && COUNT=${COUNT:-100} bash run.sh ) | tee 03_verification/uvm.log
    grep -q 'CPU8 UVM TEST PASSED' 03_verification/uvm.log
    echo "PASS CPU8 UVM regression"
}

case "${1:-flow}" in
    lint) run_lint ;;
    sim) run_sim ;;
    verify) run_verify ;;
    uvm) run_uvm ;;
    synth) run_synth ;;
    flow) run_lint; run_sim; run_verify; run_synth ;;
    *) echo 'Stages: lint sim verify uvm synth flow' >&2; exit 2 ;;
esac
