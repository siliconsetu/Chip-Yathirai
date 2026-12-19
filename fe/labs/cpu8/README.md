# CPU8: FE case study reference design

This is an 8-bit multi-cycle CPU built from the CPU role-play instruction set, plus HALT. It is the reference ("golden") build for the Front End stream. Students re-create it, write its test plan and testbench, and synthesize it.

| | |
|---|---|
| Data / address | 8-bit / 8-bit, 256-byte shared program and data memory (von Neumann) |
| Registers | A, B, C, D, PC, AR (address register), IR (command register), plus a carry flag |
| ISA | 10 opcodes: LOAD to A/B/D, store A/C, ADD, DEC, JMPDNZ, OUT, HALT. Illegal opcodes trap. |
| Timing | Multi-cycle FSM with 8 states. A 1-byte op takes 3 cycles, a jump 4, a store 5, and a load or out 6. |

## Files
* `rtl/cpu8_core.v`: the CPU, with the ISA table in its header.
* `rtl/ram256.v`: 256 × 8 synchronous RAM with a `$readmemh` image.
* `rtl/cpu8_top.v`: the core plus RAM.
* `prog/fibonacci.hex`: the role-play program with HALT added.
* `tb/tb_cpu8.v`: a self-checking testbench. It runs Fibonacci for 0 to 14 iterations against a model, then checks the illegal-opcode trap.
* `synth/synth.ys`: generic Yosys synthesis of the core.
* `docs/roleplay_original/`: the original CPU role-play PDFs (the mentor review of the pack is in `mentor/fe/guides/`).

## Run it (from this folder)
```
# Verilator 5
verilator --binary --timing -Wno-fatal --top-module tb_cpu8 tb/tb_cpu8.v rtl/*.v && ./obj_dir/Vtb_cpu8
# Icarus (fallback)
iverilog -g2005 -o sim tb/tb_cpu8.v rtl/*.v && vvp sim
# Lint
verilator --lint-only -Wall --top-module cpu8_top rtl/*.v
# Synthesis
yosys -s synth/synth.ys
```

## Verified on 8 Dec 2026
* Verilator 5.020: all 16 tests pass. Icarus 12.0: all 16 tests pass.
* The RTL lints clean with `verilator -Wall`.
* Yosys 0.33: 71 flip-flops and about 215 gates after ABC, with no latches.

## Verilator and SystemVerilog support (Crucible ships Verilator 5.052, tested here on 8 Dec 2026)
* CPU8 tests pass on 5.052, and the RTL lints clean.
* **Full UVM 2020-3.2 runs.** The CPU8 UVM bench (`starter/lab9/run.sh`) builds in about 80 seconds on 4 cores, so expect longer on student laptops. Build once, then reuse the build.
* **Constraints work, but only if the `z3` solver is installed.** Without it, randomize() fails with a warning and values come out unconstrained. Add z3 to the Day 0 laptop install.
* **Covergroups work** when you compile with `--coverage-user` (or `--coverage`) and read `coverage.dat` with `verilator_coverage`. Calling `get_coverage()` inside the simulation returns 0.
* `##[m:n]` sequence ranges in assertions work.

## Lab material
* `../../guides/`: the student guide for every FE lab (map: `fe/guides/README.md`).
* `tb/common/cpu8_pkg.sv`: the reference model and the constrained random program generator.
* `tb/uvm/`: Lab 9 support files: `cpu8_if.sv`, `tb_top.sv` and the Apache-2.0 UVM 2020-3.2 package (`uvm-2020.3.2/`). Do not edit.
* The quizzes and games run on the activity hub (`hub/`).

## Added 14 Dec 2026
* `starter/lab8/` and `starter/lab9/`: student starting points for Labs 8 and 9 (both build and run as given).
* Reference solutions for Labs 7, 8 and 9 are in the mentor folder (`mentor/fe/cpu8/`), which is not in the student copy.
* `tb/common/cpu8_sva.sv`: assertions, bound to `cpu8_core`; add `--assert tb/common/cpu8_sva.sv`.
* The FE-T1 bug hunt lives in `../bughunt/`. Guides for every lab: `fe/guides/README.md`.
