# FE Lab 4: guided floor plan and placement
**Day 2 S2, 70 min. Pairs. Tools: LibreLane 3.0.17 (OpenLane) on Sky130, on the PD-ready laptops.**

**Goal:** take the CPU8 core from RTL to a placed design and see how utilization and pin order shape it.

**Files:** `pd/labs/cpu8_pd/` (shared with the PD stream: do not edit `src/` or `base.json`).
`configs/base.json` (10 ns clock, 40% utilization), `configs/lab2_tight.json` (70%), `configs/lab2_pins.json` (pin order).

## Before you start (5 min)
Open the "CPU8 in OpenLane: the run config" slide. Read `configs/base.json` and say what each line sets. Only `cpu8_core` is hardened (71 flip-flops, about 215 gates); the 256-byte RAM stays outside, so its port becomes pins.

## Steps
1. **Open the flow (5 min).**
   ```bash
   cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs
   python3 -m librelane --dockerized
   ```
   Every command below is typed inside this container shell. Type commands without `#` comments.
2. **Floor plan (15 min).**
   ```
   librelane --run-tag fe_l4_base --to OpenROAD.GeneratePDN base.json
   librelane --last-run --flow OpenInOpenROAD base.json
   ```
   Write down the die and core size. Find the power rings, the stripes and the cell rows.
3. **Tighter core (10 min).** Same command with `--run-tag fe_l4_tight ... lab2_tight.json`. How much smaller is the core?
4. **Placement (20 min).**
   ```
   librelane --run-tag fe_l4_place --to OpenROAD.DetailedPlacement base.json
   librelane --last-run --flow OpenInKLayout base.json
   ```
   Zoom in on a row of cells. Find a flip-flop (`sky130_fd_sc_hd__dfrtp`) and an adder cell (`fa` or `xor`).
5. **Compare (10 min).** Run placement on `lab2_tight.json` too and open `runs/<tag>/final/metrics.csv` or the step reports.

| Run | Utilization | Core W x H (um) | Cells placed | Notes |
|---|---|---|---|---|
| fe_l4_base | 40% | | | |
| fe_l4_tight | 70% | | | |

## Exit check
The placed design opens in KLayout, and the table above is filled in.

## If something goes wrong
* `permission denied ... docker.sock`: see the Laptop Readiness Checklist, problems table.
* A run name already exists: add `--overwrite` or use a new `--run-tag`.
* Laptop too slow: watch the mentor's run on screen and fill the table from it.
