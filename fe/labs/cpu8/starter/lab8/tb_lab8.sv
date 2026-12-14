// Lab 8 STARTER: first SystemVerilog testbench for CPU8. Test 1 is done; write tests 2 to 4.
// A small assembler class builds directed programs; each program runs on the
// DUT and on the reference model (cpu8_iss); OUT values and flags must match.
module tb_lab8;
  import cpu8_pkg::*;

  class asm;
    bit [7:0] image[256]; int pc;
    function new(); foreach (image[i]) image[i] = 0; pc = 0; endfunction
    function void op1(op_e o);              image[pc++] = o; endfunction
    function void op2(op_e o, bit [7:0] x); image[pc++] = o; image[pc++] = x; endfunction
    function void data(bit [7:0] adr, bit [7:0] v); image[adr] = v; endfunction
  endclass

  logic clk = 0, rst_n = 0;
  logic [7:0] out_data; logic out_valid, halted, illegal, carry;
  always #5 clk = ~clk;
  cpu8_top dut (.*);

  int errors = 0;
  bit [7:0] got[$];
  always @(posedge clk) if (out_valid) got.push_back(out_data);

  task automatic check(string name, asm p);
    cpu8_iss m = new();
    rst_n = 0; got.delete();
    repeat (2) @(posedge clk);
    foreach (p.image[i]) dut.u_ram.mem[i] = p.image[i];
    m.load(p.image); m.run();
    @(negedge clk) rst_n = 1;
    fork wait (halted === 1'b1); repeat (100000) @(posedge clk); join_any
    disable fork;
    @(posedge clk);
    if (got != m.outs || carry != m.carry || illegal != m.illegal) begin
      errors++; $display("FAIL %-12s dut=%p model=%p carry %b/%b", name, got, m.outs, carry, m.carry);
    end else $display("PASS %-12s outs=%p", name, got);
  endtask

  initial begin
    asm p;
    // 1. LOAD and OUT
    p = new(); p.data(200, 8'h5A); p.op2(LDA, 200); p.op2(STA, 201); p.op2(OUT, 201); p.op1(HLT); check("load_out", p);
    // 2. TODO: ADD with carry. Put 200 at 200 and 100 at 201; LDA, LDB, ADD, STC 202, OUT 202, HLT.
    //    Expected: out 0x2C, carry 1.  check("add_carry", p);
    // 3. TODO: DEC and JMPDNZ loop. Count 3 down with D and output a running sum each pass.
    //    Expected outs: 1, 2, 3.  check("loop", p);
    // 4. TODO: illegal opcode. Put 8'hEE at address 0. Expected: no outputs, illegal = 1.
    if (errors == 0) $display("LAB 8: ALL TESTS PASSED"); else $display("LAB 8: %0d FAILED", errors);
    $finish;
  end
endmodule
