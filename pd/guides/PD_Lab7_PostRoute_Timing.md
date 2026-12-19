# PD Lab 7: Post-route timing check
**Day 3 S4, 45 min. Pairs.**

**Goal:** Read multi-corner timing after routing, with real parasitics, and close a failing run with resizer and ECO-style settings.

**Start (every lab):** in WSL (Ubuntu), `cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs`, then `python3 -m librelane --dockerized`. Type the `librelane ...` commands below inside that container shell. Runs land in `configs/runs/<tag>/`. To collect a run's numbers for your tables: `bash ../tools/capture_stages.sh <tag>`.

## Steps
1. **Baseline corners (10 min).** In `l5_base`, open `*-openroad-stapostpnr/`. For each corner (slow, typical, fast) write down the setup and hold WNS. Which corner is worst for setup, and which for hold?
2. **Failing run (15 min).** Run `lab7_fast.json` (4 ns) with tag `l7_fast`. Compare the setup WNS before routing (STA mid-PnR) and after routing (post-PnR). Why did it get worse?
3. **Close it (15 min).** Try one change at a time:
   - `"RUN_POST_GRT_RESIZER_TIMING": true` (resize and buffer after global routing)
   - `"PL_RESIZER_SETUP_SLACK_MARGIN": 0.2`
   - `"PL_RESIZER_HOLD_SLACK_MARGIN": 0.1` (hold)
   - The reference config with all three settings is `lab7_resizer_ref.json`.
   - 4 ns is very hard to close on this core. If you still fail, jump to 8 ns and relax `CLOCK_PERIOD` in 0.5 ns steps from there.
4. **Record (5 min).** Write down the best period you reached with positive slack in all corners.

| Run | Period | Change | Setup WNS (worst corner) | Hold WNS (worst corner) |
|---|---|---|---|---|
| l7_fast | 4.0 | none | | |
| | | | | |

**Exit check:** Post-route timing is read in all corners. Then get the capstone brief (last 10 minutes of the session).
