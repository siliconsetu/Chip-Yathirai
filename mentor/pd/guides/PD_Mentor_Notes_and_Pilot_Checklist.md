# Mentor notes: PD lab pack (mentors only)

## Pilot run, before freezing the labs (T-10 days)
Run every config on one Windows laptop and one macOS laptop, then fill in this table. Students compare their results against it.

| Run | Expected result (fill at pilot) |
|---|---|
| base.json full flow | cells, area, setup/hold WNS per corner, route DRC 0, LVS match, runtime |
| lab1_fast (4 ns) up to STAPrePNR | setup WNS should be negative. If not, lower the period until it fails and update the guide |
| lab1_fast_delay | larger area, better WNS than lab1_fast |
| lab2_tight | core size |
| lab3_dense | GRT overflow > 0. If 0, raise the density and update |
| lab5_congested | route DRC > 0 or a long runtime. If the run is clean, raise the utilization |
| lab7_fast | post-route setup worse than mid-PnR; resizer flags help |

The design is small (about 215 gates), so congestion may not appear at these settings. Tune the utilization, density and period in the pilot until each lab shows its effect, then update the configs and guides.

## Lab 6 broken run (prepare at pilot)
Make `broken_drc_lvs/` from a clean `base.json` run:
* DRC: in KLayout, edit the final GDS to add 3 to 4 planted issues: a met1 spacing violation, a narrow met2 segment, a via without enclosure, and a large empty area for density.
* LVS: rename one output pin label in the GDS (port mismatch), or join two nets with a met1 patch (short). Re-run `Magic.SpiceExtraction` and `Netgen.LVS` with `--from` to produce the reports.
Keep the answer sheet here, not in the student folder.

**Script (13 Dec):** `mentor/pd/tools/make_lab6_broken.sh` does all of this. Inside the LibreLane container, from pd/labs/cpu8_pd/configs: `bash ../../../../mentor/pd/tools/make_lab6_broken.sh` (uses runs/p_base). It plants E1 met1 spacing, E2 met2 width, E3 via enclosure, E4 met1 minimum area (in a test strip right of the die) and L1 port mismatch (label mem_we renamed mem_we_x). It runs Magic DRC, KLayout DRC and Netgen LVS, and writes broken_drc_lvs/ (students) and broken_drc_lvs_KEY/LAB6_KEY.md (mentors). Step 4 checks LVS on the clean GDS first: if that does not match, the LVS setup is wrong, not the planted error.

## SCL 0.8 um
PD uses Sky130 only. SCL 0.8 um is not used in the PD stream.

## Pilot results (Mano's laptop, 9 Dec 2026, LibreLane 3.0.17)
| Run | Result |
|---|---|
| Doorbell (pilot_doorbell.json, 10 ns, 200x200 um) | Clean sign-off in about 2 min: 314 cells, 3,951 um^2 synth; pre-layout WNS +4.21; post-route worst-corner setup +1.90, hold +0.11; skew 0.27 ns; route DRC 0, Magic/KLayout DRC 0, LVS 0 |
| p_base (CPU8, 10 ns) | Clean: setup WS +0.22 (30% I/O delays dominate), hold +0.10, route DRC 0, LVS 0 |
| p_l1_fast (4 ns) | pre-PnR setup WS -3.24 (303 cells) |
| p_l1_delay (4 ns, DELAY 0) | pre-PnR setup WS -1.14 (350 cells) |
| p_l2_tight / p_l2_pins | stop at PDN as planned; setup WS +1.80 |
| p_l3_dense (70/85) | **DPL-0036 detailed placement failed** at post-CTS resizer |
| p_l3_dense3 (55/70), now lab3_dense.json | Reaches global routing: 582 cells, setup WS +3.84, hold +0.31 |
| p_l5_cong (75/90) | **DPL-0036** at CTS. Kept on purpose: Lab 5 now asks students to find and fix it. Reference fix: lab5_fix_ref.json (60/70): re-run needed |
| p_l7_fast (4 ns full) | post-route setup WS -2.32, route DRC 0, LVS 0 |
| p_l5_fix (lab5_fix_ref.json, 60/70) | Full flow clean in 1 min 53 s: LVS match, DRC/antenna pass, no setup/hold/slew/cap violations. GPL-0302 warns density 0.70 is near the minimum for the free area (tool adjusts) |

| p_l7_resizer (lab7_resizer_ref.json, 4 ns + post-GRT resizer, margins 0.2/0.1) | post-route setup WS -2.23 (only 0.1 ns better than -2.32), hold +0.07, 1,814 cells, route DRC 0, LVS 0. 4 ns cannot be closed on this core |
| p_sweep_9 / 8 / 7 / 6 (base settings) | setup WS -0.21 / -0.12 / -0.20 / -0.90; hold +0.10 in all; route DRC 0, LVS 0 in all. About 100-135 s each |

**Answer notes (mentor only):**
- Lab 7: the resizer helps only about 0.1 ns at 4 ns, because 30% of the period goes to I/O delay and the core logic depth is fixed. Students should move to 8 ns and relax from there.
- Lab 8: only 10 ns passes with base settings. The curve is not monotonic (9 ns is worse than 8 ns). This is normal tool variation between runs; use it as a discussion point.
- Capstone: 8 ns misses by 0.12 ns with base settings, so it needs the resizer settings or a floor plan change. Not yet proven to close: if no pair reaches 8 ns, treat 10 ns as the pass mark and 8 ns as the stretch.
- Lab 3: p_l3_dense3 (55/70) global routing has 0 overflow on all layers; usage met1 31.2%, met2 33.1%, met3 2.6%. The Lab 3 guide now uses met1/met2 usage as the congestion measure. Real overflow only appears at 70/85, where placement fails first (DPL-0036).
