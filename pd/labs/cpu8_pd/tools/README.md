# Results capture (students)

Collects the results of one of your runs, stage by stage, into one folder.

Inside the LibreLane container, from `pd/labs/cpu8_pd/configs`:

    bash ../tools/capture_stages.sh <run-tag>        e.g.  bash ../tools/capture_stages.sh l5_base

It prints a results table and writes `stage_capture_<run-tag>/`:
* `results.txt`: cells, area, die and core size, utilization, skew, wirelength, vias, DRC, WNS before and after routing, power, LVS
* `floorplan.png`, `pdn.png`, `placement.png`, `cts.png`, `routing.png`, `gds.png`: layout pictures of each stage
* `stage_metrics.json`: every metric at the end of each stage

Use it for your lab tables, the capstone checklist and PD-R2. Note: the reported clock skew includes the 0.25 ns clock uncertainty from the SDC.
