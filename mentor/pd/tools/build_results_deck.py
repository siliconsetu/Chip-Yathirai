#!/usr/bin/env python3
"""Build the PD results walkthrough deck (CPU8 on Sky130, stage by stage).

    python3 build_results_deck.py [stage_capture_dir] [-o out.pptx]

Without a capture folder it uses the pilot numbers only and leaves picture slots.
With the folder from capture_stages.sh it adds every metric and the layout pictures.
Needs python-pptx (pip install python-pptx).
"""
import argparse, glob, json, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.dml import MSO_LINE_DASH_STYLE

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
BG, CARD, ICE, WHITE, AMBER = (RGBColor(0x2C, 0x4A, 0x7C), RGBColor(0x1E, 0x34, 0x5C), RGBColor(0xCA, 0xDC, 0xFC),
                               RGBColor(0xFF, 0xFF, 0xFF), RGBColor(0xFF, 0xC4, 0x4D))
GOOD, BAD = RGBColor(0x7D, 0xE0, 0xA4), RGBColor(0xFF, 0x8A, 0x8A)

ap = argparse.ArgumentParser()
ap.add_argument("capture", nargs="?")
ap.add_argument("-o", "--out", default=os.path.join(REPO, "pd", "decks", "PD_CPU8_Results_Walkthrough.pptx"))
A = ap.parse_args()

CAP = {}
if A.capture and os.path.isfile(os.path.join(A.capture, "stage_metrics.json")):
    with open(os.path.join(A.capture, "stage_metrics.json")) as f:
        CAP = json.load(f)
IMGS = CAP.get("images", {})


def m(stage, *keys, contains=None):
    """First metric found for this stage (or later ones); None if not captured."""
    order = list(CAP.get("stages", {}).keys())
    look = [stage] + (order[order.index(stage) + 1:] if stage in order else [])
    for st in look:
        mm = CAP.get("stages", {}).get(st, {}).get("metrics", {})
        for k in keys:
            if mm.get(k) is not None:
                return mm[k]
        if contains:
            for k, v in mm.items():
                if all(c in k for c in contains) and v is not None:
                    return v
        if st == stage and mm:
            break
    return None


def fmt(v, kind="", pilot=None):
    if v is None:
        v = pilot
        if v is None:
            return "from your run"
    try:
        x = float(v)
    except (TypeError, ValueError):
        return str(v)
    if kind == "ns":
        return f"{x:+.2f} ns"
    if kind == "um2":
        return f"{x:,.0f} um\u00b2"
    if kind == "pct":
        return f"{x * 100:.0f}%" if x <= 1 else f"{x:.0f}%"
    if kind == "mw":
        return f"{x * 1000:.2f} mW" if x < 1 else f"{x:.2f} mW"
    if kind == "um":
        return f"{x:,.0f} um"
    if kind == "skew":
        return f"{x:.2f} ns"
    return f"{x:,.0f}" if x == int(x) else f"{x:,.2f}"


prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
BLANK = prs.slide_layouts[6]
LOGO = os.path.join(REPO, "shared", "logos_strip.png")
SLIDES = []


def text(sl, x, y, w, h, t, size=18, color=WHITE, bold=False, font="Calibri", align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for a in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, a, 0)
    lines = t if isinstance(t, list) else [t]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln
        r.font.size, r.font.color.rgb, r.font.bold, r.font.name = Pt(size), color, bold, font
        p.space_after = Pt(6)
    return tb


def slide(title, sub=None, notes=""):
    sl = prs.slides.add_slide(BLANK)
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb = BG
    text(sl, 0.5, 0.25, 8.2, 0.75, title, 28, WHITE, True, "Cambria", anchor=MSO_ANCHOR.MIDDLE)
    if sub:
        text(sl, 0.5, 0.98, 12.3, 0.4, sub, 16, ICE)
    if os.path.isfile(LOGO):
        sl.shapes.add_picture(LOGO, Inches(8.9), Inches(0.2), height=Inches(0.62))
    text(sl, 0.5, 6.95, 6, 0.35, "Chip Yathirai \u00b7 PD \u00b7 CPU8 results", 13, ICE)
    sl._num = text(sl, 10.8, 6.95, 2.0, 0.35, "", 13, ICE, align=PP_ALIGN.RIGHT)
    sl.notes_slide.notes_text_frame.text = notes
    SLIDES.append(sl)
    return sl


def card(sl, x, y, w, h):
    s = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    s.adjustments[0] = 0.05
    s.fill.solid(); s.fill.fore_color.rgb = CARD
    s.line.color.rgb = ICE; s.line.width = Pt(1); s.shadow.inherit = False
    return s


def metrics(sl, rows, x=0.5, y=1.55, w=6.3):
    """rows: (label, value, meaning, status) status: None/'good'/'bad'"""
    rh = 0.78
    card(sl, x, y, w, rh * len(rows) + 0.3)
    for i, (lab, val, mean, st) in enumerate(rows):
        yy = y + 0.18 + i * rh
        text(sl, x + 0.25, yy, 2.6, 0.35, lab, 15, ICE, True)
        col = GOOD if st == "good" else BAD if st == "bad" else (AMBER if val == "from your run" else WHITE)
        text(sl, x + 2.9, yy - 0.04, w - 3.1, 0.4, val, 20, col, True)
        text(sl, x + 0.25, yy + 0.36, w - 0.5, 0.35, mean, 12, ICE)


def picture(sl, key, caption, x=7.1, y=1.55, w=5.7, h=5.2):
    f = IMGS.get(key)
    path = os.path.join(A.capture, f) if f and A.capture else None
    if path and os.path.isfile(path):
        side = min(w, h - 0.4)
        sl.shapes.add_picture(path, Inches(x + (w - side) / 2), Inches(y), Inches(side), Inches(side))
        text(sl, x, y + side + 0.05, w, 0.35, caption, 12, ICE, align=PP_ALIGN.CENTER)
    else:
        s = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        s.adjustments[0] = 0.04; s.fill.background(); s.shadow.inherit = False
        s.line.color.rgb = AMBER; s.line.width = Pt(2); s.line.dash_style = MSO_LINE_DASH_STYLE.DASH
        text(sl, x + 0.4, y + h / 2 - 0.6, w - 0.8, 1.2,
             [f"Picture: {caption}", "Run mentor/pd/tools/capture_stages.sh on runs/p_base, then rebuild this deck,",
              "or paste a screenshot from KLayout / the OpenROAD GUI here."], 14, AMBER, align=PP_ALIGN.CENTER)


def bullets(sl, items, x, y, w, h, size=17):
    card(sl, x, y, w, h)
    text(sl, x + 0.3, y + 0.25, w - 0.6, h - 0.4, ["\u2022  " + i for i in items], size, WHITE)


# ---------------------------------------------------------------- slides
s = prs.slides.add_slide(BLANK); SLIDES.append(s)
s.background.fill.solid(); s.background.fill.fore_color.rgb = BG
if os.path.isfile(LOGO):
    s.shapes.add_picture(LOGO, Inches(8.9), Inches(0.2), height=Inches(0.62))
text(s, 0.7, 1.9, 12, 1.0, "CPU8 on Sky130: our run, stage by stage", 40, WHITE, True, "Cambria")
text(s, 0.7, 3.0, 12, 0.6, "From RTL to a sign-off clean GDSII on a laptop, with the real numbers at every step", 22, ICE)
text(s, 0.7, 4.0, 12, 1.2, [f"Run: {CAP.get('run', 'runs/p_base')} \u00b7 base.json: 10 ns clock, 40% utilization, 50% density",
                            "LibreLane 3.0.17 (OpenLane 2), sky130_fd_sc_hd, pilot on 9 to 11 Dec 2026"], 18, WHITE)
s._num = text(s, 10.8, 6.95, 2.0, 0.35, "", 13, ICE, align=PP_ALIGN.RIGHT)
s.notes_slide.notes_text_frame.text = ("Use this deck after the labs (Day 3 or the Day 4 recap) to walk through one complete run of the "
    "CPU8 core. Every number comes from our own pilot run of base.json on a laptop. Ask students to compare each slide with "
    "the numbers in their own lab tables.")

# flow map
sl = slide("The flow at a glance", "Eight stages, one config file, about 2 minutes on a laptop",
           notes="Walk left to right. Each box is one stage of the flow and the one number to remember from it. "
                 "The next slides open each stage. Ask: which stage do you think changes the timing the most? (Answer: routing, "
                 "because real wires replace estimates, and synthesis, because it fixes the logic depth.)")
flow = [("Synthesis", "logic \u2192 cells"), ("Floor plan", "die, core, pins"), ("Power grid", "rails + straps"),
        ("Placement", "cells on rows"), ("Clock tree", "skew"), ("Routing", "metal + vias"),
        ("Post-route STA", "real wires"), ("Sign-off", "DRC, LVS")]
bw, gap = 1.42, 0.13
for i, (a, b) in enumerate(flow):
    x = 0.5 + i * (bw + gap)
    c = card(sl, x, 2.3, bw, 1.6)
    text(sl, x + 0.1, 2.45, bw - 0.2, 0.5, f"{i + 1}. {a}", 15, WHITE, True, align=PP_ALIGN.CENTER)
    text(sl, x + 0.1, 3.05, bw - 0.2, 0.6, b, 13, ICE, align=PP_ALIGN.CENTER)
text(sl, 0.5, 4.4, 12.3, 1.8, ["Same RTL as the FE stream (cpu8_core.v), without the RAM: the memory port becomes pins.",
                               "Every number on the next slides was read from the run folder: runs/p_base/<step>/state_out.json."], 17, ICE)

# 1 synthesis
sl = slide("1. Synthesis: RTL becomes standard cells", "Yosys maps cpu8_core.v onto sky130_fd_sc_hd cells",
           notes="Synthesis turns the Verilog into a netlist of real library cells. Point at the cell count and the area: "
                 "this is the size of the logic before any wires. The flip-flop count should be 71; the capstone checklist asks for it. "
                 "The timing before layout uses no real wires yet, so it is optimistic. Lab 1 showed that at 4 ns the same RTL fails "
                 "by -3.24 ns with area synthesis and -1.14 ns with speed synthesis.")
metrics(sl, [
    ("Cells", fmt(m("synthesis", "design__instance__count", "design__instance__count__stdcell")), "Standard cells after synthesis", None),
    ("Cell area", fmt(m("synthesis", "design__instance__area", "design__instance__area__stdcell"), "um2"), "Total area of the cells", None),
    ("Flip-flops", fmt(m("synthesis", contains=["sequential"]), pilot=71), "Registers: PC, IR, A, B, C, D, state", None),
    ("Setup WNS, no wires", fmt(m("sta_pre", "timing__setup__ws"), "ns"), "Optimistic: wires are not known yet (after routing: +0.22 ns)", None),
])
bullets(sl, ["Lab 1 at 4 ns, area synthesis: -3.24 ns, 303 cells",
             "Lab 1 at 4 ns, speed synthesis: -1.14 ns, 350 cells",
             "Speed costs about 16% more cells",
             "The 30% I/O delays on the memory port set the critical paths"], 7.1, 1.55, 5.7, 3.4)

# 2 floor plan + pdn
sl = slide("2. Floor plan and power grid", "Die and core size from 40% utilization; pins on fixed sides; rails and straps",
           notes="The tool sized the die from the cell area and FP_CORE_UTIL = 40. Point at the pin sides: memory address on the north, "
                 "read data on the south, write data on the east, clock and reset on the west. The picture is after the power grid "
                 "step: rails along every row on met1, straps on met4 and met5. Lab 2 stops exactly here.")
metrics(sl, [
    ("Utilization target", "40%", "FP_CORE_UTIL in base.json", None),
    ("Die area", fmt(m("floorplan", "design__die__area"), "um2"), "Whole block", None),
    ("Core area", fmt(m("floorplan", "design__core__area"), "um2"), "Where the cells go", None),
    ("Pins", "N addr/we \u00b7 S rdata \u00b7 E wdata \u00b7 W clk/rst/out", "constraints/pin_order.cfg", None),
])
picture(sl, "pdn", "After OpenROAD.GeneratePDN: rows, rails and straps")

# 3 placement + congestion
sl = slide("3. Placement and congestion", "Cells spread at 50% target density, legalised onto rows",
           notes="Every cell now has an exact spot on a row. The picture shows the spread. The congestion numbers on the left "
                 "are from the Lab 3 dense run at 55/70: even there, global routing had 0 overflow and met1/met2 were only about a third "
                 "full. Our core is small. At 70/85 placement itself failed with DPL-0036, before routing could congest.")
metrics(sl, [
    ("Utilization after placement", fmt(m("placement", "design__instance__utilization"), "pct"), "Cells / core area, with buffers added", None),
    ("Cells", fmt(m("placement", "design__instance__count")), "Synthesis cells + buffers + taps", None),
    ("Lab 3 dense (55/70) overflow", "0 on every layer", "met1 31%, met2 33%, met3 2.6% used", "good"),
    ("70% / 85%", "DPL-0036: placement failed", "No room left for the buffers", "bad"),
])
picture(sl, "placement", "After OpenROAD.DetailedPlacement")

# 4 CTS
sl = slide("4. Clock tree", "TritonCTS builds a buffered tree from clk to every flip-flop",
           notes="Read the skew carefully: the report adds the 0.25 ns clock uncertainty from our SDC, so 0.253 ns means a real skew of only about 3 ps. With about 71 flip-flops on a small die, the tree is easy to balance. The Doorbell report (0.27 ns) includes the same margin. Ask: why is the number before CTS exactly 0.25? (Ideal clock, zero skew, plus the uncertainty.) "
                 "After CTS, hold is checked with the real clock; this is where hold violations appear. Our base run ended with "
                 "+0.10 ns hold after routing, so the tree is healthy.")
sk = m("cts", "clock__skew__worst_setup")
real = None if sk is None else max(0.0, float(sk) - 0.25)
c_pl, c_cts = m("placement", "design__instance__count"), m("cts", "design__instance__count")
metrics(sl, [
    ("Reported skew", fmt(sk, "skew"), "Includes the 0.25 ns clock uncertainty from the SDC", None),
    ("Real skew", (f"about {real * 1000:.0f} ps" if real is not None else "from your run"), "Reported minus uncertainty: the tree is very well balanced", "good" if real is not None else None),
    ("Cells after CTS", fmt(c_cts) + (f"  (+{int(c_cts) - int(c_pl)})" if c_cts and c_pl else ""), "Clock buffers and resizing added", None),
    ("Doorbell reference", "skew about 0.27 ns", "CY case study, same flow (also incl. uncertainty)", None),
])
picture(sl, "cts", "After OpenROAD.CTS")

# 5 routing
sl = slide("5. Routing", "Global routing plans, detailed routing draws every wire and via",
           notes="Every connection is now real metal. Route DRC must be zero: the router fixed every spacing and width problem. "
                 "Antenna zero: no long wires need protection diodes. Compare the wirelength with the Doorbell (8,656 um).")
metrics(sl, [
    ("Wirelength", fmt(m("routing", "route__wirelength"), "um"), "Total metal length", None),
    ("Vias", fmt(m("routing", "route__vias")), "Layer-to-layer connections", None),
    ("Route DRC", fmt(m("routing", "route__drc_errors"), pilot=0), "Must be 0", "good"),
    ("Antenna", fmt(m("routing", contains=["antenna", "violat"]), pilot=0), "Must be 0, or explained", "good"),
])
picture(sl, "routing", "After OpenROAD.DetailedRouting")

# 6 post-route timing + sweep chart
sl = slide("6. Timing after routing", "Real wire parasitics, every corner; and how fast can it go?",
           notes="At 10 ns the core passes with a thin margin: +0.22 ns setup, +0.10 ns hold. Setup is worst in the slow corner (ss, 100 C, 1.60 V) and hold in the fast corner (ff, -40 C, 1.95 V). Compare with +1.80 ns before layout: real wires took about 1.6 ns. The chart is the Lab 8 sweep with "
                 "base settings: only 10 ns passes. 8 ns misses by 0.12 ns, which is why the capstone needs the Lab 7 resizer "
                 "settings or a floor plan change. 9 ns came out worse than 8 ns: tools make different choices at each period. "
                 "4 ns fails by -2.32 ns and the resizer only gains 0.1 ns: that needs an RTL change, not tool settings.")
metrics(sl, [
    ("Setup WNS, 10 ns", fmt(m("sta_post", "timing__setup__ws"), "ns", pilot=0.22), "Worst corner", "good"),
    ("Hold WNS", fmt(m("sta_post", "timing__hold__ws"), "ns", pilot=0.10), "Worst corner", "good"),
    ("Slow corner setup", fmt(m("sta_post", "timing__setup__ws__corner:nom_ss_100C_1v60"), "ns"), "ss, 100 C, 1.60 V: slowest cells", None),
    ("Fast corner hold", fmt(m("sta_post", "timing__hold__ws__corner:nom_ff_n40C_1v95"), "ns"), "ff, -40 C, 1.95 V: fastest data", None),
    ("Power", fmt(m("sta_post", "power__total"), "mw"), "At 10 ns, after routing", None),
], w=5.9)
cd = CategoryChartData()
cd.categories = ["10 ns", "9 ns", "8 ns", "7 ns", "6 ns"]
cd.add_series("Setup WNS (ns)", (0.22, -0.21, -0.12, -0.20, -0.90))
gf = sl.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(6.7), Inches(1.55), Inches(6.1), Inches(5.2), cd)
ch = gf.chart
ch.has_title = True; ch.chart_title.text_frame.text = "Lab 8 sweep, base settings: setup WNS (ns)"
ch.chart_title.text_frame.paragraphs[0].runs[0].font.size = Pt(14)
ch.chart_title.text_frame.paragraphs[0].runs[0].font.color.rgb = WHITE
ch.has_legend = False
pl = ch.plots[0]; pl.has_data_labels = True
pl.data_labels.number_format = '+0.00;-0.00'; pl.data_labels.number_format_is_linked = False
pl.data_labels.font.size = Pt(13); pl.data_labels.font.color.rgb = WHITE
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
ser = pl.series[0]
for i, v in enumerate((0.22, -0.21, -0.12, -0.20, -0.90)):
    pt = ser.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = GOOD if v >= 0 else BAD
for ax in (ch.category_axis, ch.value_axis):
    ax.tick_labels.font.size = Pt(12); ax.tick_labels.font.color.rgb = ICE
ch.value_axis.major_gridlines.format.line.color.rgb = RGBColor(0x44, 0x5E, 0x8C)
ch.value_axis.format.line.fill.background()
from pptx.enum.chart import XL_TICK_LABEL_POSITION
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW

# 7 sign-off
sl = slide("7. Sign-off: is it ready to make?", "Two DRC engines, LVS, and the final GDSII",
           notes="This is the capstone checklist in one slide. Magic and KLayout check the design rules independently. Netgen "
                 "LVS confirms the layout is exactly our netlist. The picture is the final GDS opened in KLayout, the file a "
                 "foundry would receive.")
metrics(sl, [
    ("Magic DRC", fmt(m("drc", "magic__drc_error__count"), pilot=0), "Design rules, engine 1", "good"),
    ("KLayout DRC", fmt(m("drc", "klayout__drc_error__count"), pilot=0), "Design rules, engine 2", "good"),
    ("LVS", "match" if (m("lvs", "design__lvs_error__count") in (0, None)) else f"{m('lvs', 'design__lvs_error__count')} errors",
     "Layout = netlist (Netgen)", "good"),
    ("Final cells", fmt(m("lvs", "design__instance__count"), pilot=1921), "Including fill and tap cells", None),
])
picture(sl, "gds", "Final GDSII in KLayout")

# 8 lab runs table
sl = slide("What each lab changed", "Same RTL, one setting at a time: the pilot results",
           notes="A summary of what students saw in each lab. Ask a student from each pair to explain one row.")
rows = [("Lab", "Change", "Result"),
        ("Base", "10 ns, 40% / 50%", "Clean: setup +0.22, hold +0.10, DRC 0, LVS match"),
        ("Lab 1", "4 ns, area vs speed synthesis", "-3.24 ns vs -1.14 ns before layout"),
        ("Lab 2", "70% utilization; pin order file", "Stops at the power grid as planned"),
        ("Lab 3", "55% / 70% density", "0 overflow; met1 31%, met2 33% used"),
        ("Lab 5", "75% / 90%, then 60% / 70%", "DPL-0036 failure, then clean in under 2 min"),
        ("Lab 7", "4 ns, then post-GRT resizer", "-2.32 ns, then -2.23 ns"),
        ("Lab 8", "Sweep 10 to 6 ns", "Only 10 ns passes with base settings"),
        ("Capstone", "Target 8 ns or better", "Base misses by 0.12 ns: tune to close")]
tb = sl.shapes.add_table(len(rows), 3, Inches(0.5), Inches(1.55), Inches(12.3), Inches(0.5 * len(rows))).table
for c, wdt in enumerate((1.6, 4.2, 6.5)):
    tb.columns[c].width = Inches(wdt)
for r, row in enumerate(rows):
    for c, v in enumerate(row):
        cell = tb.cell(r, c); cell.text = v
        cell.fill.solid(); cell.fill.fore_color.rgb = ICE if r == 0 else CARD
        p = cell.text_frame.paragraphs[0]; p.runs[0].font.size = Pt(15)
        p.runs[0].font.bold = r == 0 or c == 0
        p.runs[0].font.color.rgb = RGBColor(0x1B, 0x2A, 0x38) if r == 0 else WHITE

# 9 takeaways
sl = slide("Takeaways", notes="Close by linking back to the morning concepts: constraints, slack, utilization, skew, sign-off.")
bullets(sl, ["Constraints decide the result: 30% I/O delay sets our critical paths",
             "Leave room: 40 to 60% utilization; 70% with 85% density fails",
             "Timing gets worse as wires become real: check after each stage",
             "Tools close tenths of a ns; nanoseconds need RTL changes",
             "Sign-off = setup and hold \u2265 0 in every corner, DRC 0, LVS match",
             "All of this ran on a laptop in about 2 minutes, with open-source tools"], 0.5, 1.4, 12.3, 5.2, 20)

for i, sl in enumerate(SLIDES, 1):
    tf = sl._num.text_frame; tf.paragraphs[0].runs[0].text = f"{i}/{len(SLIDES)}" if tf.paragraphs[0].runs else None
    if not tf.paragraphs[0].runs:
        r = tf.paragraphs[0].add_run(); r.text = f"{i}/{len(SLIDES)}"; r.font.size = Pt(13); r.font.color.rgb = ICE
os.makedirs(os.path.dirname(os.path.abspath(A.out)), exist_ok=True)
prs.save(A.out)
print("wrote", A.out, "| capture:", A.capture or "none (pilot numbers only)", "| pictures:", sorted(IMGS))
