#!/bin/sh
# Chip Yathirai - RTL coding session: sleep FSM
# Usage (from this folder): sh run_fsm_session.sh
cd "$(dirname "$0")" || exit 1
echo "== 1. Simulate the two-part sleep FSM against the one-block original"
iverilog -o tb_2p.vvp tb_sleep_fsm_2p.v sleep_fsm_2p.v ../01_rtl/sleep_fsm.v && vvp tb_2p.vvp
echo
echo "== 2. Synthesis check: the clean FSM has flip-flops and no latches"
yosys -p "read_verilog sleep_fsm_2p.v; proc; opt; stat" 2>&1 | grep -E "atch inferred|adff|Number of cells"
echo
echo "== 3. Pitfall hunt: what does synthesis say about the buggy file?"
yosys -p "read_verilog sleep_fsm_buggy.v; proc; opt" 2>&1 | grep -E "^Latch inferred" || echo "no latch found"
