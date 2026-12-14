# CY Lab 3: synthesize the Day 1 design, read area and timing (45 min)

Day 2 S1, Synthesis + Timing, after the synthesis demo. Pairs, any laptop with Yosys (or `pip install yowasp-yosys`).

**Goal:** turn the doorbell RTL into real Sky130 standard cells, read the cell count and area, and read worst slack from the mentor's timing report.

**Files:** `cy/labs/doorbell/03_synthesis_physical_design/` (`run_synth_yosys.sh`, `sky130_fd_sc_hd__tt_025C_1v80.lib`, `README.md`).

## Steps
1. **Run synthesis (10 min).** `cd cy/labs/doorbell/03_synthesis_physical_design` then `sh run_synth_yosys.sh`. It writes `synth.log` and `doorbell_top_netlist.v`.
2. **Read area (10 min).** Open the end of `synth.log`. Note the number of cells and the chip area. The pilot run gave 314 cells and 3,951 µm²: are you close? Which three cell types are most common, and why so many flip-flops (names with `df`)?
3. **Read the netlist (5 min).** Open `doorbell_top_netlist.v`. Find one flip-flop and one logic gate. This is what layout will place.
4. **Read timing (10 min).** The mentor shows the timing report for the 10 ns clock on the main screen. Note the worst slack. The pilot gave +4.2 ns before layout. Is timing met? What would happen at a 4 ns clock?
5. **Try one change (10 min, stretch).** In `../01_rtl/doorbell_top.v` change `DEBOUNCE_BITS = 16` to `8`, run synthesis again, and note the cell count. Which PPACT lens moved? Put it back afterwards.

## Exit check
Synthesis runs; each pair notes the cell count and area, and reads worst slack from the mentor's report. Stop on time: 45 minutes.
