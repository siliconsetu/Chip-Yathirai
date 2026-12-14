#!/bin/sh
# CY-T1 clue 4: run this in the Crucible terminal on the licensed laptop.
# It runs the doorbell lint through Crucible (igny run) and prints the code word only when that works.
cd "$(dirname "$0")" || exit 1
command -v igny >/dev/null 2>&1 || { echo "Crucible (igny) not found: activate Crucible, then try again"; exit 1; }
R=../doorbell/01_rtl
igny run verilator --lint-only -Wno-fatal --top-module doorbell_top $R/doorbell_top.v $R/debouncer.v \
  $R/edge_detector.v $R/bcd_counter.v $R/seg7_decoder.v $R/blink_pulse.v $R/sleep_fsm.v > crucible_check.log 2>&1 \
  || { echo "Crucible run failed (see crucible_check.log): call the tech POC"; exit 1; }
echo "Crucible run OK. Code word: CRUCIBLE-47"
