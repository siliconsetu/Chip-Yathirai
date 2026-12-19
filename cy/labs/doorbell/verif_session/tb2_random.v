// =============================================================
// Chip Yathirai - CY verification session
// TB2: RANDOM testbench for the doorbell (doorbell_top)
//
// Random = the testbench picks press lengths, bounces, glitches
// and idle gaps; the reference model (exp_count) predicts the
// display. Change the seed to get a different test:
//   vvp tb2_random.vvp +seed=42 +n=500
// =============================================================
`timescale 1ns/1ps
module tb2_random;
`include "tb_doorbell_common.vh"
`include "test_random.vh"

    initial begin
        $dumpfile("tb2_random.vcd");
        $dumpvars(0, tb2_random);
        do_reset;
        run_random;
        report;
        $finish;
    end
endmodule
