#!/bin/sh
# Run all 7 doorbell testbenches with Verilator 5.x. Usage: sh run_verilator.sh
cd "$(dirname "$0")" || exit 1
R=../01_rtl
ALL="$R/debouncer.v $R/edge_detector.v $R/bcd_counter.v $R/seg7_decoder.v $R/blink_pulse.v $R/sleep_fsm.v"
pass=0; total=0
run() { # $1 = testbench top, rest = sources
  tb=$1; shift; total=$((total+1))
  rm -rf obj_$tb
  if verilator --binary --timing -Wall -Wno-fatal -Mdir obj_$tb --top-module $tb $tb.v "$@" >obj_$tb.log 2>&1 \
     && { ./obj_$tb/V$tb >obj_$tb.out 2>&1; grep -q PASS obj_$tb.out; } && ! grep -q FAIL obj_$tb.out; then
    pass=$((pass+1)); echo "PASS  $tb"
  else echo "FAIL  $tb  (see obj_$tb.log / obj_$tb.out)"; fi
}
run tb_debouncer $R/debouncer.v
run tb_edge_detector $R/edge_detector.v
run tb_bcd_counter $R/bcd_counter.v
run tb_seg7_decoder $R/seg7_decoder.v
run tb_sleep_fsm $R/sleep_fsm.v
run tb_doorbell_top $R/doorbell_top.v $ALL
run tb_doorbell_top_lowpower $R/doorbell_top_lowpower.v $ALL
echo "PASSED: $pass/$total"
