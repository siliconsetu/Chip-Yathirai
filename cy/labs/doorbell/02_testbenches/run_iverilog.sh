#!/bin/sh
# Run all 7 doorbell testbenches with Icarus Verilog (iverilog). Usage: sh run_iverilog.sh
cd "$(dirname "$0")" || exit 1
R=../01_rtl
ALL="$R/debouncer.v $R/edge_detector.v $R/bcd_counter.v $R/seg7_decoder.v $R/blink_pulse.v $R/sleep_fsm.v"
pass=0; total=0
run() { # $1 = testbench top, rest = sources
  tb=$1; shift; total=$((total+1))
  if iverilog -o $tb.vvp $tb.v "$@" >obj_$tb.log 2>&1 \
     && { vvp $tb.vvp >obj_$tb.out 2>&1; grep -q PASS obj_$tb.out; } && ! grep -q FAIL obj_$tb.out; then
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
