# FE Lab 9: UVM testbench with scoreboard and coverage
**Starts Day 4 S1 (70 min), continues Day 4 S2 (80 min). Pairs. Tools: Verilator 5.052 (not Crucible's 5.047), UVM 2020-3.2, z3.**

**Goal:** finish a UVM bench that runs random CPU8 programs, checks every one against the reference model, and measures functional coverage.

**Files:** `starter/lab9/cpu8_uvm_pkg.sv` (yours: scoreboard compare and two covergroups missing), `starter/lab9/run.sh`. Support files (do not edit): `tb/uvm/cpu8_if.sv`, `tb/uvm/tb_top.sv`, `tb/uvm/uvm-2020.3.2/`, `tb/common/cpu8_pkg.sv`.

## Steps
1. **First build (Day 4 S1, 15 min).** `cd ~/Chip-Yathirai/fe/labs/cpu8/starter/lab9 && COUNT=20 sh run.sh`. The first build compiles UVM and takes a few minutes; later runs reuse it. Use `sh run.sh rebuild` after you edit the .sv file.
2. **Read the bench (15 min).** Find the sequence, driver, monitor, scoreboard and coverage classes. Draw how they connect (the "UVM in one picture" slide).
3. **Scoreboard compare (Day 4 S1, 40 min).** Fill in the TODO in `write_res`: fail on timeout, or if outs, carry or illegal differ; count `failed`; report with `uvm_error`. Then check it works: in `rtl/cpu8_core.v` copy, make ADD add 1 extra when A = 0xFF, rerun with COUNT=300, and see mismatches.
4. **Coverage (Day 4 S2, 50 min).** Add `cg_add` (ADD operand corners 0, FF and mid, plus their cross) and `cg_flags` (carry, JMPDNZ taken). Run COUNT=300 and read the report from `verilator_coverage`.
5. **Close the holes (Day 4 S2, 30 min).** In `tb/common/cpu8_pkg.sv`, try `8'hFF:=15` instead of `:/15` in `c_data`. Coverage falls: why? Put `:/` back.

## Exit check
COUNT=300 runs with 0 mismatches, the coverage report is generated, and the target is 100%. Reference result: 300 programs, 0 mismatches, 100% (32/32). The seeded bug is caught in 17 of 300.

**Limits:** Verilator's `get_coverage()` returns 0, so read `verilator_coverage` instead; see the simulator slide.
