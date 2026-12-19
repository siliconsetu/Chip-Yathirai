# Mentor folder (mentors only)

Everything here is for mentors: demo scripts, reference solutions, answer keys and the pilot tools.
The student copy of the repo (`Chip-Yathirai_repo.zip`) is the same repo **without this folder**.
Later this folder becomes a private repo linked as a submodule; until then, keep it out of anything students get.

Paths below are from the repo root. Student files never depend on this folder.

## Presenter decks
The anchor decks the mentors present from (with speaker notes, staff names, "Run by" lines and answer-key notes) are here.
Students get the `_Student` versions in `cy/decks/`, `fe/decks/` and `pd/decks/`: same teaching slides and numbering
(except CY, where the opener's video-instructions slide is left out, so CY student slides after 10 are one lower),
with every lab slide rewritten as GUIDE, FILES, STEPS (exact commands from `~/Chip-Yathirai`) and DONE.

| Presenter deck | Student deck |
|---|---|
| `mentor/cy/decks/Anchor_CY_Chip_Yathirai.pptx` | `cy/decks/Anchor_CY_Chip_Yathirai_Student.pptx` |
| `mentor/cy/decks/Anchor_CY_Verification_Doorbell.pptx` | `cy/decks/Anchor_CY_Verification_Doorbell_Student.pptx` |
| `mentor/fe/decks/Anchor_FE_Chip_Yathirai.pptx` | `fe/decks/Anchor_FE_Chip_Yathirai_Student.pptx` |
| `mentor/pd/decks/Anchor_PD_Chip_Yathirai.pptx` | `pd/decks/Anchor_PD_Chip_Yathirai_Student.pptx` |

Slide numbers in the tables below are presenter-deck numbers.

## CY (common sessions)
| What | Where | Used on |
|---|---|---|
| Crucible tour and demo scripts 1 to 4 | `cy/guides/CY_Demo_and_Tour_Scripts.md` | CY deck slides 27, 28, 52, 72 |
| Lab 1 solutions (readable RTL) | `cy/doorbell/lab1_solution/bcd_counter.v`, `seg7_decoder.v` | Lab 1 (slide 53) |
| Lab 2 testbench solution | `cy/doorbell/tb_my_counter_solution.v` | Lab 2 (slide 60) |

* Lab 1: the student `cy/labs/doorbell/01_rtl/bcd_counter.v` and `seg7_decoder.v` are gate-level netlists of these
  solutions, so the regression (7/7), the CY-T1 hunt (BELL-22), Lab 2 and Lab 3 all run unchanged. For the Session 4
  RTL walkthrough, open the readable files here. A pair that is stuck on Lab 1 can be given these two files.
* Lab 2: the bug in `bcd_counter_buggy.v` is that it wraps at 10, so it shows 10 after the tenth press.
* Lab 3: the timing report comes from `python3 -m librelane --dockerized --to OpenROAD.STAPrePNR config.json` in
  `cy/labs/doorbell/03_synthesis_physical_design/` on a PD laptop. Pilot: 314 cells, 3,951 um2, WNS +4.21 ns before
  layout, +1.90 ns after routing, about 0.67 mW. (The PD pilot config `mentor/pd/tools/pilot_doorbell.json` uses the
  readable Lab 1 files.)

## FE (Front End stream)
| What | Where | Used on |
|---|---|---|
| Demo scripts 1 to 3 | `fe/guides/FE_Demo_Scripts.md` | FE deck slides 18, 42, 54 |
| FE overview, status and reference results | `fe/guides/FE_Lab_Guides.md` | all FE labs |
| Review of the CPU role-play pack | `fe/guides/CPU_RolePlay_Vetting.md` | FE-RP1 |
| Role-play guides: how to play (with answers), mentor guide, manual version with the console | `fe/guides/CPU_RolePlay_How_To_Play.txt`, `CPU_RolePlay_Mentor_Guide.txt`, `CPU_RolePlay_Manual_with_Console_Guide.txt` | FE-RP1 |
| Lab 7 reference refactor | `fe/cpu8/lab7/cpu8_core_lab7.v` | Lab 7, Demo 3 |
| Lab 8 reference testbench | `fe/cpu8/lab8/tb_lab8.sv` | Lab 8 |
| Lab 9 reference UVM bench | `fe/cpu8/uvm/cpu8_uvm_pkg.sv`, `fe/cpu8/uvm/run.sh` | Lab 9 |
| FE-T1 bug hunt answers, reference RTL, bug injector | `fe/bughunt/ANSWERS.md`, `fe/bughunt/rtl/`, `fe/bughunt/inject.py` | FE-T1 |

* Lab 7: the reference splits ADD over two cycles (low nibble in DECODE, high nibble in S_MRD): depth 15 to 10,
  cells 286 to 292 (one extra flip-flop for the nibble carry), Fibonacci n=3 takes 133 cycles instead of 130.
  tb_cpu8 and Lab 8 pass on it (checked 14 Dec 2026).
* Lab 8, from `fe/labs/cpu8`: `verilator --binary --timing --assert --top-module tb_lab8 tb/common/cpu8_pkg.sv ../../../mentor/fe/cpu8/lab8/tb_lab8.sv rtl/*.v tb/common/cpu8_sva.sv && ./obj_dir/Vtb_lab8`
* Lab 9: `sh mentor/fe/cpu8/uvm/run.sh` (optional `COUNT=300 SEED=7` in front). It uses the student support files in
  `fe/labs/cpu8/tb/uvm/` (interface, top, UVM 2020-3.2). Reference: 300 programs, 0 mismatches, 100% (32/32).
* Crucible `crucible/chipyatra_cpu8`: `make verify` and `make uvm` use the reference benches here when this folder is
  present, and the student starters when it is not.
* Note: presenter FE deck slides 63, 81 and 86 show code from the Lab 8 and Lab 9 reference benches (test 2, `cg_add`,
  the scoreboard compare). The student deck shows the starter's TODOs there instead.

## PD (Physical Design stream)
| What | Where | Used on |
|---|---|---|
| Mentor notes and pilot checklist (Lab 6 key notes) | `pd/guides/PD_Mentor_Notes_and_Pilot_Checklist.md` | all PD labs |
| Pilot run steps | `pd/guides/PD_Pilot_Run_Steps.md` | before the program |
| Lab 6 broken-run maker (writes `broken_drc_lvs/` and the key) | `pd/tools/make_lab6_broken.sh`, `pd/tools/lab6_inject.py` | PD Lab 6, FE Demo 1, PD slide 58 |
| Pilot scripts | `pd/tools/run_pilot.sh`, `run_remaining.sh`, `stepwise_pilot.sh`, `collect_metrics.py`, `pilot_doorbell.json` | pilot |
| Results deck: capture a run and build the deck | `pd/tools/capture_stages.sh` (in the container, from configs: `bash ../../../../mentor/pd/tools/capture_stages.sh`), then `python3 mentor/pd/tools/build_results_deck.py pd/labs/cpu8_pd/configs/stage_capture_p_base` | `pd/decks/PD_CPU8_Results_Walkthrough.pptx` |
| Lab 5 fix reference config (60% / 70%) | `pd/configs/lab5_fix_ref.json` | PD Lab 5 |

Make the Lab 6 broken run inside the LibreLane container, from `pd/labs/cpu8_pd/configs`:
`bash ../../../../mentor/pd/tools/make_lab6_broken.sh` (uses `runs/p_base`). `broken_drc_lvs/` goes to students
(USB and hub laptop); `broken_drc_lvs_KEY/LAB6_KEY.md` stays with mentors. Git ignores both.

## Hub
| What | Where |
|---|---|
| Activity files with answer keys (all streams) | `hub/content/*.json`, images in `hub/content/media/` |
| CPU role-play console (FE-RP1, phones or single-step demo; hub3) | `hub/cpu_roleplay/` (`python3 cpu_roleplay.py --port 8090 --pin <PIN>`, see its README) |

`hub/hub.py` finds this folder by itself (`../mentor/hub/content`) when there is no `hub/content/` next to it.
For a hub laptop or VPS package, copy `mentor/hub/content/` to `hub/content/`.
