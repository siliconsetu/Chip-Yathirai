# FE Lab 7: refactor CPU8 for timing
**Starts Day 3 S2 (60 min), continues Day 3 S3 (90 min). Pairs. Tools: Yosys and Verilator or Icarus.**

**Goal:** find CPU8's longest path, shorten it without breaking the tests, and compare the numbers before and after.

## Steps
1. **Measure the baseline (10 min).**
   ```bash
   cd ~/Chip-Yathirai/fe/labs/cpu8
   yosys -p "read_verilog rtl/cpu8_core.v; synth -top cpu8_core; abc -g AND,NAND,OR,NOR,XOR,XNOR,MUX; opt_clean; ltp -noff; stat"
   ```
   Write down the `length=` of the longest path and the number of cells.
2. **Find the worst path (20 min).** Read the `ltp` listing: which signal does it start at, and which flip-flop does it end at? Explain the path in words. Hint: it ends at `carry`.
3. **Plan a fix (15 min).** Options to discuss: a faster adder structure; splitting the work over two clock cycles; registering an intermediate value. Note what each costs (cycles, area).
4. **Refactor (Day 3 S3, 60 min).** Work on a copy: `cp rtl/cpu8_core.v rtl/cpu8_core_orig.v`. After every change:
   ```bash
   iverilog -g2012 -o sim.out tb/tb_cpu8.v rtl/cpu8_top.v rtl/ram256.v rtl/cpu8_core.v && vvp -n sim.out
   ```
   The tests must still pass. Then re-measure.
5. **Compare (20 min).** Fill in the table and write two sentences on the trade-off.

| Version | Longest path (gate levels) | Cells | Cycles for Fibonacci n=3 | Tests |
|---|---|---|---|---|
| Original | 15 | 286 (71 FF + 215 gates) | 130 | pass |
| Yours | | | | |

## Hints (open only if stuck)
* The tool re-maps logic, so rewriting the adder as a different formula often gives the same depth. Changing *what happens in each cycle* changes depth for sure.
* The state machine has a spare use for S_MRD when the instruction is ADD.

## Exit check
Each pair has found its worst path. Timing is better (lower depth) with the tests passing, or the reasons are written down.
