# Capture stage-by-stage results of one LibreLane run, for the PD results deck.
# Run INSIDE the LibreLane container, from pd/labs/cpu8_pd/configs:
#     bash ../tools/capture_stages.sh <run-tag>           e.g. bash ../tools/capture_stages.sh l5_base
# or directly:
#     klayout -b -r capture_stages.py -rd run=runs/p_base -rd out=stage_capture -rd pdk=<.../sky130A>
# Writes <out>/stage_metrics.json (all metrics at the end of each stage) and <out>/*.png (layout pictures).
import glob, json, os, sys
try:
    import pya
    db = lay = pya
except ImportError:                       # standalone python "klayout" module (testing)
    import klayout.db as db, klayout.lay as lay

run = globals().get("run") or "runs/p_base"
out = globals().get("out") or "stage_capture"
pdk = globals().get("pdk") or ""
os.makedirs(out, exist_ok=True)

STAGES = [  # (key, title, step-folder suffix candidates, take a picture?)
    ("synthesis", "Synthesis", ["yosys-synthesis"], False),
    ("sta_pre", "Timing before layout", ["openroad-staprepnr"], False),
    ("floorplan", "Floor plan", ["openroad-floorplan"], True),
    ("pdn", "Power grid", ["openroad-generatepdn"], True),
    ("placement", "Placement", ["openroad-detailedplacement"], True),
    ("cts", "Clock tree", ["openroad-cts"], True),
    ("grt", "Global routing", ["openroad-globalrouting"], False),
    ("routing", "Detailed routing", ["openroad-detailedrouting"], True),
    ("sta_post", "Timing after routing", ["openroad-stapostpnr"], False),
    ("drc", "DRC", ["klayout-drc", "magic-drc"], False),
    ("lvs", "LVS", ["netgen-lvs"], False),
]


def step_dir(suffixes):
    dirs = sorted(d for d in glob.glob(os.path.join(run, "*-*")) if os.path.isdir(d))
    for suf in suffixes:
        hit = [d for d in dirs if d.split("/")[-1].split("-", 1)[-1].startswith(suf)]
        if hit:
            return hit[-1]   # last one if the step ran more than once
    return None


def state(d):
    p = os.path.join(d, "state_out.json") if d else ""
    if not os.path.isfile(p):
        return {}
    with open(p) as f:
        return json.load(f)


def find_file(st, d, kind):
    """kind: def or gds. From state_out.json, else from the step folder."""
    v = st.get(kind)
    if isinstance(v, dict):
        v = next(iter(v.values()), None)
    if isinstance(v, str) and os.path.isfile(v):
        return v
    if isinstance(v, str) and os.path.isfile(os.path.join(run, v)):
        return os.path.join(run, v)
    hits = glob.glob(os.path.join(d or "", "*." + kind))
    return hits[0] if hits else None


def lefs():
    if not pdk:
        return []
    t = glob.glob(os.path.join(pdk, "libs.ref/sky130_fd_sc_hd/techlef/*nom*.tlef"))
    c = glob.glob(os.path.join(pdk, "libs.ref/sky130_fd_sc_hd/lef/sky130_fd_sc_hd.lef"))
    return t[:1] + c[:1]


def render(path, png, is_def):
    lv = lay.LayoutView()
    if is_def:
        opt = db.LoadLayoutOptions()
        cfg = opt.lefdef_config
        cfg.lef_files = lefs()
        cfg.read_lef_with_def = True
        lv.load_layout(path, opt, True)
    else:
        lv.load_layout(path, True)
        lyp = glob.glob(os.path.join(pdk, "libs.tech/klayout/tech/*.lyp")) if pdk else []
        if lyp:
            try:
                lv.load_layer_props(lyp[0])
            except Exception:
                pass
    it = lv.begin_layers()
    while not it.at_end():                 # die/core outlines as frames only, so the cells stay visible
        lp = it.current().dup()
        if "OUTLINE" in (lp.source or "").upper() or "235/" in (lp.source or ""):
            lp.dither_pattern = 1
            lv.set_layer_properties(it, lp)
        it.next()
    lv.max_hier()
    lv.zoom_fit()
    lv.save_image(png, 1600, 1600)


result = {"run": run, "stages": {}, "images": {}, "notes": []}
for key, title, sufs, pic in STAGES:
    d = step_dir(sufs)
    st = state(d)
    result["stages"][key] = {"title": title, "step": os.path.basename(d) if d else None,
                             "metrics": st.get("metrics", {})}
    if pic and d:
        f = find_file(st, d, "def")
        if f:
            png = os.path.join(out, f"{key}.png")
            try:
                render(f, png, True)
                result["images"][key] = os.path.basename(png)
            except Exception as e:
                result["notes"].append(f"{key}: picture failed: {e}")
        else:
            result["notes"].append(f"{key}: no DEF found in {d}")

# final GDS
g = glob.glob(os.path.join(run, "final/gds/*.gds"))
if g:
    try:
        render(g[0], os.path.join(out, "gds.png"), False)
        result["images"]["gds"] = "gds.png"
    except Exception as e:
        result["notes"].append(f"gds: picture failed: {e}")
fm = glob.glob(os.path.join(run, "final/metrics.json"))
if fm:
    with open(fm[0]) as f:
        result["final_metrics"] = json.load(f)

with open(os.path.join(out, "stage_metrics.json"), "w") as f:
    json.dump(result, f, indent=1)
# results table for the lab sheet
ROWS = [("synthesis", "design__instance__count", "Cells after synthesis", "{:.0f}"),
        ("synthesis", "design__instance__area", "Cell area (um2)", "{:,.0f}"),
        ("sta_pre", "timing__setup__ws", "Setup WNS before layout (ns)", "{:+.2f}"),
        ("floorplan", "design__die__area", "Die area (um2)", "{:,.0f}"),
        ("floorplan", "design__core__area", "Core area (um2)", "{:,.0f}"),
        ("placement", "design__instance__utilization", "Utilization after placement", "{:.0%}"),
        ("placement", "design__instance__count", "Cells after placement", "{:.0f}"),
        ("cts", "clock__skew__worst_setup", "Clock skew, reported (ns, incl. uncertainty)", "{:.3f}"),
        ("cts", "design__instance__count", "Cells after CTS", "{:.0f}"),
        ("routing", "route__wirelength", "Wirelength (um)", "{:,.0f}"),
        ("routing", "route__vias", "Vias", "{:,.0f}"),
        ("routing", "route__drc_errors", "Routing DRC errors", "{:.0f}"),
        ("sta_post", "timing__setup__ws", "Setup WNS after routing, worst corner (ns)", "{:+.2f}"),
        ("sta_post", "timing__hold__ws", "Hold WNS after routing, worst corner (ns)", "{:+.2f}"),
        ("sta_post", "power__total", "Total power (mW)", "{:.3f}"),
        ("drc", "magic__drc_error__count", "Magic DRC errors", "{:.0f}"),
        ("drc", "klayout__drc_error__count", "KLayout DRC errors", "{:.0f}"),
        ("lvs", "design__lvs_error__count", "LVS errors (0 = match)", "{:.0f}")]
lines = ["Stage results for " + run, ""]
for st, k, label, f_ in ROWS:
    v = result["stages"].get(st, {}).get("metrics", {}).get(k)
    if k == "power__total" and v is not None:
        v = float(v) * 1000
    try:
        txt = f_.format(float(v)) if v is not None else "-"
    except (TypeError, ValueError):
        txt = str(v)
    lines.append(f"{label:<46} {txt}")
with open(os.path.join(out, "results.txt"), "w") as f:
    f.write("\n".join(lines) + "\n")
print("\n".join(lines)); print()
print("stages:", {k: v["step"] for k, v in result["stages"].items()})
print("images:", sorted(result["images"]))
for n in result["notes"]:
    print("NOTE", n)
print("written:", out)
