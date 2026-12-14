# CY Day 1 S2 lab: spec to block diagram (35 min)

Day 1, Architecture trade-offs, after CY-R1 (architecture review board). Teams of 4, one laptop.

**Goal:** turn the doorbell specification into a block diagram, and state one trade-off you made and why.

**Files:** `cy/labs/doorbell/docs/spec.md` (the spec) and `cy/labs/doorbell/docs/architecture_worksheet.md` (copy it and rename it `team_<name>_architecture.md`). Draw the diagram in any tool on the laptop (draw.io desktop, LibreOffice Draw or PowerPoint), or as a text diagram inside the worksheet. No paper.

## Steps
1. **Read (5 min).** Read sections 2 to 5 of the spec. Mark each requirement FR1 to FR7: which block will meet it?
2. **Blocks (10 min).** Fill table 1 of the worksheet: one row per block, what it does, which requirement it meets, and whether it has memory (sequential) or not (combinational). Hint: the spec needs about 6 blocks.
3. **Diagram (10 min).** Draw the blocks with every signal between them, named, with its width. The top-level pins must match the I/O table in section 4 of the spec exactly.
4. **Trade-off (5 min).** Pick one decision in your diagram (for example: clock gating for sleep, or keep the clock running; a 16-bit or a 12-bit debounce counter; one blink counter or share the debounce counter). Fill table 2: the choice, what it costs and what it buys, on the PPACT lenses.
5. **Check (5 min).** Swap with the team next to you. Can they trace a button press from `btn_in` to `seg_out` on your diagram?

## Exit check
Each team has a block diagram whose pins match the spec, and one trade-off stated with its PPACT cost. Save both files in the team folder. Stop on time: 35 minutes.

The reference diagram is in the S1 deck (the block-diagram slide): show it only after the exit check.
