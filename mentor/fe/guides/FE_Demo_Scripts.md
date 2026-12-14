# FE demo scripts (mentor drives the main screen)

Each demo is tested on the commands below. Students watch and note one question; repeat the key point at the end.

## Demo 1: DRC and LVS (Day 2 S3, 15 min, OpenLane/LibreLane on Sky130)
**Before the session:** run the full flow once and make the broken copy, in the LibreLane container, in `pd/labs/cpu8_pd/configs`:
```
librelane --run-tag demo_base base.json
bash ../../../../mentor/pd/tools/make_lab6_broken.sh demo_base
```
**On screen:**
1. (3 min) `librelane --last-run --flow OpenInKLayout base.json`. Show the layers, a standard-cell row, a power stripe.
2. (4 min) Open `runs/demo_base/*-magic-drc/` and `*-netgen-lvs/`. Point at "0 violations" and "Circuits match uniquely".
3. (6 min) Open `broken_drc_lvs/` in KLayout and load its DRC marker file. Click one marker, name the rule (spacing or width), show the LVS report line with the port mismatch. The key is in `broken_drc_lvs_KEY/` (do not project it).
4. (2 min) Key point: DRC checks shapes against the rules; LVS checks the shapes still make the circuit you designed.

## Demo 2: coding guidelines and timing in the tool (Day 3 S1, 20 min, Verilator and Yosys)
```bash
cd ~/Chip-Yathirai/fe/labs/cpu8
mkdir -p /tmp/demo && cp rtl/*.v /tmp/demo/ && cd /tmp/demo
```
1. (5 min) Clean baseline: `verilator --lint-only -Wall --top-module cpu8_top *.v` prints nothing. `yosys -p "read_verilog cpu8_core.v; synth -top cpu8_core; stat"` shows no latch.
2. (7 min) Make a latch: `sed -i '/default: mem_addr = pc;/d' cpu8_core.v`. Lint again: Verilator prints **CASEINCOMPLETE** and **LATCH ... 'mem_addr'**. Yosys prints "Latch inferred for signal mem_addr". Show the missing line, put it back with `cp ~/Chip-Yathirai/fe/labs/cpu8/rtl/cpu8_core.v .`.
3. (5 min) Logic depth: `yosys -p "read_verilog cpu8_core.v; synth -top cpu8_core; abc -g AND,NAND,OR,NOR,XOR,XNOR,MUX; opt_clean; ltp -noff"`. Read the result: **length=15**, from `b` to `carry`. This is the path Lab 7 will attack.
4. (3 min) Key point: tools catch guideline breaks early; logic depth is the first timing number you can get without a library.

## Demo 3: fix a failing path (Day 3 S2, 15 min, Yosys)
```bash
cd ~/Chip-Yathirai/fe/labs/cpu8
M="synth -top cpu8_core; abc -g AND,NAND,OR,NOR,XOR,XNOR,MUX; opt_clean; ltp -noff; stat"
yosys -p "read_verilog rtl/cpu8_core.v; $M" | grep -E "length=|Number of cells"
yosys -p "read_verilog ../../../mentor/fe/cpu8/lab7/cpu8_core_lab7.v; $M" | grep -E "length=|Number of cells"
```
1. (4 min) Before: **length=15**, 286 cells. Say: at 1 ns per gate level, the clock can't be faster than about 15 ns.
2. (5 min) Show the change in `mentor/fe/cpu8/lab7/cpu8_core_lab7.v`: ADD adds the low nibble in DECODE and the high nibble in S_MRD.
3. (3 min) After: **length=10**, 292 cells. Prove it still works:
   `iverilog -g2012 -o s.out tb/tb_cpu8.v rtl/cpu8_top.v rtl/ram256.v ../../../mentor/fe/cpu8/lab7/cpu8_core_lab7.v && vvp -n s.out | tail -1` prints ALL TESTS PASSED.
4. (3 min) Key point: the trade-off. ADD takes one more cycle (Fibonacci n=3: 130 to 133 cycles), but every cycle can be about a third shorter.
Do not show the whole refactor file for long: Lab 7 asks students to find their own fix.
