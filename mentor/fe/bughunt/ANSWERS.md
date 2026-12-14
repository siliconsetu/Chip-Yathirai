# FE-T1 answers (mentor only: mentor/ is left out of the student zip)

Reference RTL: `mentor/fe/bughunt/rtl/` (same behaviour as `fe/labs/cpu8/rtl/cpu8_core.v`: tb_cpu8 and Lab 8 pass on it).
Rebuild the student files, from `fe/labs/bughunt/`: `python3 ../../../mentor/fe/bughunt/inject.py ../../../mentor/fe/bughunt/rtl rtl` (all 8 bugs).

| Stage | File | Bug | Fix | Code word |
|---|---|---|---|---|
| 1 | pc.v | PC resets to 0x01 | reset to 8'h00 | RESET-11 |
| 2 | decode.v | HALT decoded as 0x90 | 8'h09 | HALT-22 |
| 3 | decode.v | `is_illegal` has no default and no case default (lint: CASEINCOMPLETE, UNDRIVEN) | add `is_illegal = 1'b0;` to the defaults and `default: is_illegal = 1'b1;` | LATCH-33 |
| 4 | cpu8_core.v | OUT prints `ar` (the address) | `out_data <= mem_rdata` | OUTPUT-44 |
| 5 | cpu8_core.v | write-data mux swapped (STA stores C) | `(ir == OP_STA) ? a : c` | STORE-55 |
| 6 | alu.v | carry tied to 0 | `assign {cout, sum} = {1'b0, a} + {1'b0, b};` | CARRY-66 |
| 7 | pc.v | JMPDNZ condition inverted | `take = (d != 8'd0)` | JUMP-77 |
| 8 | alu.v | DEC counts up | `d - 8'd1` | LOOP-88 |

Verified 14 Dec 2026 on Icarus 12 and Verilator 5.052: with stages 1..k fixed the run reports "k of 8"; each single bug alone stops at its own stage.
Code words are XOR-encoded in tb_hunt.v, so `grep` on the bench does not reveal them.
