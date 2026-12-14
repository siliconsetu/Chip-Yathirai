#!/bin/sh
# CY-T1 clue 2: simulate the full doorbell chip with Icarus Verilog.
cd "$(dirname "$0")" || exit 1
R=../doorbell/01_rtl
iverilog -o tb_doorbell_top.vvp ../doorbell/02_testbenches/tb_doorbell_top.v $R/doorbell_top.v \
  $R/debouncer.v $R/edge_detector.v $R/bcd_counter.v $R/seg7_decoder.v $R/blink_pulse.v $R/sleep_fsm.v \
  || { echo "Icarus did not compile: call the tech POC"; exit 1; }
vvp tb_doorbell_top.vvp > sim.log 2>&1
cat sim.log
if grep -q FAIL sim.log || ! grep -q PASS sim.log; then echo "Simulation did not pass: call the tech POC"; exit 1; fi
echo "PASS. Code word: BELL-22"
echo "Next: open the waveform with  gtkwave tb_doorbell_top.vcd  (look inside dut)"
