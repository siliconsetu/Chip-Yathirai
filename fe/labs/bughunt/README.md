# FE-T1: bug treasure hunt (Day 3 S4, 20 min, teams of 4)

This folder holds CPU8 split into four blocks. Someone has planted **8 bugs** in them, two per file:

| File | Block |
|---|---|
| `rtl/pc.v` | program counter |
| `rtl/decode.v` | instruction decoder |
| `rtl/alu.v` | ADD and DEC |
| `rtl/cpu8_core.v` | registers, memory control, control FSM |

`cpu8_top.v` and `ram256.v` are correct; do not edit them or `tb/tb_hunt.v`.

## How to play
1. Open FE-T1 on the Hall-FE activity hub. It shows your first clue.
2. Run the checks: `sh run_hunt.sh`
3. The run stops at the first stage that still fails and names the file to open. Fix the bug, run again.
4. Each fixed stage prints a code word. Type it on the hub to unlock the next clue.
5. Lint helps: `verilator --lint-only -Wall --top-module cpu8_top rtl/*.v`

The ISA is on the "CPU8 instruction set" slide and in `../cpu8/rtl/cpu8_core.v`. Scoring: 1 point per code word; ties go to the faster team.
