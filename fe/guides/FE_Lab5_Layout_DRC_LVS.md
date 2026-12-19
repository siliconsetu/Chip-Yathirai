# FE Lab 5: layout view, DRC and LVS
**Day 2 S3, 60 min, plus 20 min after the break in S4. Pairs. Tools: LibreLane on Sky130 (Magic, KLayout, Netgen).**

**Goal:** finish the CPU8 core to GDS, read the DRC and LVS results, and explain one rule.

## Steps
1. **Full flow (20 min, runs while you read).** In the LibreLane container, in `pd/labs/cpu8_pd/configs`:
   ```
   librelane --run-tag fe_l5 base.json
   ```
   It routes, writes the GDS and runs the sign-off checks. Watch the step folders appear in `runs/fe_l5/`.
2. **Layout view (10 min).**
   ```
   librelane --last-run --flow OpenInKLayout base.json
   ```
   Turn layers on and off: diffusion, poly, li1, met1 to met5. Which metal carries the power stripes?
3. **DRC (15 min).** Open the reports in `runs/fe_l5/*-magic-drc/` and `*-klayout-drc/`. Write down the violation counts (expected 0 on the base run). Then open the mentor's broken example `broken_drc_lvs/` (the same one PD Lab 6 uses; the mentor makes it before the session and shares it from the hub laptop or USB: copy the `broken_drc_lvs/` folder into `pd/labs/cpu8_pd/configs/`), pick one marker and name its rule: width, spacing, enclosure, density or antenna.
4. **LVS (15 min).** Open `runs/fe_l5/*-netgen-lvs/`. Find the line "Circuits match uniquely". In the broken example, find the mismatch and say what kind it is: short, open, missing device or port mismatch.
5. **After the break (20 min).** Finish any of the above and write two sentences per check in your notes: what it compares and what a failure means.

| Check | Report folder | Result on fe_l5 |
|---|---|---|
| Magic DRC | `*-magic-drc/` | |
| KLayout DRC | `*-klayout-drc/` | |
| LVS | `*-netgen-lvs/` | |
| Antenna | `*-openroad-checkantennas/` | |

## Exit check
The DRC and LVS reports are produced, and you can explain one DRC marker and the LVS result.
