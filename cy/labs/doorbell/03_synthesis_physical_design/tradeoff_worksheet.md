# Session 8 — Physical Design PPACT Trade-off Worksheet

Run the OpenLane flow three times as described in README.md and fill in
the results below. Then answer the discussion questions.

## Results Table

| Run | Config change | Core Area (um^2) | Cell Count | Worst Slack (ns) | Total Power (uW) | Runtime |
|---|---|---|---|---|---|---|
| 1. Baseline | FP_CORE_UTIL=35, SYNTH_STRATEGY="AREA 0" | | | | | |
| 2. Tighter floorplan | FP_CORE_UTIL=60 | | | | | |
| 3. Speed-focused | SYNTH_STRATEGY="DELAY 0" | | | | | |

## PPACT Mapping

For each run, note which of the 5 lenses (Performance, Power, Area, Cost,
Thermal) improved, which got worse, and which stayed about the same.

| Run | Performance | Power | Area | Cost (proxy = Area) | Thermal (proxy = Power) |
|---|---|---|---|---|---|
| 2 vs 1 | | | | | |
| 3 vs 1 | | | | | |

## Discussion Questions

1. Did shrinking the floorplan (Run 2) actually reduce the GDS area
   reported, or did routing congestion force the tool to use a larger
   area than requested? What does this tell you about "target" vs
   "actual" in physical design?

2. In Run 3 (DELAY-focused synthesis), did the worst slack improve?
   By how much? What happened to cell count and area as a result?

3. If our doorbell chip needed to run at 500MHz instead of 100MHz,
   which run's strategy would you start from, and why?

4. Our doorbell is tiny (a few dozen cells). At what point do you think
   congestion-driven area growth (seen in Run 2) becomes a SERIOUS
   problem rather than a minor one - for a chip with millions of cells?
