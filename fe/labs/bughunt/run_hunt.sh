#!/bin/sh
# FE-T1 bug hunt: compile and run the checks. Usage: sh run_hunt.sh
cd "$(dirname "$0")"
if command -v iverilog >/dev/null 2>&1; then
    iverilog -g2012 -o hunt.out tb/tb_hunt.v rtl/*.v && vvp -n hunt.out
else
    verilator --binary --timing -Wno-fatal -Wno-lint --Mdir obj_hunt --top-module tb_hunt tb/tb_hunt.v rtl/*.v >/dev/null && ./obj_hunt/Vtb_hunt
fi
