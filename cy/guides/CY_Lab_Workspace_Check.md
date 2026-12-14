# CY Day 1 S1 lab: workspace check (15 min)

Day 1, Intro + Architecture, after the flow demo and the CY-G1 card sort. Pairs, one laptop.

**Goal:** find your way around the lab kit, see a real chip design pass its tests, and name the 9 flow stages in order.

## Steps
1. Open the `Chip-Yathirai` folder (from `Chip-Yathirai_repo.zip` or the copy already on the laptop). Open `cy/labs/doorbell/`.
2. Match each folder to a flow stage. Write the stage name next to it in a text file `workspace_notes.txt`:
   * `docs/spec.md`
   * `01_rtl/`
   * `02_testbenches/`
   * `03_synthesis_physical_design/`
3. Open `docs/spec.md`. Find FR2 (the counter) and NFR3 (the clock speed). You will build against these in Lab 1.
4. In a terminal: `cd cy/labs/doorbell/02_testbenches` then `sh run_iverilog.sh`. You should see `PASSED: 7/7`. (Verilator laptops: `sh run_verilator.sh`.)
5. Open one waveform: `gtkwave tb_bcd_counter.vcd`. Add `count` and watch it go 0 to 9 and wrap.
6. In `workspace_notes.txt`, write the 9 flow stages in order, from specification to GDSII, the same order as the CY-G1 card sort.

## Exit check
The regression prints `PASSED: 7/7`, and the pair can name the 9 flow stages in order without looking. Stop on time: 15 minutes.

## If you get stuck
`iverilog: command not found`: you are on the wrong laptop, or the free tools are not on the path. Call a volunteer.
