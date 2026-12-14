// Chip Yathirai doorbell: seg7_decoder, GATE-LEVEL version (Yosys netlist of the reference block).
// This is the Lab 1 block. It is given as gates so the regression, the CY-T1 hunt and Lab 3 run,
// without showing the Lab 1 answer. Write your own readable version in ../lab1_starter/seg7_decoder.v.
// Same ports and behaviour as the reference; do not edit.

module seg7_decoder(bcd_in, seg_out);
  input [3:0] bcd_in;
  wire [3:0] bcd_in;
  output [6:0] seg_out;
  wire [6:0] seg_out;
  wire _0_;
  wire _10_;
  wire _11_;
  wire _12_;
  wire _13_;
  wire _14_;
  wire _15_;
  wire _16_;
  wire _17_;
  wire _18_;
  wire _1_;
  wire _2_;
  wire _3_;
  wire _4_;
  wire _5_;
  wire _6_;
  wire _7_;
  wire _8_;
  wire _9_;
  assign _7_ = ~bcd_in[0];
  assign _6_ = ~bcd_in[1];
  assign _5_ = bcd_in[1] | bcd_in[2];
  assign _4_ = ~(bcd_in[3] & _5_);
  assign _3_ = ~(bcd_in[0] | bcd_in[1]);
  assign _2_ = ~(bcd_in[3] | _3_);
  assign _1_ = ~(bcd_in[0] & bcd_in[1]);
  assign _0_ = _6_ & bcd_in[2];
  assign _8_ = ~(bcd_in[2] & _1_);
  assign _9_ = ~_8_;
  assign _10_ = ~(_2_ & _8_);
  assign seg_out[5] = _4_ & _10_;
  assign _11_ = ~(bcd_in[0] | _0_);
  assign seg_out[4] = _4_ & _11_;
  assign _12_ = ~(_6_ | bcd_in[2]);
  assign _13_ = ~(bcd_in[3] | _12_);
  assign _14_ = ~(_7_ ^ _0_);
  assign _15_ = ~(_13_ & _14_);
  assign seg_out[3] = _4_ & _15_;
  assign _16_ = ~(_7_ & _12_);
  assign seg_out[2] = _4_ & _16_;
  assign _17_ = ~(_2_ & _9_);
  assign seg_out[1] = _4_ & _17_;
  assign seg_out[0] = ~(_5_ ^ _2_);
  assign _18_ = ~(_8_ & _13_);
  assign seg_out[6] = _4_ & _18_;
endmodule
