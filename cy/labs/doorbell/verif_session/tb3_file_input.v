// =============================================================
// Chip Yathirai - CY verification session
// TB3: FILE INPUT testbench for the doorbell (doorbell_top)
//
// File input = stimulus and expected answers are read from a
// text file (stimulus.txt). Edit the file, not the Verilog.
//   vvp tb3_file_input.vvp +stim=my_tests.txt
// =============================================================
`timescale 1ns/1ps
module tb3_file_input;
`include "tb_doorbell_common.vh"
`include "test_file_input.vh"

    initial begin
        $dumpfile("tb3_file_input.vcd");
        $dumpvars(0, tb3_file_input);
        do_reset;
        run_file_input;
        report;
        $finish;
    end
endmodule
