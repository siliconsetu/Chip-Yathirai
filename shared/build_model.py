#!/usr/bin/env python3
"""Chip Yathirai schedule: single source (model.json) and A3 timetable builder.

  python3 build_model.py --from-decks CY.pptx FE.pptx PD.pptx   # rebuild model.json from the anchor decks
  python3 build_model.py --check                                # validate model.json (slot lengths, IDs)
  python3 build_model.py [--out DIR]                            # build the three A3 PDFs from model.json

--from-decks needs python-pptx; the PDF build needs reportlab.
Edit model.json directly for small changes, or edit the decks and re-extract.
"""
import argparse, json, os, re, sys
from collections import OrderedDict

HERE = os.path.dirname(os.path.abspath(__file__))
MODEL = os.path.join(HERE, "model.json")

BASE = {
  "programme": "Chip Yathirai at Mepco",
  "subtitle": "Spec to GDSII in four days. Silicon Setu, Ignytion IO, Bharath Semiconductor Society.",
  "students": {"CY": 112, "FE": 60, "PD": 52},
  "halls": {"CY": "Hall-CY", "FE": "Hall-FE", "PD": "Hall-PD"},
  "slots": [
    {"id": "S1", "start": "09:00", "end": "10:40"},
    {"id": "B1", "start": "10:40", "end": "11:00", "label": "Break"},
    {"id": "S2", "start": "11:00", "end": "12:40"},
    {"id": "L",  "start": "12:40", "end": "13:30", "label": "Lunch"},
    {"id": "S3", "start": "13:30", "end": "15:00"},
    {"id": "B2", "start": "15:00", "end": "15:20", "label": "Break"},
    {"id": "S4", "start": "15:20", "end": "17:00"},
    {"id": "FU", "start": "17:00", "end": "18:00", "label": "Follow-ups, questions, pending lab work and assignments"}],
  "days": [
    {"id": "D0", "label": "Day 0", "note": "Laptop install, about 16:30, 60 min"},
    {"id": "D1", "label": "Day 1", "note": "Common, Hall-CY"},
    {"id": "D2", "label": "Day 2", "note": "S1 common, split at 10:40"},
    {"id": "D3", "label": "Day 3", "note": "FE and PD in parallel"},
    {"id": "D4", "label": "Day 4", "note": "PD self-paced; joint close"}],
  "people": "Mentors: Mano (CY, Front End, main contact); Bharath (PD, Day 2 from 11:00 to the end of Day 3); Amudhan (partner contact, takes sessions whenever available). Volunteers: Ilavenil (all four days), Saranya (Days 1 to 2), Balaji (Days 3 to 4). Tech POC: Day 0 installation. Laptops only; 1 licence seat per 4 students.",
}

def mins(t):
    h, m = t.split(":"); return int(h) * 60 + int(m)

# ---------------------------------------------------------------- extract from decks
def extract(paths):
    from pptx import Presentation
    model = json.loads(json.dumps(BASE))
    slot_by_start = {s["start"]: s["id"] for s in model["slots"] if "label" not in s}
    sessions = []
    for path in paths:
        p = Presentation(path)
        for i, s in enumerate(p.slides, 1):
            tf = {sh.name: sh.text_frame for sh in s.shapes if sh.has_text_frame}
            if "Text 1" not in tf or "Text 2" not in tf or "Lead:" not in tf["Text 1"].text: continue
            segs = []
            for para in tf["Text 2"].paragraphs:
                m = re.match(r"\s*(\d+) min\s+(\w+):\s*(.*)", para.text)
                if m: segs.append({"min": int(m.group(1)), "type": m.group(2), "text": m.group(3).strip()})
            if not segs: continue
            title = tf["Text 0"].text
            dm = re.match(r"Day (\d)\s*·\s*(.*)", title)
            day, name = "D" + dm.group(1), dm.group(2).strip()
            sub = tf["Text 1"].text
            lead = sub.split("Lead:", 1)[1].strip()
            tm = re.match(r"\s*(\d\d:\d\d) to (\d\d:\d\d)", sub)
            if day == "D0":
                slot, start, end = "D0", "16:30", "17:30"
            else:
                if not tm or tm.group(1) not in slot_by_start:
                    sys.exit(f"{os.path.basename(path)} slide {i}: time '{sub}' does not match a slot")
                slot, start, end = slot_by_start[tm.group(1)], tm.group(1), tm.group(2)
            sup = tf["Text 3"].text.replace("Support:", "").strip() if "Text 3" in tf else ""
            base = os.path.basename(path).upper()
            stream = "FE" if "_FE_" in base else "PD" if "_PD_" in base else "CY"
            acts = []
            for sg in segs:
                for grp in re.findall(r"\(([A-Z]{2,5}-[A-Z0-9, \-]+)\)", sg["text"]):
                    acts += [a.strip() for a in grp.split(",")]
            sessions.append(OrderedDict([("day", day), ("slot", slot), ("start", start), ("end", end),
                ("stream", stream), ("hall", model["halls"][stream]), ("title", name),
                ("lead", lead), ("support", sup), ("segments", segs), ("activities", acts),
                ("source", f"{os.path.basename(path)} slide {i}")]))
    # a CY session in a slot replaces the same-slot copy in FE/PD decks (Day 2 S1 is common)
    cy = {(x["day"], x["slot"]) for x in sessions if x["stream"] == "CY"}
    sessions = [x for x in sessions if x["stream"] == "CY" or (x["day"], x["slot"]) not in cy]
    order = {d["id"]: k for k, d in enumerate(model["days"])}
    sorder = {s["id"]: k for k, s in enumerate(model["slots"])}; sorder["D0"] = -1
    sessions.sort(key=lambda x: (order[x["day"]], sorder[x["slot"]], x["stream"]))
    model["sessions"] = sessions
    return model

# ---------------------------------------------------------------- check
def check(model):
    errs = []
    slots = {s["id"]: s for s in model["slots"]}
    seen = {}
    for x in model["sessions"]:
        total = sum(sg["min"] for sg in x["segments"])
        length = 60 if x["slot"] == "D0" else mins(slots[x["slot"]]["end"]) - mins(slots[x["slot"]]["start"])
        if total != length:
            errs.append(f'{x["day"]} {x["slot"]} {x["stream"]} "{x["title"]}": segments {total} min, slot {length} min')
        key = (x["day"], x["slot"], x["stream"])
        if key in seen: errs.append(f"duplicate session {key}")
        seen[key] = 1
    acts = [a for x in model["sessions"] for a in x["activities"]]
    for a in sorted({a for a in acts if acts.count(a) > 1 and not a.startswith("JOINT-")}):
        errs.append(f"activity {a} appears in more than one session")
    return errs

def share(model, streams):
    t = {}
    for x in model["sessions"]:
        if x["stream"] in streams:
            for sg in x["segments"]:
                k = {"Concept": "Theory", "Demo": "Theory"}.get(sg["type"], sg["type"])
                t[k] = t.get(k, 0) + sg["min"]
    return t

# ---------------------------------------------------------------- PDF
COL = {"CY": "#dbe7f6", "FE": "#fde6c4", "PD": "#d6efd8", "PDSELF": "#e7e0f3", "JOINT": "#f7d9df"}
EDGE = {"CY": "#2f5597", "FE": "#b45f06", "PD": "#38761d", "PDSELF": "#674ea7", "JOINT": "#a61c4b"}

def kind(x):
    if x["stream"] == "PD" and x["day"] == "D4" and "Close" not in x["title"]: return "PDSELF"
    if "Close" in x["title"] and x["day"] == "D4": return "JOINT"
    return x["stream"]

def build_pdf(model, streams, path, heading):
    from reportlab.lib.pagesizes import A3, landscape
    from reportlab.pdfgen import canvas
    from reportlab.lib.colors import HexColor, white, black
    from reportlab.platypus import Paragraph
    from reportlab.lib.styles import ParagraphStyle
    W, H = landscape(A3)
    c = canvas.Canvas(path, pagesize=(W, H))
    c.setTitle(heading)
    M = 28
    sess = [x for x in model["sessions"] if x["stream"] in streams]
    days = model["days"]
    # columns per day = max parallel sessions in any slot
    ncol = {}
    for d in days:
        per = {}
        for x in sess:
            if x["day"] == d["id"]: per[x["slot"]] = per.get(x["slot"], 0) + 1
        ncol[d["id"]] = max(per.values()) if per else 1
    labw = 62
    unit = (W - 2 * M - labw) / sum(ncol.values())
    # rows
    top = H - M - 70
    rows = []
    for s in model["slots"]:
        h = 16 if s["id"] in ("B1", "B2") else 20 if s["id"] == "L" else 30 if s["id"] == "FU" else None
        rows.append([s, h])
    bottom = M + 64
    free = top - 26 - bottom - sum(h for _, h in rows if h)
    nsess = sum(1 for _, h in rows if h is None)
    for r in rows:
        if r[1] is None: r[1] = free / nsess
    # title
    logo = os.path.join(HERE, "logos_strip.png")   # Silicon Setu, Ignytion IO, Bharath Semiconductor Society
    if os.path.exists(logo):
        lw = 300; lh = lw * 200 / 1408
        c.drawImage(logo, W - M - lw, H - M - lh, width=lw, height=lh, preserveAspectRatio=True, mask="auto")
    c.setFillColor(HexColor("#1f2d4d")); c.setFont("Helvetica-Bold", 20)
    c.drawString(M, H - M - 18, heading)
    c.setFont("Helvetica", 10); c.setFillColor(black)
    t = share(model, streams); tot = sum(t.values()) or 1
    mix = " · ".join(f"{k} {round(100 * v / tot)}%" for k, v in sorted(t.items(), key=lambda kv: -kv[1]))
    c.drawString(M, H - M - 34, model["subtitle"])
    c.drawString(M, H - M - 47, "Daily slots: S1 09:00–10:40, S2 11:00–12:40, S3 13:30–15:00, S4 15:20–17:00, follow-ups 17:00–18:00.")
    c.drawString(M, H - M - 60, f"Time mix for the sessions shown: {mix}.")
    # day headers
    x0 = M + labw; xs = {}
    for d in days:
        w = unit * ncol[d["id"]]; xs[d["id"]] = (x0, w)
        c.setFillColor(HexColor("#1f2d4d")); c.rect(x0 + 1, top - 24, w - 2, 24, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("Helvetica-Bold", 11)
        c.drawCentredString(x0 + w / 2, top - 11, d["label"]); c.setFont("Helvetica", 7.5)
        c.drawCentredString(x0 + w / 2, top - 20, d["note"])
        x0 += w
    st = ParagraphStyle("c", fontName="Helvetica", fontSize=8.8, leading=10.8)
    sts = ParagraphStyle("s", fontName="Helvetica", fontSize=7.6, leading=9.2)
    stb = ParagraphStyle("b", parent=st, fontName="Helvetica-Bold", fontSize=10.2, leading=12)
    def cell(x, y, w, h, s):
        k = kind(s)
        c.setFillColor(HexColor(COL[k])); c.setStrokeColor(HexColor(EDGE[k])); c.setLineWidth(0.8)
        c.roundRect(x + 2, y + 2, w - 4, h - 4, 4, fill=1, stroke=1)
        summ = " · ".join(f'{sg["type"]} {sg["min"]}' for sg in s["segments"])
        parts = [Paragraph(s["title"], stb), Paragraph(summ, st)]
        if s["slot"] == "D0":
            parts.insert(1, Paragraph("<b>About 16:30–17:30, 60 min target</b>", sts))
        lead = f'<b>Lead:</b> {s["lead"]}' + (f'  <b>Support:</b> {s["support"]}' if s["support"] else "")
        parts.append(Paragraph(lead, st))
        if s["stream"] != "CY" or len(streams) > 1:
            parts.append(Paragraph(f'<font color="{EDGE[k]}">{s["hall"]}</font>' + (f'   <b>{"  ".join(s["activities"])}</b>' if s["activities"] else ""), st))
        elif s["activities"]:
            parts.append(Paragraph("<b>" + "  ".join(s["activities"]) + "</b>", st))
        yy = y + h - 6
        for p in parts:
            _, ph = p.wrap(w - 14, h); yy -= ph + 1.5
            if yy < y + 3: break
            p.drawOn(c, x + 7, yy)
    y = top - 26
    for s, h in rows:
        y -= h
        c.setFillColor(HexColor("#1f2d4d")); c.setFont("Helvetica-Bold", 8.5)
        lab = s["id"] if s["id"].startswith("S") else ("Follow-up" if s["id"] == "FU" else s.get("label", ""))
        if h < 25:
            c.setFont("Helvetica", 7.5); c.drawString(M, y + h / 2 - 3, f'{s["start"]}–{s["end"]}')
        else:
            c.drawString(M, y + h - 12, lab); c.setFont("Helvetica", 7.5)
            c.drawString(M, y + h - 22, f'{s["start"]}–{s["end"]}')
        if "label" in s:
            c.setFillColor(HexColor("#f1f1f1")); c.rect(M + labw + 1, y + 1, W - 2 * M - labw - 2, h - 2, fill=1, stroke=0)
            c.setFillColor(HexColor("#555555")); c.setFont("Helvetica-Oblique", 8)
            c.drawCentredString(M + labw + (W - 2 * M - labw) / 2, y + h / 2 - 3, f'{s["label"]}  {s["start"]}–{s["end"]}' if h < 25 else s["label"])
            continue
        for d in days:
            dx, dw = xs[d["id"]]
            here = [x for x in sess if x["day"] == d["id"] and x["slot"] == s["id"]]
            if d["id"] == "D0" and s["id"] == "S4":
                here = [x for x in sess if x["slot"] == "D0"]
            if not here: continue
            here.sort(key=lambda x: ["CY", "FE", "PD"].index(x["stream"]))
            if len(here) == 1:
                cell(dx, y, dw, h, here[0])
            else:
                for k, x in enumerate(here):
                    cell(dx + k * dw / len(here), y, dw / len(here), h, x)
    # legend and people
    ly = bottom - 18; lx = M
    names = {"CY": "Common (CY)", "FE": "Front End", "PD": "Physical Design", "PDSELF": "PD self-paced (Day 4)", "JOINT": "Close, both tracks"}
    show = ["CY"] + [k for k in ("FE", "PD", "PDSELF") if k[:2] in streams] + ["JOINT"]
    c.setFont("Helvetica", 8.5)
    for k in show:
        c.setFillColor(HexColor(COL[k])); c.setStrokeColor(HexColor(EDGE[k])); c.roundRect(lx, ly, 14, 10, 2, fill=1, stroke=1)
        c.setFillColor(black); c.drawString(lx + 18, ly + 2, names[k]); lx += 30 + c.stringWidth(names[k], "Helvetica", 8.5)
    c.drawString(lx + 10, ly + 2, "Activity IDs (CY-G1, FE-Q1 ...) run on the offline activity hub.")
    p = Paragraph(model["people"] + f'  Students: {model["students"]["CY"]} in common sessions; FE about {model["students"]["FE"]}, PD about {model["students"]["PD"]}.', ParagraphStyle("f", fontName="Helvetica", fontSize=8, leading=10))
    _, ph = p.wrap(W - 2 * M, 60); p.drawOn(c, M, ly - 6 - ph)
    c.showPage(); c.save()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-decks", nargs=3, metavar=("CY", "FE", "PD"))
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--out", default=HERE)
    a = ap.parse_args()
    if a.from_decks:
        m = extract(a.from_decks)
        with open(MODEL, "w") as f: json.dump(m, f, indent=1, ensure_ascii=False)
        print(f"model.json: {len(m['sessions'])} sessions")
    m = json.load(open(MODEL))
    errs = check(m)
    for e in errs: print("ERROR:", e)
    if a.check or a.from_decks:
        print("OK" if not errs else f"{len(errs)} problem(s)"); return 1 if errs else 0
    if errs: return 1
    os.makedirs(a.out, exist_ok=True)
    for streams, name, head in [({"CY", "FE", "PD"}, "A3_Timetable_Chip_Yathirai.pdf", "Chip Yathirai at Mepco: four-day timetable (all tracks)"),
                                ({"CY", "FE"}, "A3_Timetable_FE.pdf", "Chip Yathirai: Front End track timetable (common days plus FE)"),
                                ({"CY", "PD"}, "A3_Timetable_PD.pdf", "Chip Yathirai: Physical Design track timetable (common days plus PD)")]:
        build_pdf(m, streams, os.path.join(a.out, name), head); print("wrote", name)
    return 0

if __name__ == "__main__":
    sys.exit(main())
