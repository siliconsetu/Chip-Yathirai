# FE sign-off checklist (capstone, and FE-R1 sign-off review)
Fill in one row per check, with evidence. A "no" with a reason is acceptable; a blank is not.

| # | Check | Command or file | Pass? | Evidence |
|---|---|---|---|---|
| 1 | Lint clean | `verilator --lint-only -Wall --top-module cpu8_top rtl/*.v` | | |
| 2 | Original tests still pass | `tb_cpu8` (ALL TESTS PASSED) | | |
| 3 | Directed test for the new instruction | Lab 8 bench | | |
| 4 | Assertions on, none fired | Lab 8 with `--assert tb/common/cpu8_sva.sv` | | |
| 5 | Random regression, 0 mismatches | Lab 9, COUNT=300 | | |
| 6 | Coverage target met (state the %) | `verilator_coverage` report | | |
| 7 | No latches in synthesis | Yosys log | | |
| 8 | Cell count and logic depth, before and after | Yosys `stat`, `ltp -noff` | | |
| 9 | Known issues listed | your notes | | |
| 10 | Reviewed by another pair | name | | |
