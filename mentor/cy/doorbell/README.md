# CY doorbell: mentor-only files

* `lab1_solution/bcd_counter.v`, `lab1_solution/seg7_decoder.v`: the readable Lab 1 solutions (reference RTL).
  The student copy has the same two blocks in `cy/labs/doorbell/01_rtl/` as Yosys gate-level netlists, so the
  regression (`PASSED: 7/7`), the CY-T1 hunt, Lab 2 and Lab 3 all still run, but the answer is not readable.
  Hierarchical synthesis (the Lab 3 script) gives the same cell count with either version.
  To show the readable code (Session 4 walkthrough), open these files from the mentor copy.
* `tb_my_counter_solution.v`: the Lab 2 testbench solution.
