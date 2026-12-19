# PD Lab 4: Clock tree and skew report
**Day 2 S4, 55 min. Pairs.**

**Goal:** Build the clock tree for the CPU's 71 flip-flops, then read the skew and insertion delay and re-check hold.

**Start (every lab):** in WSL (Ubuntu), `cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs`, then `python3 -m librelane --dockerized`. Type the `librelane ...` commands below inside that container shell. Runs land in `configs/runs/<tag>/`. To collect a run's numbers for your tables: `bash ../tools/capture_stages.sh <tag>`.

## Steps
1. **Run through CTS (10 min).** `librelane --run-tag l4_cts --to OpenROAD.ResizerTimingPostCTS base.json`
2. **Read the CTS report (15 min).** In `*-openroad-cts/`, find:
   - the number of clock buffers inserted
   - the clock skew (worst) and the insertion delay (latency)
3. **See the tree (10 min).** In the OpenROAD GUI, highlight the clock net and its buffers. Is the tree balanced across the core?
4. **Re-check hold (10 min).** Open the STA mid-PnR report after CTS. Compare hold WNS before CTS (Lab 1) and after. Did any hold paths appear, and did the resizer fix them?
5. **Link to the game (10 min).** In PD-G1 you balanced 8 sinks by hand. How does the tool decide where buffers go?

| Item | Value |
|---|---|
| Clock buffers | |
| Skew (ns) | |
| Insertion delay (ns) | |
| Hold WNS after CTS | |

**Exit check:** The skew report is produced. Then start Assignment 2.
