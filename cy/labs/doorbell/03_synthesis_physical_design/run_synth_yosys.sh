#!/bin/sh
# CY Lab 3 on any laptop: synthesize doorbell_top onto Sky130 cells with Yosys and report cell count and area.
# Usage: sh run_synth_yosys.sh [path/to/sky130_fd_sc_hd__tt_025C_1v80.lib]
# Yosys: from the free tools kit, or `pip install yowasp-yosys` (then the command is yowasp-yosys).
cd "$(dirname "$0")" || exit 1
LIB=${1:-sky130_fd_sc_hd__tt_025C_1v80.lib}
[ -f "$LIB" ] || { echo "Liberty file not found: $LIB (it ships in the lab kit)"; exit 1; }
YOSYS=$(command -v yosys || command -v yowasp-yosys) || { echo "Yosys not found"; exit 1; }
R=../01_rtl
"$YOSYS" -q -l synth.log -p "read_verilog $R/doorbell_top.v $R/debouncer.v $R/edge_detector.v $R/bcd_counter.v $R/seg7_decoder.v $R/blink_pulse.v $R/sleep_fsm.v; synth -top doorbell_top; ltp -noff; dfflibmap -liberty $LIB; abc -liberty $LIB; opt_clean; stat -liberty $LIB; write_verilog -noattr doorbell_top_netlist.v"
echo "Done: cell count and chip area are at the end of synth.log; the netlist is doorbell_top_netlist.v"
