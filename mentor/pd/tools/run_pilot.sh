#!/usr/bin/env bash
# Pilot: run every PD lab config (plus the FE Lab 4/5 base run) and collect metrics.
# Run INSIDE the LibreLane container, from pd/labs/cpu8_pd/configs:
#     bash ../../../../mentor/pd/tools/run_pilot.sh 2>&1 | tee pilot_log.txt
set -u
TOOLS="$(cd "$(dirname "$0")" && pwd)"
cd "$TOOLS/../../../pd/labs/cpu8_pd/configs"
t() { local s=$(date +%s); echo "=== $1 : ${*:2}"; librelane --run-tag "$1" "${@:2}" || echo "!!! $1 FAILED"; echo "=== $1 took $(( $(date +%s) - s )) s"; }

t p_base            base.json                                   # full flow: PD Labs 4-7 baseline, FE Labs 4-5
t p_l1_fast         --to OpenROAD.STAPrePNR lab1_fast.json
t p_l1_delay        --to OpenROAD.STAPrePNR lab1_fast_delay.json
t p_l2_tight        --to OpenROAD.GeneratePDN lab2_tight.json
t p_l2_pins         --to OpenROAD.GeneratePDN lab2_pins.json
t p_l3_dense        --to OpenROAD.GlobalRouting lab3_dense.json
t p_l5_cong         lab5_congested.json
t p_l7_fast         lab7_fast.json

# FE Lab 7 reference logic depth (expected 15)
yosys -q -p "read_verilog ../src/cpu8_core.v; synth -top cpu8_core; abc -g AND,NAND,OR,NOR,XOR,XNOR,MUX; ltp -noff" | tail -3 > fe_lab7_depth.txt || true

python3 "$TOOLS/collect_metrics.py"
echo "Send back: configs/pilot_results.csv, pilot_results.json, pilot_log.txt, fe_lab7_depth.txt"
