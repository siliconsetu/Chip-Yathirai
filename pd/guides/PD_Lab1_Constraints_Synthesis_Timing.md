# PD Lab 1: Constraints, synthesis, timing report
**Day 2 S2, 70 min. Work in pairs.** Design: CPU8 core on Sky130.

**Goal:** Constrain the design, synthesize it, and read the timing report. Find the worst path and explain it.

**Start (every lab):** in WSL (Ubuntu), `cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs`, then `python3 -m librelane --dockerized`. Type the `librelane ...` commands below inside that container shell. Runs land in `configs/runs/<tag>/`. To collect a run's numbers for your tables: `bash ../tools/capture_stages.sh <tag>`.

## Steps
1. **Read the constraints (10 min).** Open `constraints/cpu8_core.sdc` and answer these on your sheet:
   - What is the clock period in `base.json`?
   - How much of the period goes to the outside world on each I/O?
   - Why does `rst_n` have a false path?
2. **Baseline synthesis and timing (15 min).**
   `librelane --run-tag l1_base --to OpenROAD.STAPrePNR base.json`
   - Open `runs/l1_base/*-yosys-synthesis/reports/stat.rpt`. Write down the cell count, the area and the number of flip-flops.
   - Open the STA pre-PnR report folder `runs/l1_base/*-openroad-staprepnr/`. Write down the WNS and TNS for setup and hold.
3. **Squeeze the clock (15 min).** Run `lab1_fast.json` (4 ns) with tag `l1_fast`, up to the same step.
   - Did setup fail? Write down the WNS.
   - Find the worst path's start point and end point. Which register or instruction does it belong to? Hint: look for `pc`, `a`/`b`/`c` and the adder.
4. **Change the synthesis strategy (15 min).** Run `lab1_fast_delay.json` (4 ns, `DELAY 0`) with tag `l1_delay`.
   - Compare the area, the cell count and the WNS against `l1_fast`.
5. **Discuss (15 min).** If you had to fix a negative WNS, which would you change: the RTL, the constraints or the strategy? What does each fix cost?

## Record
| Run | Period | Cells | Area (um^2) | Setup WNS | Hold WNS |
|---|---|---|---|---|---|
| l1_base | 10 ns | | | | |
| l1_fast | 4 ns | | | | |
| l1_delay | 4 ns, DELAY 0 | | | | |

**Exit check:** You have read the timing report and named the worst path.
