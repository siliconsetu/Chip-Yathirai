// =============================================================
// Chip Yatra - tb_seg7_decoder
// Session 5 (Verification): Self-checking testbench #4
//
// HOW TO RUN:
//   iverilog -o tb_seg7.out tb_seg7_decoder.v ../01_rtl/seg7_decoder.v
//   vvp tb_seg7.out
//
// What this testbench checks:
//   1. EXHAUSTIVE check - since this is combinational logic with
//      only 16 possible inputs (4 bits), we can test EVERY
//      single input value. This is called "exhaustive
//      verification" and is only practical for small blocks
//      like this one - a great teaching moment about why larger
//      designs need smarter (randomized/directed) test strategies.
// =============================================================

`timescale 1ns/1ps

module tb_seg7_decoder;

    reg  [3:0] bcd_in;
    wire [6:0] seg_out;

    integer errors = 0;
    integer i;

    // Expected segment patterns for 0-9, blank for 10-15
    reg [6:0] expected [0:15];

    seg7_decoder dut (
        .bcd_in  (bcd_in),
        .seg_out (seg_out)
    );

    initial begin
        $dumpfile("tb_seg7_decoder.vcd");
        $dumpvars(0, tb_seg7_decoder);

        expected[0]  = 7'b0111111;
        expected[1]  = 7'b0000110;
        expected[2]  = 7'b1011011;
        expected[3]  = 7'b1001111;
        expected[4]  = 7'b1100110;
        expected[5]  = 7'b1101101;
        expected[6]  = 7'b1111101;
        expected[7]  = 7'b0000111;
        expected[8]  = 7'b1111111;
        expected[9]  = 7'b1101111;
        for (i = 10; i <= 15; i = i + 1)
            expected[i] = 7'b0000000;

        $display("[TEST] Exhaustive check of all 16 input combinations...");
        for (i = 0; i <= 15; i = i + 1) begin
            bcd_in = i;
            #1; // allow combinational logic to settle
            if (seg_out !== expected[i]) begin
                $display("  FAIL: bcd_in=%0d -> seg_out=%b (expected %b)", i, seg_out, expected[i]);
                errors = errors + 1;
            end else begin
                $display("  PASS: bcd_in=%0d -> seg_out=%b", i, seg_out);
            end
        end

        if (errors == 0)
            $display("\n*** ALL 16 TESTS PASSED ***");
        else
            $display("\n*** %0d TEST(S) FAILED ***", errors);

        $finish;
    end

endmodule
