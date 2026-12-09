# Chip Yathirai CY — Lab 3: synthesis and timing (LibreLane + Sky130)

This folder runs `doorbell_top` through the open-source **LibreLane** flow
(the successor to OpenLane 2) on the **Sky130** PDK.

## Running on a laptop (LibreLane, Sky130)

1. Use a laptop that passed the Day 0 LibreLane smoke test (see the PD install plan).
2. From this folder (`03_synthesis_physical_design/`), run:

   ```bash
   python3 -m librelane --dockerized config.json
   ```

   The RTL paths in `config.json` are relative to this folder, so nothing needs uploading.
3. For Lab 3, synthesis and the timing report are enough; the rest of the flow is covered in the PD stream.
4. Outputs land in `runs/<timestamp>/` (final results under `final/`):
   - `gds/doorbell_top.gds`  — the GDSII layout (the "blueprint" for the fab)
   - `def/doorbell_top.def`  — placement & routing in text form
   - `reports/`              — area, timing, power reports

5. Open the `.gds` file in **KLayout** to visually inspect the layout.

## Lab 3 on any laptop (Yosys, no Docker)

FE laptops and any laptop without LibreLane can still synthesize onto real Sky130 cells:

```bash
sh run_synth_yosys.sh            # needs yosys (free tools kit) or: pip install yowasp-yosys
```

It reads the RTL, maps it to `sky130_fd_sc_hd` cells using `sky130_fd_sc_hd__tt_025C_1v80.lib` (shipped in the lab kit),
prints the logic depth (`ltp`) and writes the cell count and area to `synth.log`, plus a gate-level netlist.

Timing (worst slack) needs static timing analysis. The mentor shows it on screen, and PD laptops can run it:

```bash
python3 -m librelane --dockerized --to OpenROAD.STAPrePNR config.json
```

## What to look at (map back to PPACT, Session 1)

| Report file | What it tells you | PPACT lens |
|---|---|---|
| `reports/synthesis/*.stat.rpt` | Cell count, gate count | Area |
| `reports/placement/*.rpt` | Core utilization % | Area, Cost |
| `reports/routing/*.rpt` | Wire length, congestion | Performance, Power |
| `reports/signoff/*.power.rpt` | Estimated leakage + dynamic power | Power, Thermal |
| `reports/signoff/*.sta.rpt` (timing) | Worst slack, max frequency | Performance |

## Trade-off Exercise (Session 8 hands-on)

Run the flow THREE times, changing only ONE setting each time, and
fill in the table in `tradeoff_worksheet.md`:

1. **Baseline**: `config.json` as provided (`FP_CORE_UTIL: 35`, `SYNTH_STRATEGY: "AREA 0"`)
2. **Tighter floorplan**: change `FP_CORE_UTIL` to `60` — observe area shrink,
   but placement/routing congestion and runtime increase.
3. **Speed-focused synthesis**: change `SYNTH_STRATEGY` to `"DELAY 0"` — observe
   gate count and area INCREASE (bigger/faster cells used), but timing slack improves.

This hands-on directly demonstrates the PPACT trade-off framework from
Session 1: squeezing AREA can hurt ROUTABILITY (a proxy for POWER/PERFORMANCE
due to longer wires), and optimizing for PERFORMANCE (DELAY) costs AREA
(and therefore COST, since area drives die cost).
