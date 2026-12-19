# FE Day 3 S1 lab: load CPU8 and synthesize
**Day 3 S1, 25 min, after the role-play, concept and demo. Pairs. Tools: Verilator (Crucible) or Icarus, and Yosys.**

**Goal:** the CPU8 you played this morning, as RTL: run its tests, lint it, synthesize it, and match the coding guidelines to real lines.

## Steps
1. **Get the files (3 min).** `cd ~/Chip-Yathirai/fe/labs/cpu8` (no clone yet? unzip `Chip-Yathirai_repo.zip` from the USB kit into your home folder).
2. **Simulate (5 min).**
   ```bash
   verilator --binary --timing --top-module tb_cpu8 tb/tb_cpu8.v rtl/*.v && ./obj_dir/Vtb_cpu8
   ```
   Crucible laptops: `cd ~/Chip-Yathirai/crucible/chipyatra_cpu8/02_sim && igny run make`.
   Expect **ALL TESTS PASSED**. Find iterations=3 in the output: out=5, as in the role-play.
3. **Lint (3 min).** `verilator --lint-only -Wall --top-module cpu8_top rtl/*.v` gives no warnings.
4. **Synthesize (7 min).** `yosys -s synth/synth.ys`. Write down the flip-flop and gate counts (about 71 and 215). Search the log for "Latch inferred": there should be none.
5. **Guidelines hunt (7 min).** For each guideline on the slides, find the line in `rtl/cpu8_core.v` that follows it: one reset style, non-blocking in the clocked block, defaults in the combinational block, a `default` branch in every case.

## Exit check
Tests pass, lint is clean, the synthesis numbers are written down, and you can point to three guidelines in the code.
