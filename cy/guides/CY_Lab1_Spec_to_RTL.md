# CY Lab 1: spec to RTL, simulate (55 min)

Day 1 S3, RTL, after the RTL demo. Pairs, one laptop. Any laptop with Icarus Verilog (or Verilator).

**Goal:** write the doorbell's visitor counter from the spec, and make the code-bundle testbench pass on it. Stretch: the 7-segment decoder.

**Files:** `cy/labs/doorbell/lab1_starter/` (`bcd_counter.v`, `seg7_decoder.v`, `run_lab1.sh`) and `cy/labs/doorbell/docs/spec.md`. (`01_rtl/bcd_counter.v` and `01_rtl/seg7_decoder.v` are gate-level netlists of the reference: they make the full regression run, but you write the readable version.)

## Steps
1. **Read the requirement (5 min).** Spec FR2: count 0 to 9, wrap to 0 after 9. The counter steps once per `inc` pulse; `rst_n` low clears it.
2. **Run the starter first (5 min).** `cd cy/labs/doorbell/lab1_starter` then `sh run_lab1.sh`. It compiles and FAILS: count stays at 0. That is the testbench doing its job.
3. **Write the counter (20 min).** In `bcd_counter.v`, fill the TODO: when `inc` is high, count up by 1, and when `count` is 9 go back to 0. Use non-blocking assignment (`<=`) inside the clocked block.
4. **Simulate (10 min).** `sh run_lab1.sh` again until it prints `*** ALL TESTS PASSED ***`. Open the waveform: `gtkwave tb_bcd_counter.vcd`, add `clk`, `inc` and `count`, and find the wrap from 9 to 0.
5. **Stretch: the decoder (15 min).** In `seg7_decoder.v`, write digits 2 to 9. Draw each digit first; the bit order is `{g,f,e,d,c,b,a}`. Check with `sh run_lab1.sh decoder` until it prints `*** ALL 16 TESTS PASSED ***`.

## Common mistakes
* `count <= count + 1` with no wrap: test 3 fails (count goes to 10).
* Wrapping at 10 instead of 9: the check after the ninth press fails.
* Using `=` in the clocked block: it may pass here but is a habit to break; ask a volunteer why.

## Exit check
`run_lab1.sh` prints `ALL TESTS PASSED` for your counter. Stop on time: 55 minutes; finish in the 17:00 follow-up hour if needed. Keep your `bcd_counter.v`: Lab 2 tests it.
