#!/usr/bin/env bash
# Stage-by-stage pilot run with a pause after every stage.
# Run INSIDE the LibreLane container (python3 -m librelane --dockerized), from mentor/pd/tools:
#     bash stepwise_pilot.sh cpu8        # CPU8 core (PD), uses pd/labs/cpu8_pd/configs/base.json
#     bash stepwise_pilot.sh doorbell    # Doorbell (FE/CY), uses pilot_doorbell.json
# Log: stepwise_<design>.log (stage banners, LibreLane output and key metrics after each stage).
set -u
cd "$(dirname "$0")"
case "${1:-}" in
  cpu8)     CFG=../../../pd/labs/cpu8_pd/configs/base.json; TAG=step_cpu8 ;;
  doorbell) CFG=pilot_doorbell.json;  TAG=step_doorbell ;;
  *) echo "usage: bash stepwise_pilot.sh cpu8|doorbell"; exit 1 ;;
esac
RUNS="$(dirname "$CFG")/runs/$TAG"
LOG="stepwise_${1}.log"
: > "$LOG"

# stage name | --from | --to   (step IDs of the LibreLane Classic flow, v3.0.17)
STAGES=(
 "1 Lint, synthesis, pre-layout timing||OpenROAD.STAPrePNR"
 "2 Floor plan and power grid|OpenROAD.Floorplan|Odb.RemovePDNObstructions"
 "3 Placement (global, IO, detailed)|Odb.AddRoutingObstructions|OpenROAD.DetailedPlacement"
 "4 Clock tree synthesis and post-CTS timing|OpenROAD.CTS|OpenROAD.STAMidPNR-2"
 "5 Routing (global, antenna repair, detailed)|OpenROAD.GlobalRouting|Checker.WireLength"
 "6 Fill, parasitics (RCX), post-route timing, IR drop|OpenROAD.FillInsertion|OpenROAD.IRDropReport"
 "7 GDS stream-out and DRC (Magic, KLayout)|Magic.StreamOut|Checker.KLayoutDRC"
 "8 LVS and sign-off checks|Magic.SpiceExtraction|"
)

metrics() {
python3 - "$RUNS" <<'PY'
import glob, json, os, sys
run = sys.argv[1]
steps = sorted(d for d in glob.glob(os.path.join(run, "[0-9]*-*")) if os.path.isdir(d))
m = {}
for d in reversed(steps):
    p = os.path.join(d, "state_out.json")
    if os.path.exists(p):
        m = json.load(open(p)).get("metrics", {}); last = os.path.basename(d); break
else:
    print("  (no metrics yet)"); sys.exit()
keys = ["design__instance__count", "design__instance__area", "design__core__area", "timing__setup__ws", "timing__hold__ws",
        "timing__setup__tns", "clock__skew__worst_setup", "route__wirelength", "route__drc_errors", "antenna__violating__nets",
        "magic__drc_error__count", "klayout__drc_error__count", "design__lvs_error__count", "power__total"]
print(f"  last step folder: {last}")
for k in keys:
    if k in m: print(f"  {k:<28} {m[k]}")
print("  step folders so far (reports and logs inside):")
for d in steps[-12:]: print("   ", os.path.basename(d))
PY
}

total=${#STAGES[@]}; i=0
for s in "${STAGES[@]}"; do
  i=$((i+1)); IFS='|' read -r NAME FROM TO <<<"$s"
  ARGS=(--run-tag "$TAG"); [ -n "$FROM" ] && ARGS+=(--from "$FROM"); [ -n "$TO" ] && ARGS+=(--to "$TO")
  {
    echo; echo "################################################################"
    echo "### STAGE $NAME   ($i of $total)   design: $1"
    echo "### $(date '+%H:%M:%S')  librelane ${ARGS[*]} $CFG"
    echo "################################################################"
  } | tee -a "$LOG"
  start=$(date +%s)
  librelane "${ARGS[@]}" "$CFG" 2>&1 | tee -a "$LOG"
  rc=${PIPESTATUS[0]}
  {
    echo "### END STAGE $i: exit code $rc, took $(( $(date +%s) - start )) s"
    echo "### Key metrics after stage $i:"; metrics
  } | tee -a "$LOG"
  if [ "$rc" -ne 0 ]; then echo "### Stage $i FAILED. Send $LOG to the PD thread." | tee -a "$LOG"; exit "$rc"; fi
  if [ "$i" -lt "$total" ]; then
    read -r -p ">>> Press Enter for stage $((i+1)), or type q then Enter to stop: " ans
    [ "$ans" = "q" ] && { echo "### Stopped by user after stage $i" | tee -a "$LOG"; exit 0; }
  fi
done
echo "### ALL STAGES DONE. Layout: librelane --run-tag $TAG --flow OpenInKLayout $CFG" | tee -a "$LOG"
