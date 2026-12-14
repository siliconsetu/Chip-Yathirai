# FE Lab 6: capstone submission with the tapeout checklist
**Day 2 S4, 45 min. Pairs. Submit on the Hall-FE activity hub (or by the form the volunteer names).**

**Goal:** package the Day 2 CPU8 run as if it were going to the fab, with evidence for every check.

## Tapeout checklist (copy into your submission and fill in)
| # | Check | Where to find the evidence | Pass? | Evidence (number or file) |
|---|---|---|---|---|
| 1 | RTL simulation passes | `fe/labs/cpu8`: `sh` the Day 3 sim command or Crucible `make sim` | | |
| 2 | Lint clean | `verilator --lint-only -Wall --top-module cpu8_top rtl/*.v` | | |
| 3 | Synthesis has no latches | Yosys log or `*-yosys-synthesis/` report | | |
| 4 | Setup slack is positive at 10 ns | `runs/fe_l5/final/metrics.csv` (setup WNS) or STA report | | |
| 5 | Hold slack is positive | same | | |
| 6 | Magic DRC count is 0 | `*-magic-drc/` | | |
| 7 | KLayout DRC count is 0 | `*-klayout-drc/` | | |
| 8 | LVS: circuits match uniquely | `*-netgen-lvs/` | | |
| 9 | Antenna violations are 0 | `*-openroad-checkantennas/` | | |
| 10 | GDS file exists | `runs/fe_l5/final/gds/cpu8_core.gds` | | |
| 11 | Cell count and area recorded | `metrics.csv` | | |
| 12 | Open issues listed honestly | your notes | | |

## Steps
1. (20 min) Fill in the checklist from your Lab 5 run. If your run did not finish, use the mentor's run and say so in row 12.
2. (10 min) Take one screenshot of the layout in KLayout.
3. (10 min) Submit: the filled checklist, the screenshot and `metrics.csv`.
4. (5 min) Read one other pair's checklist. Would you sign it off?

## Exit check
Every pair has submitted. A "no" with a clear reason counts as a valid answer; a blank does not.
