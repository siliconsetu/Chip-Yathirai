#!/usr/bin/env bash
# Pilot part 2: the items not covered by run_pilot.sh (about 10 minutes).
# Run INSIDE the LibreLane container, from pd/labs/cpu8_pd/configs:   bash ../../../../mentor/pd/tools/run_remaining.sh 2>&1 | tee pilot2_log.txt
set -u
TOOLS="$(cd "$(dirname "$0")" && pwd)"
cd "$TOOLS/../../../pd/labs/cpu8_pd/configs"
t() { local s=$(date +%s); echo "=== $1"; librelane --run-tag "$1" "${@:2}" > "pilot2_$1.out" 2>&1 && echo "    ok" || echo "!!! $1 FAILED (see pilot2_$1.out)"; echo "    took $(( $(date +%s) - s )) s"; }

# Lab 7 step 3: timing repair settings at 4 ns
t p_l7_resizer lab7_resizer_ref.json

# Lab 8 sweep and capstone target (8 ns): 9, 8, 7, 6 ns full flows
for P in 9 8 7 6; do
  python3 -c "import json;b=json.load(open('base.json'));b['CLOCK_PERIOD']=$P.0;json.dump(b,open('pilot_sweep_$P.json','w'),indent=2)"
  t p_sweep_$P pilot_sweep_$P.json
done

echo "=== Lab 3 global-routing overflow (base vs dense)"
for r in p_base p_l3_dense3; do echo "--- $r"; grep -i -h "overflow" runs/$r/*-openroad-globalrouting/*.log 2>/dev/null | tail -4; done

python3 "$TOOLS/collect_metrics.py"
rm -f pilot_sweep_*.json
echo "=== Send back: the lines above (or pilot2_log.txt)"
