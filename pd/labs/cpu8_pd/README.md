# CPU8 physical design lab pack (PD stream, Sky130)

These labs run on student laptops with LibreLane, the current name for OpenLane 2, and the Sky130A PDK. The case-study design is the **CPU8 core**. `src/cpu8_core.v` is copied unchanged from `fe/labs/cpu8/rtl/`.

> **Status:** Checked end to end on a student laptop with LibreLane 3.0.17 (18 Dec 2026): the base run routes with 0 DRC, LVS matches, and setup and hold are met at 10 ns. The reference numbers are in `pd/decks/PD_CPU8_Results_Walkthrough.pptx`.

## Folder
| Path | What |
|---|---|
| `src/cpu8_core.v` | RTL (do not edit) |
| `constraints/cpu8_core.sdc` | Clock, I/O delays, false path on reset (Lab 1) |
| `constraints/pin_order.cfg` | Pin sides (Lab 2) |
| `configs/base.json` | Baseline: 10 ns clock, 40% utilization, 50% density |
| `configs/lab*.json` | One change per lab variant |
| `tools/capture_stages.sh` | Results table and stage pictures for one run: `bash ../tools/capture_stages.sh <tag>` (see `tools/README.md`) |
| `../../guides/` | Student lab guides, Labs 1 to 8, capstone checklist, assignments |
| (mentor material) | `mentor/pd/` at the repo root: pilot and Lab 6 tools, the Lab 5 fix config, pilot steps. Not in the student copy. |

## Start every lab the same way
```bash
cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs
python3 -m librelane --dockerized        # opens a shell inside the LibreLane container
# inside the container:
librelane --run-tag <name> <config>.json                         # full flow
librelane --run-tag <name> --to OpenROAD.Floorplan <config>.json # stop after a step
librelane --last-run --flow OpenInKLayout <config>.json          # view the layout
librelane --last-run --flow OpenInOpenROAD <config>.json         # OpenROAD GUI
```
Runs are saved in `configs/runs/<name>/`. Each step has a numbered folder, such as `NN-openroad-floorplan/`, with its reports and logs. The final results are in `runs/<name>/final/` (gds, def, odb, metrics.csv).

## Lab map (matches the anchor deck)
| Lab | Slot | Minutes | Config |
|---|---|---|---|
| 1 Constraints, synthesis, timing | D2 S2 | 70 | base, lab1_fast, lab1_fast_delay |
| 2 Floor plan and power plan | D2 S3 | 35 | base, lab2_tight, lab2_pins |
| 3 Placement and congestion | D2 S3 | 30 | base, lab3_dense |
| 4 Clock tree and skew | D2 S4 | 55 | base |
| 5a Start routing | D3 S1 | 50 | base |
| 5 Route, fix congestion and timing | D3 S2 | 100 | base, lab5_congested |
| 6 DRC and LVS | D3 S3 | 55 | base run, plus the mentor's broken files |
| 7 Post-route timing | D3 S4 | 45 | lab7_fast |
| 8 Timing follow-up (self-paced) | D4 S3 | 45 | your own sweep |
| Capstone | D4 S1 and S2 | 200 | your own config |
