# Chip Yatra — Code & Scripts Bundle

Companion code for the "Chip Yatra: From Idea to Silicon" 2-day program
(Silicon Setu Initiative). All RTL is plain Verilog-2001, testbenches are
self-checking plain Verilog (compatible with Icarus Verilog on EDA Cloud
- no cocotb required).

## Folder Guide

| Folder | Session | Contents |
|---|---|---|
| 01_rtl/ | 4, 6 | All Verilog source modules (debouncer, edge detector, BCD counter, 7-seg decoder, blink pulse, sleep FSM, top-level integrations). bcd_counter.v and seg7_decoder.v are gate-level netlists here, because students write them in Lab 1 |
| 02_testbenches/ | 5, 6 | Self-checking Verilog testbenches for every module + full integration |
| 03_synthesis_physical_design/ | 8 | OpenLane config for Sky130, trade-off worksheet |
| 04_fpga_cmoda7/ | 9 | FPGA wrapper, XDC constraints, Vivado batch-mode TCL scripts for the Digilent Cmod A7-35T |
| 05_dft/ | 7 | Scan chain notes + fault-injection exercise |
| 06_low_power/ | 6 | Clock gating deep-dive, ICG cell, wake-latency discussion |
| docs/ | 2 | Formal specification document (spec.md) |

## Quick Start: Run Everything in Simulation (Session 5)

Both simulators are supported and verified PASS: 7/7.

### Option A: Verilator 5.x

Two flags are mandatory -- without them, clk never toggles and nothing runs:
- `--timing`  enables #delay and @(posedge clk) in initial blocks
- `--binary`  auto-generates main() so no sim_main.cpp is needed

```bash
cd 02_testbenches
sh run_verilator.sh   # all 7 TBs, PASSED: 7/7  (or: sh run_iverilog.sh)
```

Single testbench example:
```bash
verilator --binary --timing -Wall -Wno-WIDTHTRUNC -Wno-BLKSEQ \
  tb_bcd_counter.v ../01_rtl/bcd_counter.v
./obj_dir/Vtb_bcd_counter
```

### Option B: Icarus Verilog (iverilog) - EDA Cloud

```bash
cd 02_testbenches
iverilog -o tb_d.out tb_debouncer.v ../01_rtl/debouncer.v && vvp tb_d.out
iverilog -o tb_e.out tb_edge_detector.v ../01_rtl/edge_detector.v && vvp tb_e.out
iverilog -o tb_b.out tb_bcd_counter.v ../01_rtl/bcd_counter.v && vvp tb_b.out
iverilog -o tb_s.out tb_seg7_decoder.v ../01_rtl/seg7_decoder.v && vvp tb_s.out
iverilog -o tb_f.out tb_sleep_fsm.v ../01_rtl/sleep_fsm.v && vvp tb_f.out

iverilog -o tb_t.out tb_doorbell_top.v ../01_rtl/doorbell_top.v \
    ../01_rtl/debouncer.v ../01_rtl/edge_detector.v ../01_rtl/bcd_counter.v \
    ../01_rtl/seg7_decoder.v ../01_rtl/blink_pulse.v ../01_rtl/sleep_fsm.v
vvp tb_t.out

iverilog -o tb_lp.out tb_doorbell_top_lowpower.v ../01_rtl/doorbell_top_lowpower.v \
    ../01_rtl/debouncer.v ../01_rtl/edge_detector.v ../01_rtl/bcd_counter.v \
    ../01_rtl/seg7_decoder.v ../01_rtl/blink_pulse.v ../01_rtl/sleep_fsm.v
vvp tb_lp.out
```

Add `gtkwave tb_<name>.vcd` after any iverilog run to view waveforms.
For Verilator VCD output, add `--trace` to the compile flags.

## Design Module Map

```
doorbell_top
 |- debouncer        (filters button noise)
 |- edge_detector    (turns level -> single pulse)
 |- bcd_counter      (0-9 visitor count, with memory)
 |- seg7_decoder     (BCD -> 7-segment, pure combinational)
 |- blink_pulse      (one-shot LED pulse)
 \- sleep_fsm        (idle timeout -> sleep, activity -> wake)

doorbell_top_lowpower  (Session 6 variant)
 |- ...same blocks...
 \- clock_gate_icg   (glitch-free clock gate for counter/display)
```

## Session-by-Session Usage

- Session 2 (Spec & Architecture): read docs/spec.md
- Session 4 (RTL Design): walk through 01_rtl/*.v in dependency order
  (debouncer -> edge_detector -> bcd_counter -> seg7_decoder -> blink_pulse
  -> sleep_fsm -> doorbell_top)
- Session 5 (Verification): run 02_testbenches/*.v per Quick Start above
- Session 6 (Low Power): 06_low_power/README.md + doorbell_top_lowpower.v
- Session 7 (DFT): 05_dft/README.md
- Session 8 (Physical Design): 03_synthesis_physical_design/ (OpenLane + Sky130)
- Session 9 (FPGA Emulation): 04_fpga_cmoda7/ (Xilinx Vivado WebPACK, Cmod A7-35T)
- Session 10 (Post-Silicon Validation): use the same testbenches as a
  "bring-up checklist" - re-run each test against the physical chip's
  observed behavior and compare
