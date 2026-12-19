#!/bin/sh
# CY Lab 3 on any laptop: synthesize doorbell_top onto Sky130 cells with Yosys and report cell count and area.
# Usage: sh run_synth_yosys.sh [path/to/sky130_fd_sc_hd__tt_025C_1v80.lib]
# Yosys: from the free tools kit, or `pip install yowasp-yosys` (then the command is yowasp-yosys).
cd "$(dirname "$0")" || exit 1
LIBNAME=sky130_fd_sc_hd__tt_025C_1v80.lib
LIB=${1:-$LIBNAME}
if [ ! -f "$LIB" ]; then  # not in this folder: look in a Sky130 PDK install (ciel/volare, as on the PD laptops)
    for d in "${PDK_ROOT:-}" "$HOME/.ciel" "$HOME/.volare"; do
        [ -n "$d" ] && [ -d "$d" ] || continue
        f=$(find -L "$d" -maxdepth 7 -name "$LIBNAME" 2>/dev/null | head -1)
        [ -n "$f" ] && { LIB=$f; break; }
    done
fi
[ -f "$LIB" ] || { echo "Liberty file not found: $LIBNAME. Copy it into this folder from the USB kit or a PD laptop (~/.ciel/sky130A/libs.ref/sky130_fd_sc_hd/lib/), or give its path: sh run_synth_yosys.sh /path/to/$LIBNAME"; exit 1; }
echo "Liberty: $LIB"
YOSYS=$(command -v yosys || command -v yowasp-yosys) || { echo "Yosys not found"; exit 1; }
R=../01_rtl
"$YOSYS" -q -l synth.log -p "read_verilog $R/doorbell_top.v $R/debouncer.v $R/edge_detector.v $R/bcd_counter.v $R/seg7_decoder.v $R/blink_pulse.v $R/sleep_fsm.v; synth -top doorbell_top; ltp -noff; dfflibmap -liberty $LIB; abc -liberty $LIB; opt_clean; stat -liberty $LIB; write_verilog -noattr doorbell_top_netlist.v"
echo "Done: cell count and chip area are at the end of synth.log; the netlist is doorbell_top_netlist.v"
