# PD Lab 5: Route, fix congestion and timing
**Day 3 S1 (start routing, 50 min) and Day 3 S2 (100 min). Pairs.**

**Goal:** Route the design fully, read the routing results, and fix a congested version.

**Start (every lab):** in WSL (Ubuntu), `cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs`, then `python3 -m librelane --dockerized`. Type the `librelane ...` commands below inside that container shell. Runs land in `configs/runs/<tag>/`. To collect a run's numbers for your tables: `bash ../tools/capture_stages.sh <tag>`.

## Part A: start routing (Day 3 S1)
1. Run the full flow on the baseline: `librelane --run-tag l5_base base.json`
2. While it runs, open `*-openroad-globalrouting/` and then `*-openroad-detailedrouting/` as they appear.
3. **Exit check:** routing starts without errors.

## Part B: routing lab (Day 3 S2)
1. **Read the routed baseline (20 min).** Find the total wirelength, the via count, the detailed-routing DRC count (it should be 0), and the post-route setup and hold WNS. Open the final GDS in KLayout and find metal 1 to metal 5.
2. **Congested version (30 min).** Run `lab5_congested.json` (75% utilization, 90% density) with tag `l5_cong`.
   - It **fails** at clock tree synthesis with `[DPL-0036] Detailed placement failed`. Find that line in `runs/l5_cong/flow.log` and in the failing step folder.
   - Why? At 75% utilization and 90% target density, there is no space left to legalize the clock buffers and timing-repair cells.
3. **Fix (30 min).** Change at most two variables so the flow completes with 0 routing DRC and positive slack. Try lowering utilization and density in steps of 5. (A setting of 60% / 70% completes fully clean.) Write down what you changed and why.
4. **Share (20 min).** Two pairs each present their fix in 2 minutes.

| Run | Utilization/density | Wirelength | Vias | Route DRC | Setup WNS | Hold WNS | Runtime |
|---|---|---|---|---|---|---|---|
| l5_base | 40/50 | | | | | | |
| l5_cong | 75/90 | | | | | | |
| l5_fix | | | | | | | |

**Exit check:** You have a routed design.
