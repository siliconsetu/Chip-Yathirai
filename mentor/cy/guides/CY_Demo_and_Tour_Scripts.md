# CY mentor scripts: Crucible tour and three demos

Mentor-led, main screen, students' laptops down. The SCL 0.8 µm PDK is under NDA: run those demos only from the mentor's own licensed setup, and allow no photos or recordings. Nothing from the SCL PDK goes in this repo.

Rehearse each script once on the presenting laptop the day before. Every demo has a fallback that uses only the open kit (Sky130), in case the licensed setup fails on the day.

## 1. Crucible workspace tour (Day 1 S1, about 10 min, slide 27)
Set-up: licensed laptop, Crucible activated, `crucible/chipyatra_doorbell/` open.
1. (1 min) "This is where your project lives for the next two days." Show the project tree: `crucible.toml`, `Makefile`, `run_flow.sh`, and the stage folders `00_lint`, `02_sim`, `03_verification`, `04_synthesis`.
2. (2 min) Open `crucible.toml`: point to the workspace name and the `chipyatra` tool environment. Then open `run_flow.sh` and show that the RTL comes from `cy/labs/doorbell` (one master copy).
3. (3 min) Run `./run_flow.sh` (or `make`). Show the run panel and the log scrolling. Pause on each `PASS` line: lint, simulation, synthesis.
4. (2 min) Show where results land: `02_sim/*.log`, `04_synthesis/synthesis.log`. Open the synthesis log and point at the cell count.
5. (2 min) "Now find the same three panels on your licensed laptop: project tree, run panel, logs." Volunteers check each group.
Fallback: `NO_IGNY=1 ./run_flow.sh` runs the same stages with the plain tools.

## 2. Demo: the flow end to end in the tools (Day 1 S1, 15 min, slide 28)
Set-up: mentor's licensed SCL 0.8 µm setup with the Doorbell project, flow run in advance so each stage's output is ready to open.
1. (2 min) Spec: open `docs/spec.md`, show FR2 and NFR3. "Every stage that follows answers to this page."
2. (2 min) RTL: open `doorbell_top.v`; show the six blocks wired together.
3. (2 min) Simulation: run the top-level testbench; show `PASS` and the waveform with `press_pulse` and `seg_out`.
4. (3 min) Synthesis on SCL 0.8 µm: show the cell count and area. "Same RTL, different factory: the numbers change with the PDK."
5. (4 min) Layout: open the placed and routed doorbell; zoom from the whole die down to one cell. Show DRC and LVS clean.
6. (2 min) GDSII: "This file is what goes to the fab." Recap the 9 stages on the flow slide; students note one question.
Fallback (no SCL setup): use the Sky130 pilot results from `03_synthesis_physical_design/` (LibreLane run, GDS in KLayout), and say it is the open PDK.

## 3. Demo: write and simulate a small block (Day 1 S3, 10 min, slide 52)
Set-up: any laptop with Icarus and GTKWave, terminal at `cy/labs/doorbell/`, large font.
1. (2 min) Open `01_rtl/edge_detector.v`. Read it aloud: one flip-flop remembers last cycle's input; the output is "high now, low before".
2. (2 min) Open `02_testbenches/tb_edge_detector.v`: stimulus, expected value, PASS or FAIL.
3. (2 min) Run `iverilog -o e.vvp 02_testbenches/tb_edge_detector.v 01_rtl/edge_detector.v && vvp e.vvp`. Show PASS.
4. (2 min) Pause point: break it on purpose (invert the output), run again, show FAIL. Ask: "which line of the testbench caught it?" Undo the change.
5. (2 min) Open the waveform in GTKWave; show the one-cycle pulse on a rising input. "Lab 1 is the same loop for the counter."

## 4. Demo: synthesis and timing report (Day 2 S1, 10 min, slide 72)
Set-up: mentor's licensed SCL 0.8 µm setup, Doorbell synthesized with a 10 ns clock; Sky130 STA report from a PD laptop ready as the second view.
1. (2 min) Show the constraints file: the clock definition and input and output delays. "This is how we tell the tool what fast enough means."
2. (3 min) Run synthesis; show the area report: cell count, total area, most-used cells.
3. (3 min) Open the timing report for the worst path: start point, end point, data arrival, required time, slack. Read the slack out and say whether timing is met.
4. (2 min) Switch to the Sky130 report (`python3 -m librelane --dockerized --to OpenROAD.STAPrePNR config.json`, pilot WNS +4.21 ns). "Same design, two PDKs, two answers. In Lab 3 you produce the area numbers yourselves."
Fallback (no SCL setup): show only the Sky130 synthesis and STA reports.
