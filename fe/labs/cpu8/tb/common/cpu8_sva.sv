// cpu8_sva: assertions for CPU8, attached to the core with bind (no RTL edits).
module cpu8_sva (
  input logic clk, rst_n,
  input logic [7:0] mem_addr, out_data,
  input logic mem_we, out_valid, halted, illegal,
  input logic [2:0] state
);
  default clocking cb @(posedge clk); endclocking
  default disable iff (!rst_n);

  // out_valid is a one-cycle pulse
  a_pulse:   assert property (out_valid |=> !out_valid);
  // once halted, the CPU stays halted and never writes memory
  a_halt:    assert property (halted |=> halted && !mem_we);
  // illegal always comes with halted
  a_illegal: assert property (illegal |-> halted);
  // after reset the CPU leaves FETCH within 1 to 3 cycles unless halted
  a_fetch:   assert property ((state == 3'd0) |-> ##[1:3] (state != 3'd0) || halted);
  // coverage: watch a write happen
  c_write:   cover property (mem_we);
endmodule

bind cpu8_core cpu8_sva u_sva (.*);
