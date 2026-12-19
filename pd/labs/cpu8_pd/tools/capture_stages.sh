#!/usr/bin/env bash
# Collect the results of one LibreLane run, stage by stage: a results table and layout pictures.
# Run INSIDE the LibreLane container, from pd/labs/cpu8_pd/configs:
#     bash ../tools/capture_stages.sh l5_base     (any folder name under runs/)
# Output: stage_capture_<tag>/ with results.txt (table for your lab sheet), stage_metrics.json and PNG pictures.
set -u
TAG="${1:-}"
[ -n "$TAG" ] || { echo "Usage: bash ../tools/capture_stages.sh <run-tag>   (a folder name under runs/, e.g. l5_base)"; ls runs 2>/dev/null; exit 1; }
TOOLS="$(cd "$(dirname "$0")" && pwd)"
RUN="runs/$TAG"
[ -d "$RUN" ] || { echo "ERROR: no $RUN here. cd to pd/labs/cpu8_pd/configs first."; exit 1; }
PDKDIR=""
for d in "${PDK_ROOT:-}" "$HOME/.ciel" /root/.ciel; do
  [ -n "$d" ] && [ -d "$d" ] && PDKDIR="$(find -L "$d" -maxdepth 6 -type d -name sky130A 2>/dev/null | head -1)" && [ -n "$PDKDIR" ] && break
done
[ -n "$PDKDIR" ] || PDKDIR="$(find / -maxdepth 7 -type d -name sky130A -path '*ciel*' 2>/dev/null | head -1)"
echo "PDK: ${PDKDIR:-not found (pictures will have no cell outlines)}"
klayout -b -r "$TOOLS/capture_stages.py" -rd run="$RUN" -rd out="stage_capture_$TAG" -rd pdk="$PDKDIR"
ls -la "stage_capture_$TAG"
