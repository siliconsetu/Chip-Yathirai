# FE Lab 8: first SystemVerilog testbench
**Day 3 S4, 40 min. Pairs. Tools: Verilator 5.052 or Crucible (5.047), z3 installed.**

**Goal:** a class-based directed testbench that runs each program on CPU8 and on a reference model, and compares them.

**Files:** `starter/lab8/tb_lab8.sv` (yours: test 1 done), `tb/common/cpu8_pkg.sv` (reference model `cpu8_iss`), `tb/common/cpu8_sva.sv` (assertions).

## Steps
1. **Run the starter (5 min).**
   ```bash
   cd ~/Chip-Yathirai/fe/labs/cpu8
   verilator --binary --timing --assert --top-module tb_lab8 tb/common/cpu8_pkg.sv starter/lab8/tb_lab8.sv rtl/*.v tb/common/cpu8_sva.sv && ./obj_dir/Vtb_lab8
   ```
   Test 1 (load_out) passes. Read the `asm` class and the `check` task: what does each line do?
2. **Test 2, ADD with carry (10 min).** 200 + 100: expect out 0x2C and carry 1.
3. **Test 3, a DEC/JMPDNZ loop (15 min).** Count 3 down and output a running sum: expect 1, 2, 3.
4. **Test 4, illegal opcode (5 min).** 0xEE at address 0: no outputs, illegal = 1.
5. **Break it (5 min).** Change one expected value and check the test fails. Then put it back.

Crucible: `cd ~/Chip-Yathirai/crucible/chipyatra_cpu8 && igny run make verify` builds your `starter/lab8/tb_lab8.sv` with the assertions on.

## Exit check
Your four tests run and the run prints **LAB 8: ALL TESTS PASSED**.
