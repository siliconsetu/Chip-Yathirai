# CY Lab 1: spec to RTL, simulate (55 min)

Day 1 S3, RTL, after the RTL demo. Pairs, one licensed laptop, inside Crucible.

**Goal:** write the doorbell's visitor counter from the spec, and make the code-bundle testbench pass on it. Stretch: the 7-segment decoder.

**Files:** `cy/labs/doorbell/lab1_starter/` (`bcd_counter.v`, `seg7_decoder.v`, `run_lab1.sh`) and `cy/labs/doorbell/docs/spec.md`. (`01_rtl/bcd_counter.v` and `01_rtl/seg7_decoder.v` are gate-level netlists of the reference: they make the full regression run, but you write the readable version.)

## Run it in Crucible (set up once, 5 min)
On the licensed laptop, open the Crucible terminal (WSL) and go to the doorbell unit:

```bash
cd ~/Chip-Yathirai/crucible/chipyatra_doorbell    # where the lab kit was unzipped
igny workspace sync                               # once per laptop; already done on Day 0
igny run make sim                                 # check: Doorbell simulation: 7/7 testbenches passed
```

You edit the files in `cy/labs/doorbell/lab1_starter/` in any editor (VS Code or the Crucible editor). Crucible's `lab1` stage lints your counter with Verilator and simulates it with Icarus against the code-bundle testbench. Results go in `crucible/chipyatra_doorbell/02_sim/lab1/`.

No Crucible on this laptop? Use `sh run_lab1.sh` in `lab1_starter/` instead: same testbench, same result.

## Steps
1. **Read the requirement (5 min).** Spec FR2: count 0 to 9, wrap to 0 after 9. The counter steps once per `inc` pulse; `rst_n` low clears it.
2. **Run the starter first (5 min).** In the doorbell unit: `igny run make lab1`. It compiles and FAILS: count stays at 0. That is the testbench doing its job.
3. **Write the counter (20 min).** In `bcd_counter.v`, fill the TODO: when `inc` is high, count up by 1, and when `count` is 9 go back to 0. Use non-blocking assignment (`<=`) inside the clocked block.
4. **Simulate (10 min).** `igny run make lab1` again until it prints `PASS Lab 1`. Read `02_sim/lab1/lint.txt` too: fix any Verilator warning in your code. Open the waveform: `gtkwave 02_sim/lab1/tb_bcd_counter.vcd`, add `clk`, `inc` and `count`, and find the wrap from 9 to 0.
5. **Stretch: the decoder (15 min).** In `seg7_decoder.v`, write digits 2 to 9. Draw each digit first; the bit order is `{g,f,e,d,c,b,a}`. Check with `LAB1_DECODER=1 igny run make lab1` until it prints `PASS Lab 1` (the decoder test is included).

## Common mistakes
* `count <= count + 1` with no wrap: test 3 fails (count goes to 10).
* Wrapping at 10 instead of 9: the check after the ninth press fails.
* Using `=` in the clocked block: it may pass here but is a habit to break; ask a volunteer why.

## Exit check
`igny run make lab1` prints `PASS Lab 1` for your counter. Stop on time: 55 minutes; finish in the 17:00 follow-up hour if needed. Keep your `bcd_counter.v`: Lab 2 tests it.
