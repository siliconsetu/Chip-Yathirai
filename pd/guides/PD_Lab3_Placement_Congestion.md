# PD Lab 3: Placement, congestion report, fix hotspots
**Day 2 S3, 30 min. Pairs.** Unfinished work goes to the 17:00 follow-up hour.

**Goal:** Place the cells, read the placement and early routing metrics, and see how density causes congestion.

**Start (every lab):** in WSL (Ubuntu), `cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs`, then `python3 -m librelane --dockerized`. Type the `librelane ...` commands below inside that container shell. Runs land in `configs/runs/<tag>/`. To collect a run's numbers for your tables: `bash ../tools/capture_stages.sh <tag>`.

## Steps
1. **Baseline placement (10 min).** `librelane --run-tag l3_base --to OpenROAD.GlobalRouting base.json`
   - Write down the utilization and the wirelength from the placement steps.
   - Open the global routing log (`*-openroad-globalrouting/`). Find the table with `Total Overflow` and write down the met1 and met2 usage (%) and the overflow.
2. **Dense placement (10 min).** Run `lab3_dense.json` (55% utilization, 70% density) up to the same step, with tag `l3_dense`.
   - Compare the met1/met2 usage and the overflow. This core is small, so the overflow may stay at 0: then the usage % is your congestion measure. In the OpenROAD GUI, turn on the routing congestion heat map and screenshot it.
3. **Fix it (10 min).** (Note: at 70% utilization with 85% density, detailed placement fails with `DPL-0036`, because there is no room left for buffers.) Make one change: lower `PL_TARGET_DENSITY_PCT` or lower `FP_CORE_UTIL`. Re-run and show that the met1/met2 usage (and overflow, if any) drops.

| Run | Utilization | Density | Wirelength | met1 / met2 usage (%) | GRT overflow |
|---|---|---|---|---|---|
| l3_base | 40 | 50 | | | |
| l3_dense | 55 | 70 | | | |
| l3_fix | | | | | |

**Exit check:** Placement is done and the congestion hotspots are reduced.
