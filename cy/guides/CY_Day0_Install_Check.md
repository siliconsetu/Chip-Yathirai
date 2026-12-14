# CY Day 0: check the installed kit (35 min) and CY-T1 (10 min)

Day 0, about 16:30, 60 minutes in all. Run by the tech POC with volunteers. Laptops were set up before Day 0 from the college laptop readiness sheet (`college/Chip_Yathirai_College_Laptop_Readiness.pdf`). Today is a check, not an install.

**Goal:** every group leaves with one working licensed laptop and working free tools, and every stream laptop passes its own check.

## Before the session (tech POC)
* Offline USB kit on 3 or more sticks (`usb_kit/ChipYathirai_USB_Kit.zip`), with the student repo zip (`Chip-Yathirai_repo.zip`).
* Activity hub running on the hub laptop with CY-T1 loaded (`python hub/hub.py --only CY,JOINT --pin <PIN>`).
* `cy/labs/hunt_sample/` copied onto every laptop with the lab kit (it needs `cy/labs/doorbell/` beside it).
* A sign-off sheet on the hub laptop (spreadsheet): group, laptop, check passed, fix needed.

## Checks per laptop (in pairs, 35 min)
Open a terminal and run each line. Tick it when the output matches.

| Laptop | Command | Pass when |
|---|---|---|
| Every laptop | `iverilog -V` | prints Icarus Verilog version 11 or 12 |
| Every laptop | `gtkwave --version` | prints a version |
| Every laptop | `yosys -V` (or `yowasp-yosys -V`) | prints a version |
| Licensed laptop | Activate Crucible and open its terminal; `igny --version` | Crucible opens and `igny` answers |
| FE laptops | `verilator --version` | prints Verilator 5.x |
| FE laptops | `z3 --version` | prints Z3 version 4.x |
| PD laptops | the LibreLane smoke test in `pd/guides/PD_Laptop_OpenLane_Install_and_Offline_Plan.md` | ends with flow complete, no errors |
| PD laptops | `klayout` and open `cy/labs/hunt_sample/sample.gds` | the layout shows; top cell DOORBELL_TOP |

## When a check fails
1. Try the matching installer from the USB kit (`BUILD_INSTRUCTIONS.md` in the kit).
2. Still failing after 10 minutes: the pair moves to a working laptop in the same group, and the tech POC logs the laptop on the sign-off sheet for the 17:00 follow-up.
3. Never install from the internet in the hall: the network is local only.

## CY-T1 Install and Discover (10 min)
Groups join the activity network (slide 8) and open CY-T1. The five clues walk through `cy/labs/hunt_sample/`: README, Icarus simulation, GTKWave, Crucible, KLayout. The host page shows which group is stuck at which clue: that is the install check. Send a volunteer to any group stuck for more than 3 minutes.

## Exit check
Every group has one working licensed laptop; FE laptops pass the z3 check; PD laptops pass the LibreLane smoke test; every group reached clue 5 of CY-T1 or is on the follow-up list.
