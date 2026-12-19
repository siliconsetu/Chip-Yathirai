# PD Lab 6: Fix DRC, reach LVS clean
**Day 3 S3, 55 min. Pairs.** Unfinished work goes to the 17:00 follow-up hour.

**Goal:** Read the sign-off DRC and LVS reports, then work through the mentor's broken example to a clean result.

**Start (every lab):** in WSL (Ubuntu), `cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs`, then `python3 -m librelane --dockerized`. Type the `librelane ...` commands below inside that container shell. Runs land in `configs/runs/<tag>/`. To collect a run's numbers for your tables: `bash ../tools/capture_stages.sh <tag>`.

## Steps
1. **Your own sign-off (15 min).** In the `l5_base` run, open:
   - `*-magic-drc/` and `*-klayout-drc/`: write down the violation count
   - `*-netgen-lvs/`: is it "Circuits match uniquely"?
   - antenna report (`*-openroad-checkantennas/`): how many violations?
2. **Broken run from the mentor (30 min).** Copy `broken_drc_lvs/` from the USB or the hub laptop. It is a run with planted problems.
   - Open the layout: `klayout cpu8_core_broken.gds`. Load the markers with Tools > Marker Browser > File > Open > `klayout_drc.lyrdb`.
   - The Magic DRC counts are in `magic_drc_report.txt`; the LVS result is in `lvs_report.txt`.
   - Open the DRC markers in KLayout. Name the rule class of each one: width, spacing, enclosure, density or antenna.
   - Read the LVS report. Find the mismatch: is it a short, an open, a missing device or a port mismatch?
   - For each problem, write the fix and the config change or flow step that would prevent it.
3. **Debug loop (10 min).** Read the report, find the marker, fix one class at a time, re-run. Show that the count falls.

**Exit check:** The DRC count is falling and you know the LVS status.
