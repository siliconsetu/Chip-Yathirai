#!/bin/sh
# CY Lab 2: run your testbench twice: on your Lab 1 counter (should PASS)
# and on a counter with a hidden bug (should FAIL). Then run the full regression.
# Usage: sh run_lab2.sh
cd "$(dirname "$0")" || exit 1
echo "== 1. Your testbench on your Lab 1 counter (expect PASS)"
iverilog -o mine.vvp tb_my_counter.v ../lab1_starter/bcd_counter.v && vvp mine.vvp | grep -E '^(PASS|FAIL)'
echo "== 2. Your testbench on the buggy counter (expect FAIL)"
iverilog -o buggy.vvp tb_my_counter.v bcd_counter_buggy.v && vvp buggy.vvp | grep -E '^(PASS|FAIL)'
echo "== 3. Full doorbell regression (expect PASSED: 7/7)"
sh ../02_testbenches/run_iverilog.sh | tail -1
