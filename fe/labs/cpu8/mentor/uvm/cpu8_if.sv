// cpu8_if: pins of cpu8_top plus a backdoor to load the RAM image.
interface cpu8_if (input logic clk);
  logic       rst_n;
  logic [7:0] out_data;
  logic       out_valid, halted, illegal, carry;

  // Backdoor load into the RAM model (the "programmer" of the board).
  task automatic load(input bit [7:0] image [256]);
    for (int i = 0; i < 256; i++) tb_top.dut.u_ram.mem[i] = image[i];
  endtask
endinterface
