#!/usr/bin/env bash
# Capture stage metrics and layout pictures of one CPU8 run for the PD results deck.
# Run INSIDE the LibreLane container, from pd/labs/cpu8_pd/configs:
#     bash ../../../../mentor/pd/tools/capture_stages.sh            (uses runs/p_base)
#     bash ../../../../mentor/pd/tools/capture_stages.sh p_l7_fast  (another run tag)
# Output: stage_capture_<tag>/ with stage_metrics.json and PNG pictures. Zip it and send it for the deck:
#     (outside the container)  cd ~/Chip-Yathirai/pd/labs/cpu8_pd/configs && zip -r stage_capture_p_base.zip stage_capture_p_base
set -u
TAG="${1:-p_base}"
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
