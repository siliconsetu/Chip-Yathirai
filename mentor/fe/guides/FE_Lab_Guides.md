# FE lab guides: the CPU8 case study (updated 14 Dec 2026)

Mentor overview and status. The per-lab student guides are in `fe/guides/` (slide-to-guide map: `fe/guides/README.md`); the mentor map is `mentor/README.md`.

All FE labs build on one design, **CPU8**: the 8-bit CPU from the CPU role-play. Students work in pairs on one laptop. The tools are Verilator 5.052 in Crucible with the z3 solver, Yosys, and OpenLane with Sky130 for Day 2. Reference solutions live in `mentor/fe/cpu8/`, which is left out of the student zip. The golden reference is `rtl/`, and students start from `starter/`.

Status key: ✅ the reference solution is built and tested · 🟡 the steps are written but the reference solution is still to be built · ⬜ the outline only.

---

## RP1: CPU role-play (20 min, start of Day 3 S1) ✅
* **Goal:** students act out fetch, decode and execute before writing any RTL.
* **Setup:** open hub activity `FE-RP1` (repo `shared/` activity hub) in Hall-FE. Seven students take one role each on their phones, and everyone else follows the register values.
* **Run:**
  1. Everyone predicts the output for 3 iterations. The answer is 5.
  2. The seven students run the program, with the Control Unit reading out each step.
  3. Round 2: set memory cell 100 to 0. The loop runs 256 times. Ask why.
  4. Round 3: set it to 12. The output is 121, not 377, because of the 8-bit overflow.
* **Exit check:** every pair can explain what happens in fetch, decode and execute.
* **Volunteer notes:** the answers are in the checklist panel on the hub card. Do not project the panel.

## Lab 4: guided floor plan and placement (Day 2 S2, 70 min) ✅ guide: FE_Lab4_Floorplan_Placement.md
* **Goal:** take the CPU8 core through floor plan and placement in OpenLane on Sky130.
* **Design choice:** harden only `cpu8_core`, which is 71 flip-flops and about 215 gates, with the memory port as pins. The 256-byte RAM as flip-flops is too big for laptops.
* **Steps:** use the shared PD config `pd/labs/cpu8_pd/configs/base.json` in the repo (LibreLane 3.0.17, 10 ns clock, 40% utilization, sky130_fd_sc_hd) without forking it. Run up to placement, then open the result in the layout viewer.
* **Exit check:** the placed design opens in the layout viewer.
* **Note:** uses the PD stream's CPU8 configs and flow (LibreLane 3.0.17). If `cpu8_core.v` changes, refresh `pd/labs/cpu8_pd/src/`.

## Lab 5: layout view, DRC and LVS (Day 2 S3, 60 min + 20 min in S4) ✅ guide: FE_Lab5_Layout_DRC_LVS.md
* **Steps:** finish routing and run DRC (Magic) and LVS (Netgen). Open one DRC marker and explain the rule it breaks.
* **Exit check:** DRC and LVS reports are produced.

## Lab 6: capstone submission (Day 2 S4, 45 min) ✅ guide and tapeout checklist: FE_Lab6_Capstone_Submission_Tapeout_Checklist.md
* Submit the Day 2 run with the tapeout checklist filled in. The exit check is that every pair has submitted.

## Day 3 S1 lab: load CPU8 and synthesize (25 min, after the role-play, concept and demo) ✅
* **Steps:**
  1. Clone the repo, or unzip `cpu8.zip` if the network is down.
  2. Run `verilator --binary --timing --top-module tb_cpu8 tb/tb_cpu8.v rtl/*.v && ./obj_dir/Vtb_cpu8`. It should print **ALL TESTS PASSED**.
  3. Lint with `verilator --lint-only -Wall --top-module cpu8_top rtl/*.v`, which should give no warnings.
  4. Run `yosys -s synth/synth.ys` and note the cell count: about 71 flip-flops and 215 gates.
* **Exit check:** the design is loaded, passes its tests and synthesizes with the guidelines applied.
* **Talking points:** match each coding guideline on the slides to a line in `cpu8_core.v`. Examples are the one reset style, non-blocking assignments in the clocked block, default assignments in the address mux, and no latches in the Yosys log.

## Lab 7: refactor RTL for timing (Day 3 S2 60 min + S3 90 min) ✅ guide: FE_Lab7_Timing_Refactor.md
* **Measure:** run `yosys -p "read_verilog rtl/cpu8_core.v; synth -top cpu8_core; abc -g AND,NAND,OR,NOR,XOR,XNOR,MUX; ltp -noff"`. The reference logic depth is **15**.
* **Find the worst path:** students trace it. The likely candidates are the `pc + 1` adder feeding `mem_addr` in the decode state, and the 8-bit carry chain in ADD.
* **Refactor ideas:** keep a registered `pc_plus1`; give the memory address its own register; use a faster adder structure.
* **Re-run:** run `tb_cpu8` after every change, because the tests must still pass. Then compare logic depth and cell count before and after.
* **Exit check:** each pair has found its worst path. Timing is met, meaning lower depth with the tests passing, or the reasons are documented.
* **Reference (built 14 Dec):** `mentor/fe/cpu8/lab7/cpu8_core_lab7.v` splits ADD over two cycles: depth 15 to 10, 286 to 292 cells, Fibonacci n=3 in 133 cycles instead of 130; tb_cpu8 and Lab 8 pass.

## Lab 8: first SystemVerilog testbench (Day 3 S4, 40 min) ✅
* **Goal:** a class-based directed testbench that compares the DUT with a reference model.
* **Files:** `tb/common/cpu8_pkg.sv` holds the reference model (`cpu8_iss`). The solution is `mentor/fe/cpu8/lab8/tb_lab8.sv`, with an `asm` class that builds programs.
* **Starter:** students get `tb_lab8.sv` with the `check` task and test 1 filled in. They write test 2 (ADD with carry), test 3 (a DEC/JMPDNZ loop) and test 4 (an illegal opcode).
* **Run:** `verilator --binary --timing --top-module tb_lab8 tb/common/cpu8_pkg.sv ../../../mentor/fe/cpu8/lab8/tb_lab8.sv rtl/*.v && ./obj_dir/Vtb_lab8`
* **Exit check:** the first testbench runs, and the reference prints LAB 8: ALL TESTS PASSED.

## Lab 9: UVM testbench with scoreboard and coverage (Day 4 S1 70 min + S2 80 min) ✅
* **Architecture:** each item is one random program, built by a constrained `cpu8_program` with forward-only jumps so every program ends. The **driver** loads the program through a backdoor, releases reset and runs to HALT. The **monitor** collects the OUT values and the final flags. The **scoreboard** runs `cpu8_iss` on the same program and compares. The **coverage** subscriber has covergroups on opcodes, opcode pairs, ADD operand corners (0, FF and the cross between them), carry, and jumps taken or not taken.
* **Run:** `sh mentor/fe/cpu8/uvm/run.sh` (from the repo root), with an optional `COUNT=300 SEED=7` in front. The first build compiles UVM, which took 78 seconds on 4 cores here. Later runs reuse that build.
* **Reference result (Verilator 5.052):** 300 programs pass with no mismatches, and covergroup coverage is **100% (32/32)**.
* **Bug-injection demo (tested):** add a wrong carry-in to ADD when A = FF. The bench catches it in **17 of 300 programs**.
* **Built-in lesson:** with `dist {0:=1, FF:=1, [1:FE]:=8}`, FF almost never appears, because `:=` weights each value and the range has 254 values. Coverage stuck at 78% exposes this, and switching to `:/` fixes it. Give students the `:=` version first.
* **Starter:** the full environment with the scoreboard compare and two covergroups removed. Students fill them in, then close the coverage holes.
* **Exit check:** a coverage report is generated with `verilator_coverage`, and the target is 100%.
* **Laptop setup:** z3 must be installed. Without it, constraints are skipped and the values come out wrong.
* **Assertions add-on (Day 4 S1 concept, tested on 5.052):** `tb/common/cpu8_sva.sv` binds four properties to `cpu8_core` (one-cycle `out_valid`, HALT is sticky with no writes, illegal implies halted, FETCH moves on within 1 to 3 cycles). Add `--assert tb/common/cpu8_sva.sv` to the Lab 8 command. For the demo, change `illegal |-> halted` to `illegal |-> !halted` and the illegal test fires `a_illegal`. Crucible's `make verify` already includes it.

## FE capstone (Day 4 S3, 75 min) ✅ FE_Capstone_Brief.md + FE_Signoff_Checklist.md
* **Brief:** add one instruction, for example `SUB A,B -> C` (0x0A) or `JMP a` (0x0B). Update the RTL, the reference model and the generator. Then run Lab 8, the Lab 9 regression and synthesis, and fill in the sign-off checklist with evidence.
* **Exit check:** the capstone is submitted by 14:40.

---
### Reference runs (8 Dec 2026)
| Check | Tool | Result |
|---|---|---|
| tb_cpu8: Fibonacci for 0 to 14 iterations, plus the illegal-opcode trap | Verilator 5.020 and 5.052, Icarus 12 | 16 of 16 pass |
| tb_lab8: 4 directed tests | Verilator 5.052 | 4 of 4 pass |
| UVM: 300 random programs | Verilator 5.052 with UVM 2020-3.2 and z3 | 0 mismatches, 100% coverage |
| UVM bug-injection run | Verilator 5.052 | 17 of 300 mismatches flagged |
| Synthesis | Yosys 0.33 | 71 flip-flops, about 215 gates, logic depth 15, no latches |
