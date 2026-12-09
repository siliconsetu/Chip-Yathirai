// tb_top for the CPU8 UVM bench.
module tb_top;
  import uvm_pkg::*;
  import cpu8_uvm_pkg::*;
  logic clk = 0;
  always #5 clk = ~clk;
  cpu8_if vif (clk);
  cpu8_top dut (.clk(clk), .rst_n(vif.rst_n), .out_data(vif.out_data), .out_valid(vif.out_valid),
                .halted(vif.halted), .illegal(vif.illegal), .carry(vif.carry));
  initial begin
    vif.rst_n = 1'b0;
    uvm_config_db#(virtual cpu8_if)::set(null, "*", "vif", vif);
    run_test("cpu8_rand_test");
  end
endmodule
