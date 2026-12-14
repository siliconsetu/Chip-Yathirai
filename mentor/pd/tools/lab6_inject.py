# KLayout batch script: plant known DRC errors and one LVS port mismatch in a copy of the clean GDS.
# Run: klayout -b -r lab6_inject.py -rd inp=<clean.gds> -rd out=<broken.gds> -rd key=<key.md>
# Sky130 layers: met1 68/20, via 68/44, met2 69/20. Pin labels: 68/5 (met1), 69/5 (met2), 70/5 (met3).
try:
    import pya
except ImportError:
    import klayout.db as pya  # standalone python module (testing)

inp = globals().get("inp"); out = globals().get("out"); key = globals().get("key")
ly = pya.Layout()
ly.read(inp)
top = ly.top_cell()
dbu = ly.dbu
bb = top.bbox()
M1, VIA, M2 = ly.layer(68, 20), ly.layer(68, 44), ly.layer(69, 20)

def um(v): return int(round(v / dbu))
# Test strip just right of the die, so planted shapes never touch real wiring
X0 = bb.right * dbu + 5.0
Y0 = bb.bottom * dbu + 5.0
def box(layer, x, y, w, h):
    top.shapes(layer).insert(pya.Box(um(x), um(y), um(x + w), um(y + h)))

rows = []
# E1 met1 spacing 0.07 um (rule m1.2, min 0.14)
box(M1, X0, Y0, 1.0, 0.5); box(M1, X0, Y0 + 0.57, 1.0, 0.5)
rows.append(("E1", "met1 spacing", "m1.2 (min 0.14 um)", X0, Y0, "two met1 shapes 0.07 um apart", "move them apart to >= 0.14 um, or merge them"))
# E2 met2 width 0.10 um (rule m2.1, min 0.14)
box(M2, X0 + 3, Y0, 0.10, 3.0)
rows.append(("E2", "met2 width", "m2.1 (min 0.14 um)", X0 + 3, Y0, "met2 wire 0.10 um wide", "widen to >= 0.14 um"))
# E3 via with no metal enclosure (via.4a / m2.4 family) - also small-area metal
box(VIA, X0 + 6, Y0, 0.15, 0.15); box(M1, X0 + 6, Y0, 0.15, 0.15); box(M2, X0 + 6, Y0, 0.15, 0.15)
rows.append(("E3", "via enclosure", "via.4a / m2.4 (met1/met2 must extend past the via)", X0 + 6, Y0, "via with met1 and met2 exactly its size (also flags min area)", "extend met1 and met2 around the via (use the PDK via cell)"))
# E4 met1 minimum area (rule m1.6, min 0.083 um^2)
box(M1, X0 + 9, Y0, 0.2, 0.2)
rows.append(("E4", "met1 minimum area", "m1.6 (min 0.083 um^2)", X0 + 9, Y0, "met1 square 0.2 x 0.2 um = 0.04 um^2", "enlarge or delete the shape"))

# L1: rename one port label (port mismatch in LVS)
renamed = None
for target in ("mem_we",):
    for li in ly.layer_indexes():
        for sh in list(top.shapes(li).each()):
            if sh.is_text() and sh.text_string == target:
                t = sh.text; t.string = target + "_x"; sh.text = t
                renamed = (target, ly.get_info(li).to_s())
if not renamed:
    for li in ly.layer_indexes():
        for sh in list(top.shapes(li).each()):
            if sh.is_text() and sh.text_string.startswith("mem_we") and not renamed:
                t = sh.text; old = t.string; t.string = old + "_x"; sh.text = t
                renamed = (old, ly.get_info(li).to_s())

ly.write(out)

with open(key, "w") as f:
    f.write("# PD Lab 6 broken run: ANSWER KEY (MENTOR ONLY - never copy to student folders)\n\n")
    f.write(f"Source GDS: {inp}\nBroken GDS: {out}\nPlanted shapes are in a test strip right of the die, starting at x={X0:.2f} um, y={Y0:.2f} um.\n\n")
    f.write("| ID | Class | Rule | x (um) | y (um) | What was planted | Fix |\n|---|---|---|---|---|---|---|\n")
    for r in rows:
        f.write(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]:.2f} | {r[4]:.2f} | {r[5]} | {r[6]} |\n")
    if renamed:
        f.write(f"| L1 | LVS port mismatch | Netgen: pin/port names differ | - | - | label '{renamed[0]}' on layer {renamed[1]} renamed to '{renamed[0]}_x' | restore the label / fix the pin name in the layout |\n")
    else:
        f.write("| L1 | NOT PLANTED | no 'mem_we' label found in the GDS | | | | |\n")
    f.write("\nNotes: E3 also triggers minimum-area rules on met1 and met2. The exact rule names in the reports may differ slightly between Magic and KLayout decks; the class is what students must name.\n")
print("planted", [r[0] for r in rows], "label", renamed)
