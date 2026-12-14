#!/bin/sh
# CY Lab 1: simulate YOUR counter (and decoder) against the code-bundle testbenches.
# Usage: sh run_lab1.sh            (counter only)
#        sh run_lab1.sh decoder    (stretch: the decoder too)
# Needs Icarus Verilog (iverilog). With Verilator instead:
#   verilator --binary --timing -Wno-fatal ../02_testbenches/tb_bcd_counter.v bcd_counter.v && ./obj_dir/Vtb_bcd_counter
cd "$(dirname "$0")" || exit 1
T=../02_testbenches
iverilog -o tb_bcd_counter.vvp $T/tb_bcd_counter.v bcd_counter.v && vvp tb_bcd_counter.vvp
if [ "$1" = "decoder" ]; then
  iverilog -o tb_seg7_decoder.vvp $T/tb_seg7_decoder.v seg7_decoder.v && vvp tb_seg7_decoder.vvp
fi
echo "Waveform: gtkwave tb_bcd_counter.vcd"
