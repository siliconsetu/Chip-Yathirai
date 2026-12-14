// Chip Yathirai CY Lab 2 starter: write your own self-checking testbench for the Lab 1 counter.
// The clock, reset and the check task are done. Fill in the three TODO tests.
// A good testbench says PASS on a correct design and FAIL on a broken one:
// run_lab2.sh runs it on your counter and on a counter with a hidden bug.
`timescale 1ns/1ps
module tb_my_counter;
    reg clk = 0, rst_n = 0, inc = 0;
    wire [3:0] count;
    integer errors = 0, i;

    bcd_counter dut (.clk(clk), .rst_n(rst_n), .inc(inc), .count(count));
    always #5 clk = ~clk;                       // 100 MHz clock

    task pulse_inc; begin inc = 1; @(posedge clk); #1 inc = 0; @(posedge clk); #1; end endtask

    task check(input [3:0] expected, input [8*24-1:0] what); begin
        if (count !== expected) begin
            $display("  FAIL %0s: expected %0d, got %0d", what, expected, count); errors = errors + 1;
        end else $display("  ok   %0s: %0d", what, count);
    end endtask

    initial begin
        $dumpfile("tb_my_counter.vcd"); $dumpvars(0, tb_my_counter);
        #12 rst_n = 1; @(posedge clk); #1;
        check(4'd0, "after reset");

        // TODO test 1: pulse inc nine times; after each pulse check the count is 1, 2, ... 9.

        // TODO test 2 (the corner case): one more pulse; check the count wraps to 0.

        // TODO test 3: hold inc low for 5 clocks; check the count does not move.

        if (errors == 0) $display("PASS: all checks passed");
        else             $display("FAIL: %0d check(s) failed", errors);
        $finish;
    end
endmodule
