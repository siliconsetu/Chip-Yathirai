// Chip Yathirai doorbell: bcd_counter, GATE-LEVEL version (Yosys netlist of the reference block).
// This is the Lab 1 block. It is given as gates so the regression, the CY-T1 hunt and Lab 3 run,
// without showing the Lab 1 answer. Write your own readable version in ../lab1_starter/bcd_counter.v.
// Same ports and behaviour as the reference; do not edit.

module bcd_counter(clk, rst_n, inc, count);
  input clk;
  wire clk;
  input rst_n;
  wire rst_n;
  input inc;
  wire inc;
  output [3:0] count;
  reg [3:0] count;
  wire _0_;
  wire _10_;
  wire _11_;
  wire _1_;
  wire _2_;
  wire _3_;
  wire _4_;
  wire _5_;
  wire _6_;
  wire _7_;
  wire _8_;
  wire _9_;
  assign _2_ = ~count[2];
  assign _6_ = ~count[0];
  assign _3_ = ~(count[2] | count[1]);
  assign _4_ = ~(count[0] & _3_);
  assign _9_ = count[1] & count[0];
  assign _10_ = ~(count[2] & _9_);
  assign _11_ = ~(count[3] ^ _10_);
  assign _7_ = _4_ & _11_;
  assign _8_ = ~(_2_ ^ _9_);
  assign _0_ = ~(count[3] & _2_);
  assign _1_ = count[0] & _0_;
  assign _5_ = count[1] ? _6_ : _1_;
  always @(posedge clk, negedge rst_n)
    if (!rst_n) count[0] <= 1'h0;
    else if (inc) count[0] <= _6_;
  always @(posedge clk, negedge rst_n)
    if (!rst_n) count[1] <= 1'h0;
    else if (inc) count[1] <= _5_;
  always @(posedge clk, negedge rst_n)
    if (!rst_n) count[2] <= 1'h0;
    else if (inc) count[2] <= _8_;
  always @(posedge clk, negedge rst_n)
    if (!rst_n) count[3] <= 1'h0;
    else if (inc) count[3] <= _7_;
endmodule
