// =============================================================
// Chip Yathirai - CY verification session
// TB1: DIRECTED testbench for the doorbell (doorbell_top)
//
// Directed = we write each test by hand and know the answer.
// Run: sh run_verif.sh 1     (or see the command in run_verif.sh)
// =============================================================
`timescale 1ns/1ps
module tb1_directed;
`include "tb_doorbell_common.vh"
`include "test_directed.vh"

    initial begin
        $dumpfile("tb1_directed.vcd");
        $dumpvars(0, tb1_directed);
        do_reset;
        run_directed;
        report;
        $finish;
    end
endmodule
