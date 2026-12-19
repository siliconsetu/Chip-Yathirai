# PD capstone: GDSII of the CPU8 core
**Day 4 S1 and S2 (200 min). Submit by 12:30. Pairs.** Lead: Day 4 mentor (Amudhan or another mentor). Support: Ilavenil.

**Brief:** Produce a sign-off clean GDSII of `cpu8_core` on Sky130 at the **fastest clock period you can close**. The target is 8 ns or better. In the pilot, the base settings met 10 ns (+0.22 ns worst-corner slack) and missed 8 ns by about 0.12 ns, so you will need the Lab 7 resizer settings or a floor plan change to close 8 ns. Defend your result in PD-R2 at 15:20.

**Start (every lab):** in WSL (Ubuntu), `cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs`, then `python3 -m librelane --dockerized`. Type the `librelane ...` commands below inside that container shell. Runs land in `configs/runs/<tag>/`. To collect a run's numbers for your tables: `bash ../tools/capture_stages.sh <tag>`.

## Checklist (tick each one with evidence: report path and value)
- [ ] `capstone.json` saved, with every change commented
- [ ] Synthesis: cell count, area, flip-flop count (71 expected)
- [ ] Floor plan: utilization and pin order stated and justified
- [ ] Placement: overflow reported
- [ ] CTS: skew and insertion delay reported
- [ ] Routing: 0 detailed-routing DRC
- [ ] Setup slack >= 0 in the slow corner
- [ ] Hold slack >= 0 in the fast corner
- [ ] Magic and KLayout DRC: 0
- [ ] Netgen LVS: circuits match
- [ ] Antenna: 0, or explained
- [ ] GDS opened in KLayout, with a screenshot
- [ ] `final/metrics.csv` attached
- [ ] Open issues listed honestly

## Submit
Zip `capstone.json`, `runs/<tag>/final/metrics.csv`, the screenshot and this checklist with values. Name the zip `PD_<pair-name>.zip` and upload it to the hub laptop share. Late submissions are logged.

**Exit checks:** S1: floor plan and placement done. S2: capstone submitted by 12:30.
