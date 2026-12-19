# CY Lab 2: testbench and simulation of the Lab 1 design (60 min)

Day 1 S4, Verification, after the testbench slides. Same pairs as Lab 1.

**Goal:** write your own self-checking testbench for your Lab 1 counter. A good testbench says PASS on a correct design and FAIL on a broken one: you prove both.

**Files:** `cy/labs/doorbell/lab2_starter/` (`tb_my_counter.v`, `bcd_counter_buggy.v`, `run_lab2.sh`). It uses your counter from `lab1_starter/bcd_counter.v`. Run it in Crucible from `crucible/chipyatra_doorbell` with `igny run make lab2` (without Crucible: `sh run_lab2.sh` in `lab2_starter/`).

## Steps
1. **Read the starter (10 min).** Find the clock (`always #5`), the reset, the `pulse_inc` task and the `check` task. Run `igny run make lab2`: with no tests written, your testbench says PASS even on the buggy counter. A testbench that checks nothing passes everything.
2. **Test 1, count up (15 min).** Pulse `inc` nine times; after each pulse check the count is 1, 2 ... 9. (A `for` loop and `check(i, "count up")`.)
3. **Test 2, the corner case (10 min).** One more pulse: the count must wrap to 0.
4. **Test 3, hold (5 min).** Keep `inc` low for 5 clocks; the count must not move.
5. **Prove it (10 min).** `igny run make lab2` must end with `PASS Lab 2` (PASS on your counter, FAIL on the buggy one), and `igny run make sim` must show 7/7. Find in the waveform (`gtkwave 02_sim/lab2/tb_my_counter.vcd`) where the buggy counter goes wrong. What is the bug?
6. **Compare (10 min).** Open `02_testbenches/tb_bcd_counter.v`. What does the code bundle's testbench check that yours does not, or the other way round?

## Exit check
Your testbench prints PASS for your Lab 1 counter and FAIL for the buggy one. Stop on time: 60 minutes.
