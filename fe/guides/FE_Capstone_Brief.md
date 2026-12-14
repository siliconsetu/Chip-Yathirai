# FE capstone brief
**Day 4 S3, 75 min. Pairs. Submit by 14:40.**

**Task:** add one instruction to CPU8 and carry it through the whole front-end flow.

Pick one:
* `SUB A,B -> C` (0x0A, 1 byte): C <= A - B, carry = borrow.
* `JMP a` (0x0B, 2 bytes): PC <= a, always.

## What to change
1. `rtl/cpu8_core.v`: decode the new opcode and implement it.
2. `tb/common/cpu8_pkg.sv`: the reference model (`cpu8_iss.step`) and the program generator (`op_e`, `op_len`, `c_ops`, `c_mix`).
3. Lab 8: add one directed test for the new instruction.
4. Lab 9: add the opcode to the coverage bins and run COUNT=300.
5. Synthesis: re-run `yosys -s synth/synth.ys` and Lab 7's `ltp` command.

## Submit
The filled `FE_Signoff_Checklist.md`, your changed files, and the run logs.
