# PD Lab 5: Route, fix congestion and timing
**Day 3 S1 (start routing, 50 min) and Day 3 S2 (100 min). Pairs.**

**Goal:** Route the design fully, read the routing results, and fix a congested version.

## Part A: start routing (Day 3 S1)
1. Run the full flow on the baseline: `librelane --run-tag l5_base base.json`
2. While it runs, open `*-openroad-globalrouting/` and then `*-openroad-detailedrouting/` as they appear.
3. **Exit check:** routing starts without errors.

## Part B: routing lab (Day 3 S2)
1. **Read the routed baseline (20 min).** Find the total wirelength, the via count, the detailed-routing DRC count (it should be 0), and the post-route setup and hold WNS. Open the final GDS in KLayout and find metal 1 to metal 5.
2. **Congested version (30 min).** Run `lab5_congested.json` (75% utilization, 90% density) with tag `l5_cong`.
   - Does detailed routing finish? How many DRC violations are left? How long did it take compared with the baseline?
3. **Fix (30 min).** Change at most two variables to bring it to 0 routing DRC with positive slack. Write down what you changed and why.
4. **Share (20 min).** Two pairs each present their fix in 2 minutes.

| Run | Utilization/density | Wirelength | Vias | Route DRC | Setup WNS | Hold WNS | Runtime |
|---|---|---|---|---|---|---|---|
| l5_base | 40/50 | | | | | | |
| l5_cong | 75/90 | | | | | | |
| l5_fix | | | | | | | |

**Exit check:** You have a routed design.
