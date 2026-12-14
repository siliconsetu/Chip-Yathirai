#!/usr/bin/env bash
# Make the PD Lab 6 broken run (planted DRC errors + one LVS port mismatch) from a clean CPU8 run.
# Run INSIDE the LibreLane container, from pd/labs/cpu8_pd/configs (the script lives in mentor/pd/tools/):
#     bash ../../../../mentor/pd/tools/make_lab6_broken.sh            (uses runs/p_base)
#     bash ../../../../mentor/pd/tools/make_lab6_broken.sh l5_base    (uses another clean run tag)
# Output:
#     broken_drc_lvs/                  -> give to students (USB / hub laptop)
#     broken_drc_lvs_KEY/LAB6_KEY.md   -> MENTOR ONLY (copy to the USB MENTOR_ONLY folder)
# Both folders are ignored by git.
set -u
TAG="${1:-p_base}"
TOP=cpu8_core
HERE="$(pwd)"
TOOLS="$(cd "$(dirname "$0")" && pwd)"
RUN="$HERE/runs/$TAG"
OUT="$HERE/broken_drc_lvs"
KEYD="$HERE/broken_drc_lvs_KEY"
WORK="$HERE/broken_drc_lvs_work"

say(){ echo; echo "=== $*"; }
die(){ echo "ERROR: $*"; exit 1; }

GDS="$(ls "$RUN"/final/gds/$TOP.gds 2>/dev/null | head -1)"
PNL="$(ls "$RUN"/final/pnl/$TOP.pnl.v 2>/dev/null | head -1)"
[ -n "$GDS" ] || die "no $RUN/final/gds/$TOP.gds. Run the clean flow first: python3 -m librelane --run-tag $TAG base.json"
[ -n "$PNL" ] || die "no $RUN/final/pnl/$TOP.pnl.v in the clean run"

say "Finding the Sky130A PDK"
PDKDIR=""
for d in "${PDK_ROOT:-}" "$HOME/.ciel" /root/.ciel; do
  [ -n "$d" ] && [ -d "$d" ] && PDKDIR="$(find -L "$d" -maxdepth 6 -type d -name sky130A 2>/dev/null | head -1)" && [ -n "$PDKDIR" ] && break
done
[ -n "$PDKDIR" ] || PDKDIR="$(find / -maxdepth 7 -type d -name sky130A -path '*ciel*' 2>/dev/null | head -1)"
[ -n "$PDKDIR" ] || die "Sky130A PDK not found. Set PDK_ROOT and re-run."
MAGICRC="$PDKDIR/libs.tech/magic/sky130A.magicrc"
NETGEN_SETUP="$PDKDIR/libs.tech/netgen/sky130A_setup.tcl"
CELLSPICE="$PDKDIR/libs.ref/sky130_fd_sc_hd/spice/sky130_fd_sc_hd.spice"
KDRC="$(find -L "$PDKDIR/libs.tech/klayout" -name 'sky130A_mr.drc' 2>/dev/null | head -1)"
echo "PDK: $PDKDIR"
for f in "$MAGICRC" "$NETGEN_SETUP" "$CELLSPICE"; do [ -f "$f" ] || die "missing $f"; done

rm -rf "$OUT" "$WORK"; mkdir -p "$OUT" "$KEYD" "$WORK"

say "1/5 Planting errors with KLayout"
klayout -b -r "$TOOLS/lab6_inject.py" -rd inp="$GDS" -rd out="$OUT/${TOP}_broken.gds" -rd key="$KEYD/LAB6_KEY.md" \
  || die "KLayout inject failed"

# Magic: DRC + extraction (broken), extraction only (clean, for the sanity check)
mk_magic(){ # $1 gds, $2 spice out, $3 drc report ("" = skip DRC)
cat > "$WORK/m.tcl" <<EOF
gds read $1
load $TOP
select top cell
if {"$3" ne ""} {
  drc euclidean on
  drc style drc(full)
  drc check
  drc catchup
  set f [open "$3" w]
  set n 0
  foreach {why boxes} [drc listall why] {
    puts \$f "[llength \$boxes]\t\$why"
    foreach b \$boxes { puts \$f "\t\$b" }
    incr n [llength \$boxes]
  }
  puts \$f "TOTAL \$n"
  close \$f
}
extract do local
extract all
ext2spice lvs
ext2spice -o $2
quit -noprompt
EOF
( cd "$WORK" && magic -dnull -noconsole -rcfile "$MAGICRC" "$WORK/m.tcl" > "$WORK/magic_$(basename "$2" .spice).log" 2>&1 )
}

say "2/5 Magic DRC and extraction on the broken GDS (a few minutes)"
mk_magic "$OUT/${TOP}_broken.gds" "$WORK/broken.spice" "$OUT/magic_drc_report.txt"
tail -1 "$OUT/magic_drc_report.txt" 2>/dev/null || echo "WARNING: no Magic DRC report; see $WORK/magic_broken.log"

say "3/5 KLayout DRC on the broken GDS"
if [ -n "$KDRC" ]; then
  klayout -b -r "$KDRC" -rd input="$OUT/${TOP}_broken.gds" -rd topcell=$TOP -rd report="$OUT/klayout_drc.lyrdb" \
     -rd feol=true -rd beol=true -rd offgrid=true -rd floating_met=false -rd seal=false -rd thr=4 \
     > "$WORK/klayout_drc.log" 2>&1 || echo "WARNING: KLayout DRC returned an error; see $WORK/klayout_drc.log"
  [ -f "$OUT/klayout_drc.lyrdb" ] && echo "markers: $(grep -c '<item>' "$OUT/klayout_drc.lyrdb")"
else
  echo "WARNING: sky130A_mr.drc not found; skipping KLayout DRC (Magic report is enough)"
fi

lvs(){ # $1 spice, $2 report
cat > "$WORK/lvs.tcl" <<EOF
set c1 [readnet spice $1]
set c2 [readnet spice $CELLSPICE]
readnet verilog $PNL \$c2
lvs "\$c1 $TOP" "\$c2 $TOP" $NETGEN_SETUP $2
quit
EOF
( cd "$WORK" && netgen -batch source "$WORK/lvs.tcl" > "$WORK/$(basename "$2").log" 2>&1 )
}

say "4/5 LVS sanity check on the CLEAN GDS (should match)"
mk_magic "$GDS" "$WORK/clean.spice" ""
lvs "$WORK/clean.spice" "$WORK/lvs_clean_report.txt"
grep -iE "match uniquely|do not match|netlists match" "$WORK/lvs_clean_report.txt" | tail -2

say "5/5 LVS on the BROKEN GDS (should NOT match)"
lvs "$WORK/broken.spice" "$OUT/lvs_report.txt"
grep -iE "match uniquely|do not match|netlists match" "$OUT/lvs_report.txt" | tail -2

cat > "$OUT/README.md" <<EOF
# PD Lab 6 broken run

A copy of a clean CPU8 layout with planted problems. Find them, name the rule class, and write the fix.

* \`${TOP}_broken.gds\`: the layout. Open it with \`klayout ${TOP}_broken.gds\`
* \`klayout_drc.lyrdb\`: DRC markers. In KLayout: Tools > Marker Browser > File > Open, pick this file
* \`magic_drc_report.txt\`: Magic DRC: count per rule, then the box of each error (Magic internal units)
* \`lvs_report.txt\`: Netgen LVS report. Look for "Netlists do not match" and the pins section

Answer in your lab table: for each problem, the class (width, spacing, enclosure, area, port mismatch, short, open), where it is, and the fix.
EOF

say "Summary"
echo "Student folder : $OUT"
ls -la "$OUT"
echo "Mentor key     : $KEYD/LAB6_KEY.md  (MENTOR ONLY)"
echo "Work files     : $WORK  (logs; can be deleted)"
echo
echo "Expected: Magic DRC TOTAL > 0, clean LVS matches, broken LVS does NOT match."
