"""Build the student version of an anchor deck.
usage: python3 -I make_student.py <KEY CY|CYV|FE|PD> <in.pptx> <out.pptx>
"""
import sys, re, copy, math
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from content import LAB, DEMO, ACT_OPEN, GH, GHB

KEY, SRC, DST = sys.argv[1:4]
prs = Presentation(SRC)
EMU = 914400
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CODE = RGBColor(0xFF, 0xE7, 0xA3)
PATHC = RGBColor(0xBF, 0xE3, 0xFF)
STREAM = {"CY": "CY", "CYV": "CY", "FE": "FE", "PD": "PD"}[KEY]

PATH_RE = re.compile(r'((?:cy|fe|pd|crucible|casestudies|shared)/[\w./<>*-]*[\w/>*-])')

def txt(sh):
    return sh.text_frame.text if sh.has_text_frame else ''

def inch(v): return v / EMU

def delete_shape(sh):
    el = sh._element; el.getparent().remove(el)

def clear_notes(slide):
    if slide.has_notes_slide:
        slide.notes_slide.notes_text_frame.text = ''

def set_lines(sh, lines, size=None):
    """Replace a text box's text, keeping the first run's formatting."""
    tf = sh.text_frame
    p0 = tf.paragraphs[0]
    r0 = p0.runs[0]._r if p0.runs else None
    pPr = p0._p.find(qn('a:pPr'))
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    for r in list(p0._p):
        if r.tag in (qn('a:r'), qn('a:br'), qn('a:fld')):
            p0._p.remove(r)
    for i, line in enumerate(lines):
        p = p0 if i == 0 else tf.add_paragraph()
        if i > 0 and pPr is not None:
            old = p._p.find(qn('a:pPr'))
            if old is not None: p._p.remove(old)
            p._p.insert(0, copy.deepcopy(pPr))
        if r0 is not None:
            r = copy.deepcopy(r0); r.find(qn('a:t')).text = line
            end = p._p.find(qn('a:endParaRPr'))
            if end is not None: end.addprevious(r)
            else: p._p.append(r)
        else:
            p.add_run().text = line
        if size:
            for r in p.runs: r.font.size = Pt(size)

def add_runs(p, line, size, color=WHITE):
    """One paragraph: commands in a code font, repo paths highlighted, guide files linked."""
    if line.startswith('$ '):
        m = re.search(r'\s{2,}(\(.*\))\s*$', line)
        cmd, note = (line[:m.start()], m.group(1)) if m else (line, None)
        r = p.add_run(); r.text = cmd
        r.font.name = 'Consolas'; r.font.size = Pt(size - 1); r.font.color.rgb = CODE
        if note:
            r = p.add_run(); r.text = '   ' + note
            r.font.name = 'Calibri'; r.font.size = Pt(size - 2); r.font.italic = True; r.font.color.rgb = RGBColor(0xCA, 0xDC, 0xFC)
        return
    pos = 0
    for m in PATH_RE.finditer(line):
        if m.start() > pos:
            r = p.add_run(); r.text = line[pos:m.start()]
            r.font.name = 'Calibri'; r.font.size = Pt(size); r.font.color.rgb = color
        r = p.add_run(); r.text = m.group(1)
        r.font.name = 'Calibri'; r.font.size = Pt(size); r.font.color.rgb = PATHC; r.font.bold = True
        path = m.group(1)
        if re.search(r'\.(md|pptx|pdf)$', path) and '*' not in path and '<' not in path:
            r.hyperlink.address = GHB + path
        pos = m.end()
    if pos < len(line):
        r = p.add_run(); r.text = line[pos:]
        r.font.name = 'Calibri'; r.font.size = Pt(size); r.font.color.rgb = color

def est_lines(line, size, width_in):
    if line.startswith('$ '):
        m = re.search(r'\s{2,}(\(.*\))\s*$', line)
        cmd, note = (line[:m.start()], m.group(1)) if m else (line, '')
        w = len(cmd) * 0.61 * (size - 1) / 72.0 + (len(note) + 3) * 0.44 * (size - 2) / 72.0
    else:
        w = len(line) * 0.46 * size / 72.0
    return max(1, math.ceil(w / (width_in * 0.92)))

def textbox(slide, x, y, w, h, lines, size, wrap=True, after=2):
    tb = slide.shapes.add_textbox(Emu(int(x * EMU)), Emu(int(y * EMU)), Emu(int(w * EMU)), Emu(int(h * EMU)))
    tf = tb.text_frame; tf.word_wrap = wrap
    tf.margin_left = tf.margin_right = Emu(int(0.05 * EMU)); tf.margin_top = tf.margin_bottom = Emu(int(0.03 * EMU))
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(after)
        add_runs(p, line, size)
    return tb

def find_frame(slide):
    best = None
    for sh in slide.shapes:
        if sh.shape_type == 1 and not txt(sh).strip() and inch(sh.width) > 10 and inch(sh.height) > 4:
            best = sh
    return best

def is_label(sh):
    return abs(inch(sh.left) - 0.65) < 0.05 and abs(inch(sh.width) - 1.75) < 0.05 and txt(sh).strip()

def rebuild_panel(slide, rows, tag_text):
    frame = find_frame(slide)
    ftop, fbot = inch(frame.top), inch(frame.top + frame.height)
    tag = None; label_xml = None
    for sh in list(slide.shapes):
        if sh is frame: continue
        t = inch(sh.top)
        if t < ftop - 0.01 or inch(sh.top + sh.height) > fbot + 0.6: continue
        if t < ftop + 0.3 and txt(sh).strip():
            tag = sh; continue
        if inch(sh.top) > 6.85: continue  # footer
        if is_label(sh) and label_xml is None:
            label_xml = copy.deepcopy(sh._element)
        delete_shape(sh)
    if tag is not None:
        set_lines(tag, [tag_text])
    x_body, w_body = 2.6, 10.1
    y0, ymax, gap = 2.12, fbot - 0.1, 0.1
    for size in (22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12):
        heights = []
        for lab, lines in rows:
            n = sum(est_lines(l, size, w_body - 0.15) for l in lines)
            heights.append(max(0.5, n * size * 1.17 / 72 + 0.08 + 0.028 * len(lines)))
        if y0 + sum(heights) + gap * (len(rows) - 1) <= ymax:
            break
    y = y0
    for (lab, lines), h in zip(rows, heights):
        el = copy.deepcopy(label_xml)
        slide.shapes._spTree.append(el)
        lsh = slide.shapes[-1]
        lsh.top = Emu(int(y * EMU)); lsh.left = Emu(int(0.65 * EMU))
        set_lines(lsh, [lab])
        if len(lab) > 6:
            for p in lsh.text_frame.paragraphs:
                for r in p.runs: r.font.size = Pt(16 if len(lab) > 8 else 18)
        textbox(slide, x_body, y - 0.02, w_body, h, lines, size)
        y += h + gap
    return size

def slide_title(slide):
    for sh in slide.shapes:
        if sh.has_text_frame and inch(sh.top) < 0.3 and txt(sh).strip():
            return sh
    return None

# ---------------------------------------------------------------------------------------------
slides = list(prs.slides)
n_orig = len(slides)
to_delete = []
report = []

for idx, s in enumerate(slides, 1):
    clear_notes(s)
    shapes = list(s.shapes)
    texts = {sh.shape_id: txt(sh) for sh in shapes}
    # footer
    for sh in shapes:
        t = txt(sh)
        if t.strip() == f"Chip Yathirai · {STREAM}":
            set_lines(sh, [f"Chip Yathirai · {STREAM} · Student"])
    # subtitle "Run by"
    for sh in shapes:
        t = txt(sh)
        if 'Run by' in t and inch(sh.top) < 1.3:
            set_lines(sh, [re.sub(r'\s+·\s+Run by .*$', '', t)])
    # session overview "Support:" lines
    for sh in shapes:
        if txt(sh).startswith('Support:') and inch(sh.top) > 5.5:
            delete_shape(sh)
    key = (KEY, idx)
    tagsh = [sh for sh in s.shapes if txt(sh).strip().endswith('(placeholder)') or txt(sh).strip().endswith('(reference)')]
    if key in LAB:
        title, rows = LAB[key]
        t = slide_title(s)
        if t is not None: set_lines(t, [title])
        size = rebuild_panel(s, rows, 'LAB: your steps')
        report.append(f"{idx}: LAB rebuilt at {size} pt")
        continue
    if key in DEMO:
        tag0 = txt(tagsh[0]) if tagsh else ''
        size = rebuild_panel(s, DEMO[key], 'RECORDED DEMO: watch' if 'RECORDED' in tag0 else ('TOUR: watch' if 'TOUR' in tag0 else 'DEMO: watch'))
        report.append(f"{idx}: DEMO rebuilt at {size} pt")
        continue
    if tagsh:
        tag = tagsh[0]; tt = txt(tag).strip()
        if 'OPENER' in tt:
            to_delete.append(idx); report.append(f"{idx}: opener slide removed"); continue
        if key in ACT_OPEN:
            allsh = list(s.shapes)
            runlab = [sh for sh in allsh if is_label(sh) and txt(sh).strip() == 'RUN'][0]
            runlines = [l for l in txt(allsh[allsh.index(runlab) + 1]).split('\n') if l.strip()]
            runlines = [f"{i}. {l}" for i, l in enumerate(runlines, 1)]
            size = rebuild_panel(s, [('OPEN', ACT_OPEN[key]), ('HOW', runlines)], tt.replace(' (placeholder)', ''))
            report.append(f"{idx}: activity rebuilt at {size} pt"); continue
        if 'LAB' in tt or 'DEMO' in tt or 'TOUR' in tt:
            report.append(f"{idx}: WARNING unhandled {tt}")
        set_lines(tag, [tt.replace(' (placeholder)', '')])
        labels = [sh for sh in s.shapes if is_label(sh)]
        allsh = list(s.shapes)
        for lab in labels:
            lt = txt(lab).strip()
            body = allsh[allsh.index(lab) + 1]
            if lt == 'KEY':
                delete_shape(lab); delete_shape(body)
            elif lt == 'LOAD':
                set_lines(lab, ['OPEN'])
                if key in ACT_OPEN:
                    # replace body with formatted lines
                    x, y, w, h = inch(body.left), inch(body.top), inch(body.width), inch(body.height)
                    delete_shape(body)
                    textbox(s, x, y, w, max(h, 1.3), ACT_OPEN[key], 17)
            elif lt == 'RUN':
                set_lines(lab, ['HOW'])
        report.append(f"{idx}: activity cleaned ({tt})")

# --- deck-specific edits -----------------------------------------------------------------------
def S(n): return slides[n - 1]
def shape_with(slide, needle):
    for sh in slide.shapes:
        if needle in txt(sh): return sh
    raise KeyError(needle)

DECKNAME = {"CY": "Common sessions (CY)", "FE": "Front End stream (FE)", "PD": "Physical Design stream (PD)"}
if KEY in ("CY", "FE", "PD"):
    s1 = S(1)
    set_lines(shape_with(s1, 'Anchor deck:'), [f"Student deck: {DECKNAME[KEY]}"])
    set_lines(shape_with(s1, 'This deck stays on screen'),
              ["Keep this deck open on your own laptop. Amber slides are your lab sheets: the guide, your files, the exact commands, and when you are done.",
               f"Course files: {GH.replace('https://', '')}"])
    # slide 2: get the course files
    s2 = S(2)
    set_lines(shape_with(s2, 'How to use this deck'), ['Get the course files'])
    set_lines(shape_with(s2, 'Read once'), ['Once per laptop, in a terminal (Windows: the Ubuntu / WSL terminal)'])
    body = shape_with(s2, 'Blue slides')
    x, y, w, h = inch(body.left), inch(body.top), inch(body.width), inch(body.height)
    delete_shape(body)
    guides = {"CY": "cy/guides/", "FE": "fe/guides/ (and pd/guides/ for Labs 4 to 6)", "PD": "pd/guides/"}[KEY]
    textbox(s2, x, y, w, h, [
        "Clone the course repository into your home folder:",
        f"$ git clone {GH}.git ~/Chip-Yathirai",
        "No network? Unzip Chip-Yathirai_repo.zip from the USB kit into your home folder: same paths.",
        "Each morning, get the latest files:",
        "$ cd ~/Chip-Yathirai && git pull --ff-only",
        "git pull complains about your edits?  git stash, then git pull, then git stash pop",
        f"Every path in this deck starts at ~/Chip-Yathirai. Your guides: {guides}",
        "Amber slides: GUIDE (click it to open on GitHub), FILES, STEPS (type the grey-yellow lines), DONE",
        "Pairs on one laptop. Share ideas, not solution files. Stuck for 5 minutes? Raise a hand.",
    ], 20, after=7)
    report.append("2: rewritten as 'Get the course files'")

if KEY == "CY":
    sh = shape_with(S(12), 'click the picture to play')
    set_lines(sh, ['The Same Forest: the video is shown in the hall'])
    sh = shape_with(S(3), '35 min')  # day 0 agenda unchanged
    report.append("12: video caption changed")

if KEY == "CYV":
    s1 = S(1)
    set_lines(shape_with(s1, 'Anchor deck:'), ['Student deck: Verification session (CY, also for FE)'])
    set_lines(shape_with(s1, 'Blue slides teach'),
              ['Blue slides teach. The amber slide has your lab steps.',
               'Files: ~/Chip-Yathirai/cy/labs/doorbell/verif_session/ · guide: cy/guides/CY_Lab_Verification_Doorbell.md'])
    # hide answers on the holes and bug-hunt slides
    set_lines(shape_with(S(20), 'coverage after random'), ['coverage after random: run it and see'])
    set_lines(shape_with(S(20), 'hole: bin 9'),
              ['hole: bin __  ____________', 'hole: bin __  ____________', 'hole: bin __  ____________',
               'hole: bin __  ____________', '', 'Which directed test fills each hole?', 'Full TB4: TOTAL 18/18 bins hit (100%)'])
    set_lines(shape_with(S(21), 'expected 0, got -1'),
              ['FAIL ________________', '  expected _, got __', '', 'Run: sh run_verif.sh bug', 'What does the first', 'FAIL tell you?'])
    report.append("CYV 20, 21: answers blanked")

if KEY == "FE":
    def code(n, lines):
        sh = shape_with(S(n), lines[0][:12] if False else None) if False else None
    s = S(63); box = [sh for sh in s.shapes if txt(sh).startswith('class asm;')][0]
    set_lines(box, txt(box).split('\n')[:10] + [
        "// Test 1 (done in the starter): LOAD and OUT",
        "p = new(); p.data(200, 8'h5A);",
        "p.op2(LDA, 200); p.op2(STA, 201); p.op2(OUT, 201); p.op1(HLT);",
        "check(\"load_out\", p);",
        "// Tests 2 to 4 are yours: see the TODOs in tb_lab8.sv"])
    set_lines(shape_with(s, 'Reference bench'), ['Programs as objects, not hex files. Your file: fe/labs/cpu8/starter/lab8/tb_lab8.sv'])
    s = S(81); box = [sh for sh in s.shapes if txt(sh).startswith('covergroup cg_op;')][0]
    set_lines(box, txt(box).split('\n')[:6] + [
        "// cg_add: ADD operand corners (Lab 9 step 2, yours)",
        "//   bins zero, max and mid for opa and for opb,",
        "//   then a cross of the two: 9 combinations",
        "// cg_flags: carry, and JMPDNZ taken"])
    set_lines(shape_with(s, 'Reference bench'), ['Class cpu8_coverage. Your file: fe/labs/cpu8/starter/lab9/cpu8_uvm_pkg.sv'])
    s = S(86); box = [sh for sh in s.shapes if txt(sh).startswith('class cpu8_scoreboard')][0]
    lines = txt(box).split('\n')
    lines = lines[:12] + ["    // TODO (Lab 9 step 1): compare r with m:", "    //   timeout, outs, carry, illegal -> `uvm_error", "  endfunction", "endclass"]
    set_lines(box, lines)
    set_lines(shape_with(s, 'Reference bench'), ['Two inputs: the stimulus and the DUT result. Your file: fe/labs/cpu8/starter/lab9/cpu8_uvm_pkg.sv'])
    report.append("FE 63, 81, 86: Lab 8/9 answer code replaced with the starter's TODOs")

if KEY == "PD":
    set_lines(shape_with(S(71), 'Capstone brief and Day 4 plan |') if False else shape_with(S(71), 'hand-over'),
              ['Capstone brief: pd/guides/PD_Capstone_Checklist.md', 'Day 4 S1 and S2: capstone, submit by 12:30',
               'Day 4 S4: defend your result in the PD-R2 sign-off review'])
    sh = shape_with(S(72), "Bharath's on-site part ends")
    set_lines(sh, [l.replace("; Bharath's on-site part ends", '') for l in txt(sh).split('\n')] + ['Brief: pd/guides/PD_Assignments.md'])
    sh = shape_with(S(41), 'Assignment 2')
    set_lines(sh, txt(sh).split('\n') + ['Brief: pd/guides/PD_Assignments.md'])
    report.append("PD 41, 71, 72: admin text for students")

# --- delete slides, renumber -------------------------------------------------------------------
sldIdLst = prs.slides._sldIdLst
ids = list(sldIdLst)
for n in sorted(to_delete, reverse=True):
    sid = ids[n - 1]
    prs.part.drop_rel(sid.get(qn('r:id')))
    sldIdLst.remove(sid)
total = len(prs.slides)
for i, s in enumerate(prs.slides, 1):
    for sh in s.shapes:
        if re.fullmatch(r'\d+/\d+', txt(sh).strip()):
            set_lines(sh, [f"{i}/{total}"])
prs.save(DST)
print(f"{KEY}: {n_orig} -> {total} slides")
print('\n'.join(report))
