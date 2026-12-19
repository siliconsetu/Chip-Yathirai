# PD Lab 2: Floor plan and power plan
**Day 2 S3, 35 min. Pairs.**

**Goal:** See how utilization sets the core size, place the pins on purpose, and look at the power grid.

**Start (every lab):** in WSL (Ubuntu), `cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs`, then `python3 -m librelane --dockerized`. Type the `librelane ...` commands below inside that container shell. Runs land in `configs/runs/<tag>/`. To collect a run's numbers for your tables: `bash ../tools/capture_stages.sh <tag>`.

## Steps
1. **Baseline (10 min).** `librelane --run-tag l2_base --to OpenROAD.GeneratePDN base.json`
   then `librelane --last-run --flow OpenInOpenROAD base.json`
   - Write down the die and core size from `*-openroad-floorplan/` (or the metrics).
   - Find the power rings, the stripes and the standard-cell rails in the GUI.
2. **Tighter core (10 min).** Run `lab2_tight.json` (70% utilization) up to `OpenROAD.GeneratePDN`.
   - How much smaller is the core? What do you expect at placement?
3. **Pin order (10 min).** Run `lab2_pins.json`, which uses `constraints/pin_order.cfg`.
   - Check in the GUI that the memory address pins are on the north side and the read data pins are on the south side.
   - Why should all 8 bits of a bus sit together?
4. **Wrap-up (5 min).** Sketch the floor plan you would choose and say why.

| Run | Utilization | Core W x H (um) | Notes |
|---|---|---|---|
| l2_base | 40% | | |
| l2_tight | 70% | | |

**Exit check:** The floor plan is done and the pin sides are confirmed.
