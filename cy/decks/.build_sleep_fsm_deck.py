import copy, sys
from pptx import Presentation
from pptx.util import Emu, Pt, Inches
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

SRC, OUT = sys.argv[1], sys.argv[2]
prs = Presentation(SRC)

# drop every slide, keep masters/layouts (logo strip + navy background)
sldIdLst = prs.slides._sldIdLst
for sldId in list(sldIdLst):
    prs.part.drop_rel(sldId.rId)
    sldIdLst.remove(sldId)
LAYOUT = [l for l in prs.slide_layouts if l.name == 'ANCHOR'][0]

WHITE = RGBColor(0xFF, 0xFF, 0xFF); PALE = RGBColor(0xCA, 0xDC, 0xFC)
INK = RGBColor(0x1B, 0x2A, 0x38); CODEBG = RGBColor(0x14, 0x20, 0x2B)
GOLD = RGBColor(0xFF, 0xC8, 0x57); CODEFG = RGBColor(0xE8, 0xF0, 0xFF)
BLUE = RGBColor(0x3E, 0x63, 0x9E); RED = RGBColor(0xF2, 0x8B, 0x82)
GREEN = RGBColor(0x8B, 0xE2, 0x9B)
FOOT = 'Chip Yathirai · CY · RTL coding: sleep FSM'
LINE_H = Inches(0.37)
slides = []


def tb(s, x, y, w, h, text, size=22, color=WHITE, bold=False, font='Calibri',
       align=None, anchor=None, bullets=False):
    box = s.shapes.add_textbox(x, y, w, h)
    tf = box.text_frame; tf.word_wrap = True
    if anchor: tf.vertical_anchor = anchor
    lines = text if isinstance(text, list) else [text]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        if bullets:
            ln = '•  ' + ln
            p.space_after = Pt(8)
        r = p.add_run(); r.text = ln
        r.font.size = Pt(size); r.font.color.rgb = color; r.font.bold = bold; r.font.name = font
        if align: p.alignment = align
    return box


def rrect(s, x, y, w, h, fill, text='', size=22, color=INK, bold=True, shape=MSO_SHAPE.ROUNDED_RECTANGLE,
          line=None):
    sh = s.shapes.add_shape(shape, x, y, w, h)
    sh.fill.solid(); sh.fill.fore_color.rgb = fill
    if line: sh.line.color.rgb = line; sh.line.width = Pt(2)
    else: sh.line.fill.background()
    sh.shadow.inherit = False
    if text:
        tf = sh.text_frame; tf.word_wrap = True
        lines = text if isinstance(text, list) else [text]
        for i, ln in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run(); r.text = ln
            r.font.size = Pt(size); r.font.color.rgb = color; r.font.bold = bold if i == 0 else False
            r.font.name = 'Calibri'
    return sh


def new(title, tag, notes=''):
    s = prs.slides.add_slide(LAYOUT)
    tb(s, Emu(457200), Emu(54864), Emu(7132320), Emu(786384), title, 24, WHITE, True, 'Cambria',
       anchor=MSO_ANCHOR.MIDDLE)
    if tag:
        rrect(s, Emu(457200), Emu(1371600), Emu(2011680), Emu(411480), PALE, tag, 22, INK)
    tb(s, Emu(457200), Emu(6327648), Emu(8500000), Emu(411480), FOOT, 22, PALE)
    s._num = tb(s, Emu(9418320), Emu(6327648), Emu(2286000), Emu(411480), '', 22, PALE, align=PP_ALIGN.RIGHT)
    if notes:
        s.notes_slide.notes_text_frame.text = notes
    slides.append(s)
    return s


def code(s, x, y, w, fname, lines, fcolor=GOLD, h=None):
    h = h or Inches(0.55) + LINE_H * len(lines) + Inches(0.15)
    rrect(s, x, y, w, h, CODEBG, line=PALE)
    tb(s, x + Inches(0.15), y + Inches(0.03), w - Inches(0.3), Inches(0.45), fname, 22, fcolor, True)
    box = tb(s, x + Inches(0.2), y + Inches(0.5), w - Inches(0.3), LINE_H * len(lines), lines, 22, CODEFG,
             font='Consolas')
    for p in box.text_frame.paragraphs:
        p.line_spacing = 1.0
    box.text_frame.word_wrap = True
    return y + h


def arrow(s, x1, y1, x2, y2, color=PALE):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x1, y1, x2, y2)
    c.line.color.rgb = color; c.line.width = Pt(2.25)
    ln = c.line._get_or_add_ln()
    from lxml import etree
    tail = etree.SubElement(ln, '{http://schemas.openxmlformats.org/drawingml/2006/main}tailEnd')
    tail.set('type', 'triangle'); tail.set('w', 'med'); tail.set('len', 'med')
    return c


def table(s, x, y, w, rows, colw, size=22, rowh=Inches(0.5)):
    t = s.shapes.add_table(len(rows), len(rows[0]), x, y, w, rowh * len(rows)).table
    for j, cw in enumerate(colw):
        t.columns[j].width = cw
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = t.cell(i, j); c.text = ''
            p = c.text_frame.paragraphs[0]; r = p.add_run(); r.text = val
            r.font.size = Pt(size); r.font.name = 'Calibri'
            r.font.bold = (i == 0); r.font.color.rgb = INK if i == 0 else WHITE
            c.fill.solid(); c.fill.fore_color.rgb = PALE if i == 0 else (BLUE if i % 2 else RGBColor(0x2C, 0x4A, 0x78))
            c.margin_top = c.margin_bottom = Inches(0.05)
    return t


L = Inches(0.6); W = Inches(12.13); TOP = Inches(2.2)

# 1 ---------------------------------------------------------------------------------
s = new('RTL coding session: writing the sleep FSM', 'Session',
        'Picks up from CY slide 49. Slide 49 showed WHAT the sleep FSM does; this session shows HOW to write it, '
        'line by line, so students can write any small FSM on their own. Files: cy/labs/doorbell/fsm_session/. '
        'Run everything with: sh run_fsm_session.sh')
tb(s, L, TOP, Inches(6.2), Inches(3.9), [
    'Verilog file structure',
    'Module, ports and parameters',
    'reg, wire and other declarations',
    'The two parts of an FSM',
    'Guidelines, then pitfalls to avoid',
    'Pitfall hunt on a buggy FSM'], bullets=True)
rrect(s, Inches(7.3), TOP, Inches(5.2), Inches(3.6), BLUE,
      ['Reference RTL', 'fsm_session/sleep_fsm_2p.v', '', 'Same behaviour as', '01_rtl/sleep_fsm.v,', 'written in two parts'],
      22, WHITE)

# 2 ---------------------------------------------------------------------------------
s = new('Where we left off: slide 49', 'Recap',
        'Re-draw the bubble diagram from slide 49. Tie each arrow to the spec: FR5 (idle timeout to SLEEP), '
        'FR6 (any press wakes), FR7 (sleep LED = sleep_out). Ask: what does the FSM need to remember? '
        'Answer: which state it is in, and how long it has been idle. That is two registers: state and idle_cnt.')
tb(s, L, TOP, Inches(5.6), Inches(3.9), [
    'FR5: no press for the idle period, go to SLEEP',
    'FR6: any press wakes the chip',
    'FR7: sleep LED on while asleep',
    'Memory needed: the state, and an idle timer'], bullets=True)
a = rrect(s, Inches(6.6), Inches(2.0), Inches(2.9), Inches(1.5), BLUE, ['AWAKE', 'sleep_out = 0'], 22, WHITE,
          shape=MSO_SHAPE.OVAL)
b = rrect(s, Inches(9.4), Inches(4.3), Inches(2.9), Inches(1.5), GOLD, ['SLEEP', 'sleep_out = 1'], 22, INK,
          shape=MSO_SHAPE.OVAL)
arrow(s, Inches(9.2), Inches(3.3), Inches(10.4), Inches(4.3))
arrow(s, Inches(9.4), Inches(5.3), Inches(7.6), Inches(3.5))
tb(s, Inches(9.9), Inches(2.9), Inches(3.2), Inches(0.9), ['idle_cnt full', 'and no press'], 22, PALE)
tb(s, Inches(6.0), Inches(4.7), Inches(2.6), Inches(0.5), 'activity', 22, PALE)

# 3 ---------------------------------------------------------------------------------
s = new('From diagram to state table', 'Concept',
        'Write the table on the board before any code. Every row becomes one line of the case statement. '
        'The "stay" rows are why we need a default assignment (next_state = state). The highlighted corner case: '
        'a press on the same clock as the timeout. The press must win, so the AWAKE row checks !activity.')
table(s, L, TOP, W, [
    ['Current state', 'Condition', 'Next state', 'sleep_out'],
    ['AWAKE', 'activity = 1', 'AWAKE (timer clears)', '0'],
    ['AWAKE', 'no activity, idle_done = 0', 'AWAKE (timer counts)', '0'],
    ['AWAKE', 'no activity, idle_done = 1', 'SLEEP', '0'],
    ['SLEEP', 'activity = 1', 'AWAKE', '1'],
    ['SLEEP', 'activity = 0', 'SLEEP', '1']],
    [Inches(2.4), Inches(4.4), Inches(3.4), Inches(1.93)])
tb(s, L, Inches(5.5), W, Inches(0.6),
   'Corner case: a press on the timeout clock must win, so AWAKE checks !activity.', 22, GOLD)

# 4 ---------------------------------------------------------------------------------
s = new('The basic shape of a Verilog file', 'Code',
        'Every synthesizable file the students write this week has the same eight parts, in this order. '
        'Point out: one module per file, file name = module name, header comment says what and which spec line. '
        'Logic blocks come last, after everything they use has been declared.')
code(s, L, Inches(1.95), W, 'skeleton.v', [
    '// 1. header: what it does, which spec line',
    'module sleep_fsm_2p #(        // 2. module name = file name',
    '    parameter IDLE_BITS = 24  // 3. parameters (tunable)',
    ') (',
    '    input  wire clk, ...      // 4. ports: dir, type, name',
    ');',
    '    localparam AWAKE = 1\'b0;  // 5. local constants',
    '    reg  state;  wire done;   // 6. declarations',
    '    always @(...) ...         // 7. logic: always and assign',
    'endmodule                     // 8. close'])

# 5 ---------------------------------------------------------------------------------
s = new('Module and IO definition', 'Code',
        'ANSI style: direction, type and name together in the port list. One port per line with a comment, '
        'so the port list doubles as documentation. Name conventions used across the doorbell: clk, rst_n '
        '(_n means active low), inputs are always wire. sleep_out is a wire here because it comes from an assign; '
        'in the one-block original it is reg because an always block drives it.')
y = code(s, L, Inches(1.95), W, 'sleep_fsm_2p.v: module header', [
    'module sleep_fsm_2p #(',
    '    parameter IDLE_BITS = 24  // idle = 2^IDLE_BITS cycles',
    ') (',
    '    input  wire clk,          // free-running, never gated',
    '    input  wire rst_n,        // active-low async reset',
    '    input  wire activity,     // one-cycle press pulse',
    '    output wire sleep_out     // 1 = asleep',
    ');'])
tb(s, L, y + Inches(0.1), W, Inches(0.6),
   'One port per line, with a comment. _n means active low. Inputs are always wire.', 22, WHITE)

# 6 ---------------------------------------------------------------------------------
s = new('Parameters and localparams', 'Code',
        'parameter = a knob the user of the module may turn. IDLE_BITS is 24 on the chip (about 0.17 s at 100 MHz) '
        'but 4 in the testbench, so the timeout comes after 16 cycles instead of 16 million. localparam = a constant '
        'nobody outside should change, such as state codes. Never write 1\'b0 and 1\'b1 for states in the case: '
        'use the names.')
y = code(s, L, Inches(1.95), Inches(6.3), 'inside the module', [
    'localparam AWAKE = 1\'b0;',
    'localparam SLEEP = 1\'b1;',
    '',
    'case (state)',
    '  AWAKE: ...',
    '  SLEEP: ...'])
code(s, Inches(7.1), Inches(1.95), Inches(5.6), 'testbench override', [
    'sleep_fsm_2p',
    '  #(.IDLE_BITS(4))',
    '  dut (.clk(clk), ...);'])
tb(s, Inches(7.1), Inches(4.0), Inches(5.6), Inches(2.0), [
    'parameter: a knob callers may turn',
    'localparam: fixed inside the module',
    'Name states; never use bare 0 and 1'], 22, WHITE, bullets=True)

# 7 ---------------------------------------------------------------------------------
s = new('Declarations: reg and wire', 'Concept',
        'The most common confusion: reg does NOT mean flip-flop. reg only means "assigned inside an always block". '
        'Whether it becomes a flip-flop depends on the block: posedge clk makes a flip-flop, @(*) makes plain logic. '
        'In our FSM, state and next_state are both reg, but only state is a flip-flop.')
table(s, L, Inches(1.95), W, [
    ['Name', 'Declared as', 'Driven by', 'Becomes'],
    ['state', 'reg', 'always @(posedge clk)', 'flip-flop'],
    ['next_state', 'reg', 'always @(*)', 'plain logic (gates)'],
    ['idle_cnt', 'reg [IDLE_BITS-1:0]', 'always @(posedge clk)', '24 flip-flops'],
    ['idle_done', 'wire', 'assign', 'plain logic (compare)'],
    ['sleep_out', 'output wire', 'assign', 'a wire from state']],
    [Inches(2.4), Inches(3.6), Inches(3.4), Inches(2.73)])
tb(s, L, Inches(5.25), W, Inches(0.9),
   'reg means "set inside an always block", not "flip-flop". The clock decides.', 22, GOLD)

# 8 ---------------------------------------------------------------------------------
s = new('Widths, sized numbers and replication', 'Code',
        'Always size constants: 1\'b0, 4\'d9. Unsized numbers are 32 bits and hide width bugs. '
        '{IDLE_BITS{1\'b1}} is replication: IDLE_BITS copies of 1, so the compare works for any IDLE_BITS. '
        'idle_cnt + 1\'b1 wraps naturally at the top, but here we stop counting at the top instead.')
y = code(s, L, Inches(1.95), W, 'sleep_fsm_2p.v: declarations', [
    'reg                  state;      // flip-flop',
    'reg                  next_state; // plain logic',
    'reg  [IDLE_BITS-1:0] idle_cnt;   // idle timer',
    'wire                 idle_done;  // timer full',
    '',
    'assign idle_done = (idle_cnt == {IDLE_BITS{1\'b1}});'])
tb(s, L, y + Inches(0.1), W, Inches(1.0), [
    '[IDLE_BITS-1:0]: width follows the parameter',
    '{IDLE_BITS{1\'b1}}: all ones, for any width. Size every constant.'], 22, WHITE, bullets=True)

# 9 ---------------------------------------------------------------------------------
s = new('The two parts of an FSM', 'Concept',
        'Draw this on the board. Part 1 is the only memory: it holds the current state and changes only on the '
        'clock edge. Part 2 is pure logic: given the state and the inputs, what should the state be next cycle? '
        'The output logic hangs off the state (Moore). Keeping the parts in separate blocks makes each one '
        'simple and keeps flip-flops and gates apart.')
by = Inches(2.6); bh = Inches(1.6)
rrect(s, Inches(0.5), by + Inches(0.35), Inches(1.9), Inches(0.9), BLUE, ['activity', 'idle_done'], 22, WHITE)
rrect(s, Inches(2.9), by, Inches(3.0), bh, PALE, ['Part 2', 'next-state logic', 'always @(*)'], 22, INK)
rrect(s, Inches(6.5), by, Inches(3.0), bh, GOLD, ['Part 1', 'state register', '@(posedge clk)'], 22, INK)
rrect(s, Inches(10.1), by, Inches(2.6), bh, PALE, ['Output', 'assign', 'sleep_out'], 22, INK)
arrow(s, Inches(2.4), by + Inches(0.8), Inches(2.9), by + Inches(0.8))
arrow(s, Inches(5.9), by + Inches(0.8), Inches(6.5), by + Inches(0.8))
arrow(s, Inches(9.5), by + Inches(0.8), Inches(10.1), by + Inches(0.8))
tb(s, Inches(5.55), by - Inches(0.55), Inches(1.6), Inches(0.45), 'next_state', 22, PALE)
tb(s, Inches(9.35), by - Inches(0.55), Inches(1.0), Inches(0.45), 'state', 22, PALE)
# feedback loop: state back to part 2
c1 = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(8.0), by + bh, Inches(8.0), by + bh + Inches(0.5))
c2 = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(8.0), by + bh + Inches(0.5), Inches(4.4), by + bh + Inches(0.5))
for c in (c1, c2):
    c.line.color.rgb = PALE; c.line.width = Pt(2.25)
arrow(s, Inches(4.4), by + bh + Inches(0.5), Inches(4.4), by + bh)
tb(s, Inches(4.6), by + bh + Inches(0.5), Inches(4.5), Inches(0.45), 'state feeds back', 22, PALE)
tb(s, L, Inches(5.4), W, Inches(0.6),
   'Part 1 remembers. Part 2 decides. The output reads the state.', 22, GOLD)

# 10 --------------------------------------------------------------------------------
s = new('Part 1: the state register', 'Code',
        'Three rules for Part 1: only the clock edge and the reset in the sensitivity list; non-blocking <= only; '
        'reset to a named state. This block is identical for every FSM you will ever write, only the reset state '
        'changes. The async reset (negedge rst_n) matches every other block in the doorbell.')
y = code(s, L, Inches(1.95), W, 'Part 1: sequential', [
    'always @(posedge clk or negedge rst_n) begin',
    '    if (!rst_n)',
    '        state <= AWAKE;       // known start state',
    '    else',
    '        state <= next_state;  // move on the clock edge',
    'end'])
tb(s, L, y + Inches(0.15), W, Inches(1.6), [
    'Only clock and reset in the list',
    'Non-blocking <= only',
    'Reset to a named state. Same block for every FSM.'], 22, WHITE, bullets=True)

# 11 --------------------------------------------------------------------------------
s = new('Part 2: the next-state logic', 'Code',
        'Walk the case line by line against the state table. Line 1, next_state = state, is the most important '
        'line on the slide: it covers every "stay" row, so no path leaves next_state unassigned and no latch '
        'is built. default catches any state code we did not list. Blocking = is correct here because this '
        'is combinational logic.')
y = code(s, L, Inches(1.95), W, 'Part 2: combinational', [
    'always @(*) begin',
    '    next_state = state;            // default: stay',
    '    case (state)',
    '      AWAKE: if (!activity && idle_done)',
    '                 next_state = SLEEP;',
    '      SLEEP: if (activity) next_state = AWAKE;',
    '      default:             next_state = AWAKE;',
    '    endcase',
    'end'])
tb(s, L, y + Inches(0.1), W, Inches(0.6),
   '@(*) and blocking =. Default first, so every path assigns next_state.', 22, WHITE)

# 12 --------------------------------------------------------------------------------
s = new('Output logic and the idle counter', 'Code',
        'Moore output: sleep_out depends only on the state, so it changes only on a clock edge. With one state bit '
        'it is literally the state flip-flop, so it is glitch-free. That matters because sleep_out drives the '
        'clock gate in doorbell_top_lowpower. The idle counter is datapath, not FSM: it gets its own clocked block. '
        'It clears on any press and stops counting when full or asleep.')
y = code(s, L, Inches(1.95), W, 'output and datapath', [
    'assign sleep_out = (state == SLEEP);   // Moore',
    '',
    'always @(posedge clk or negedge rst_n) begin',
    '    if (!rst_n)        idle_cnt <= 0;',
    '    else if (activity) idle_cnt <= 0;',
    '    else if (state == AWAKE && !idle_done)',
    '                       idle_cnt <= idle_cnt + 1\'b1;',
    'end'])
tb(s, L, y + Inches(0.1), W, Inches(0.6),
   'Moore output: from the state only, so no glitches into the clock gate.', 22, WHITE)

# 13 --------------------------------------------------------------------------------
s = new('One block or two parts?', 'Compare',
        'The original 01_rtl/sleep_fsm.v is the one-block style: state, counter and output all in one clocked '
        'always. It works and is fine for two states. The two-part style scales: at 5 or 10 states the one-block '
        'version becomes hard to read and every output is forced to be a flip-flop. Our testbench proves the two '
        'files give the same sleep_out on every clock for 2000 random cycles.')
table(s, L, Inches(1.95), W, [
    ['', 'One block (01_rtl/sleep_fsm.v)', 'Two parts (sleep_fsm_2p.v)'],
    ['Blocks', '1 clocked always', 'state reg + @(*) + assign'],
    ['Outputs', 'Registered, set by hand', 'Decoded from state'],
    ['Next state', 'Hidden inside the if-else', 'Visible as next_state'],
    ['Scales to', 'Two or three states', 'Any size FSM'],
    ['sleep_out', 'Same on every clock', 'Same on every clock']],
    [Inches(2.2), Inches(5.0), Inches(4.93)])

# 14 --------------------------------------------------------------------------------
s = new('Simulate it: two-part equals one-block', 'Demo',
        'Run from cy/labs/doorbell/fsm_session. TEST 4 is the corner case from the state table: a press on the '
        'exact timeout clock. TEST 5 runs both designs side by side with random presses and compares sleep_out '
        'every cycle. Open tb_sleep_fsm_2p.vcd in GTKWave and show state, next_state and idle_cnt.')
y = code(s, L, Inches(1.95), W, 'cd ~/Chip-Yathirai/cy/labs/doorbell/fsm_session', [
    '$ sh run_fsm_session.sh',
    '[TEST 1] PASS: AWAKE after reset',
    '[TEST 2] PASS: SLEEP after idle timeout',
    '[TEST 3] PASS: one press wakes the FSM',
    '[TEST 4] PASS: press on the timeout cycle keeps it AWAKE',
    '[TEST 5] PASS: two-part == one-block for 2000 random cycles',
    '*** ALL TESTS PASSED ***'])
tb(s, L, y + Inches(0.1), W, Inches(0.6),
   'Then open tb_sleep_fsm_2p.vcd: watch state, next_state and idle_cnt.', 22, WHITE)

# 15 --------------------------------------------------------------------------------
s = new('FSM writing guidelines (1/2)', 'Guide',
        'These are the house rules for every FSM in the FE stream and the capstone.')
tb(s, L, TOP, W, Inches(3.9), [
    'Draw the diagram and the state table before any code',
    'Name every state with localparam; no bare numbers',
    'Part 1: @(posedge clk or negedge rst_n), <= only, reset state',
    'Part 2: @(*), = only, default assignment on the first line',
    'Every case gets a default branch',
    'Keep counters and datapath in their own blocks'], 22, WHITE, bullets=True)

# 16 --------------------------------------------------------------------------------
s = new('FSM writing guidelines (2/2)', 'Guide',
        'Encoding: binary is smallest; one-hot uses more flip-flops but simpler, faster next-state logic, common '
        'on FPGAs. Synthesis tools can re-encode. Outputs that drive a clock gate, a reset or another clock '
        'domain must be glitch-free: take them straight from a flip-flop. Inputs from a pin must be synchronised '
        'first; in the doorbell, activity comes through the debouncer and edge detector, so it is already clean.')
tb(s, L, TOP, W, Inches(3.9), [
    'Prefer Moore outputs; use Mealy only when a cycle matters',
    'Outputs that gate a clock come straight from a flip-flop',
    'Synchronise async inputs before the FSM sees them',
    'Pick an encoding on purpose: binary (small) or one-hot (fast)',
    'One clock, one reset style across the design',
    'Test the corner cases: press on the timeout clock, reset mid-way'], 22, WHITE, bullets=True)


# pitfall slides ---------------------------------------------------------------------
def pitfall(title, wrong, right, why, notes, wl='Wrong', rl='Right'):
    s = new(title, 'Pitfall', notes)
    cw = Inches(5.95)
    y1 = code(s, L, Inches(1.95), cw, wl, wrong, RED)
    y2 = code(s, L + cw + Inches(0.23), Inches(1.95), cw, rl, right, GREEN)
    tb(s, L, max(y1, y2) + Inches(0.15), W, Inches(1.2), why, 22, WHITE, bullets=True)


pitfall('Pitfall 1: the accidental latch',
        ['always @(*)', '  case (state)', '    AWAKE: if (idle_done)', '      next_state = SLEEP;', '    ...'],
        ['always @(*) begin', '  next_state = state;', '  case (state)', '    AWAKE: if (idle_done)',
         '      next_state = SLEEP;'],
        ['If idle_done = 0, next_state is never set: synthesis keeps the old value with a latch',
         'Fix: default assignment first. yosys says "Latch inferred"'],
        'Show the yosys output from run_fsm_session.sh step 3: "Latch inferred for signal next_state". '
        'A latch is level-sensitive memory nobody asked for: it breaks timing analysis and can glitch.')

pitfall('Pitfall 2: blocking vs non-blocking',
        ['always @(posedge clk)', '  state = next_state;', '', 'always @(*)', '  next_state <= ...;'],
        ['always @(posedge clk ...)', '  state <= next_state;', '', 'always @(*)', '  next_state = ...;'],
        ['Clocked block with = : result depends on statement order; sim and gates can disagree',
         'Rule: clocked uses <=, combinational uses ='],
        'With one register the blocking version happens to work, which is why this bug survives into bigger '
        'designs. With two clocked signals that read each other, = makes the second one see the new value in the '
        'same cycle, unlike real flip-flops.')

pitfall('Pitfall 3: incomplete sensitivity list',
        ['always @(state or activity)', '  ...', '  if (!activity && idle_done)', '  ...'],
        ['always @(*)', '  ...', '  if (!activity && idle_done)', '  ...'],
        ['idle_done is read but not listed: simulation misses the timeout, synthesis does not',
         'Simulation and silicon now disagree. Use @(*) always'],
        'Synthesis ignores the sensitivity list and builds the logic from the code. Simulation obeys the list. '
        'So the bug is invisible on silicon and visible only as a strange simulation, or the other way round. '
        '@(*) (Verilog 2001) removes the whole class of bug.')

pitfall('Pitfall 4: no reset, bare numbers',
        ['always @(posedge clk)', '  state <= next_state;', '', 'case (state)', '  1\'b0: ...', '  1\'b1: ...'],
        ['always @(posedge clk or', '        negedge rst_n)', '  if (!rst_n) state <= AWAKE;', '',
         '  AWAKE: ...  SLEEP: ...', '  default: ...'],
        ['No reset: state starts as X in simulation and unknown on silicon',
         'Bare numbers: unreadable, easy to swap; no default: no safe recovery'],
        'Run tb_sleep_fsm_2p.v against sleep_fsm_buggy.v: every test fails because state is X from time 0. '
        'On silicon the chip would power up in a random state.')

pitfall('Pitfall 5: gating the FSM\'s own clock',
        ['// FSM on the gated clock', 'sleep_fsm u_sleep (', '  .clk(gated_clk), ...);', '',
         '// sleeps, never wakes'],
        ['// FSM on the real clock', 'sleep_fsm u_sleep (', '  .clk(clk), ...);', '',
         '// counter on gated_clk'],
        ['Once asleep, a gated FSM has no clock to see the wake-up press',
         'The FSM that controls the clock gate must run on the ungated clock'],
        'From doorbell_top_lowpower.v: the sleep FSM is the thing that wakes the chip, so it can never be gated '
        'off. Only the counter and display run on gated_clk, through a glitch-free clock gate cell.')

# 22 --------------------------------------------------------------------------------
s = new('Pitfall hunt: sleep_fsm_buggy.v', 'Activity',
        'Pairs, 10 minutes. Five mistakes are planted (blocking in Part 1, no reset, incomplete sensitivity list, '
        'missing default assignment, bare numbers and no default branch). Answer key: '
        'mentor/cy/doorbell/fsm_session/Mentor_Sleep_FSM_Pitfall_Key.md (mentor only, not in the student repo). '
        'Hint order: run yosys first (finds the latch), then the testbench (finds the X state).')
tb(s, L, TOP, Inches(6.3), Inches(3.9), [
    'Pairs, 10 minutes',
    'Find the five planted mistakes',
    'For each: what hardware does it build?',
    'Fix it, then re-run the checks'], 22, WHITE, bullets=True)
code(s, Inches(7.1), TOP, Inches(5.6), 'checks', [
    '$ yosys -p "read_verilog',
    '  sleep_fsm_buggy.v; proc"',
    '  | grep "^Latch"',
    '',
    '$ sh run_fsm_session.sh'])

# 23 --------------------------------------------------------------------------------
s = new('Wrap-up and exit check', 'Close',
        'Exit check: each pair can write Part 1 and Part 2 for a new 3-state FSM on paper in 5 minutes, for '
        'example a traffic light with RED, GREEN, YELLOW and a timer. Next: these files are reused in the '
        'verification session (doorbell testbenches).')
tb(s, L, TOP, W, Inches(2.4), [
    'Diagram, then table, then code',
    'Part 1 remembers (<=), Part 2 decides (=), output reads the state',
    'Default first, default branch last, reset to a named state'], 22, WHITE, bullets=True)
rrect(s, L, Inches(4.55), W, Inches(1.2), BLUE,
      ['Exit check', 'Write Part 1 and Part 2 for a 3-state traffic light in 5 minutes'], 22, WHITE)

n = len(slides)
for i, s in enumerate(slides, 1):
    p = s._num.text_frame.paragraphs[0]; r = p.add_run(); r.text = f'{i}/{n}'
    r.font.size = Pt(22); r.font.color.rgb = PALE; r.font.name = 'Calibri'
prs.save(OUT)
print('slides', n)
